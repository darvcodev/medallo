// Graba tomas del juego cuadro a cuadro, con el reloj del navegador detenido: sale fluido aunque el equipo no dé 30 fps.
//   python3 -m http.server --directory dist 8000     (o bash jugar.sh)
//   node source/marca/video.mjs CARPETA              todas las tomas y el video final
//   node source/marca/video.mjs CARPETA 2 5          sólo esas tomas
//   node source/marca/video.mjs CARPETA --unir       sólo vuelve a unir
// Necesita Chrome y ffmpeg. No toca dist/: el gancho de la cámara se agrega al vuelo, al servir juego.js.
import {spawn,spawnSync} from 'node:child_process'
import {mkdirSync,mkdtempSync,rmSync,existsSync,writeFileSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {join} from 'node:path'

const CHROME=process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const SITIO=process.env.SITIO||'http://localhost:8000/'
export const FPS=60
const espera=ms=>new Promise(r=>setTimeout(r,ms))

// Reloj de mentira: desde que se congela, cada cuadro vale exactamente 1/60 s.
// La calidad queda fija: si no, el juego la baja al ver que grabar es lento.
const RELOJ=`(()=>{
 try{localStorage.setItem('bogota.calidad','alta')}catch{}
 const real=performance.now.bind(performance),raf=requestAnimationFrame.bind(window),fecha=Date.now.bind(Date)
 let fijo=null,fecha0=0,cola=[],id=1e6
 performance.now=()=>fijo??real()
 Date.now=()=>fijo===null?fecha():fecha0+fijo
 window.requestAnimationFrame=f=>fijo===null?raf(t=>fijo===null?f(t):cola.push(f)):(cola.push(f),++id)
 window.__congelar=()=>{fijo=real();fecha0=fecha()-fijo}
 window.__cuadro=()=>new Promise(ok=>{fijo+=1000/${FPS};const c=cola;cola=[];for(const f of c)f(fijo);raf(()=>raf(()=>ok(cola.length)))})
})()`
const GANCHO='camera.position.y+=altura(camera.position.x,camera.position.z)\n  jugador.animar(dt)'

export async function abrir({ancho=1920,alto=1080}={}){
 const perfil=mkdtempSync(join(tmpdir(),'medallo-video-')),puerto=9300+Math.floor(Math.random()*500)
 const chrome=spawn(CHROME,['--headless=new','--use-angle=metal','--enable-gpu','--ignore-gpu-blocklist','--hide-scrollbars','--mute-audio','--no-first-run',
  '--user-data-dir='+perfil,'--remote-debugging-port='+puerto,`--window-size=${ancho},${alto}`,'about:blank'],{stdio:'ignore'})
 let hoja
 for(let n=0;n<60&&!hoja;n++){
  await espera(250)
  hoja=await fetch(`http://127.0.0.1:${puerto}/json`).then(r=>r.json()).then(l=>l.find(q=>q.type==='page')).catch(()=>null)
 }
 if(!hoja){chrome.kill();throw Error('Chrome no abrió')}
 const ws=new WebSocket(hoja.webSocketDebuggerUrl),pend=new Map(),errores=[]
 await new Promise((ok,no)=>{ws.onopen=ok;ws.onerror=no})
 let n=0
 const pedir=(method,params={})=>new Promise((ok,no)=>{const id=++n;pend.set(id,{ok,no});ws.send(JSON.stringify({id,method,params}))})
 ws.onmessage=async e=>{
  const m=JSON.parse(e.data)
  if(m.id){const q=pend.get(m.id);pend.delete(m.id);m.error?q.no(Error(m.error.message)):q.ok(m.result);return}
  if(m.method==='Runtime.exceptionThrown')errores.push(m.params.exceptionDetails.exception?.description||m.params.exceptionDetails.text)
  if(m.method==='Fetch.requestPaused'){
   const {requestId}=m.params
   try{
    const {body,base64Encoded}=await pedir('Fetch.getResponseBody',{requestId})
    let s=base64Encoded?Buffer.from(body,'base64').toString():body
    if(!s.includes(GANCHO))throw Error('juego.js cambió: revisar GANCHO')
    s=s.replace(GANCHO,()=>GANCHO+';globalThis.__toma?.(camera,dt,now)')+'\n;globalThis.__juego={p,camera,altura,lighting,ciudad,calleCercana,blocked,get tercera(){return clean}}'
    await pedir('Fetch.fulfillRequest',{requestId,responseCode:200,responseHeaders:[{name:'Content-Type',value:'text/javascript'}],body:Buffer.from(s).toString('base64')})
   }catch(e){errores.push(String(e));pedir('Fetch.continueRequest',{requestId}).catch(()=>{})}
  }
 }
 await pedir('Page.enable');await pedir('Runtime.enable')
 await pedir('Emulation.setDeviceMetricsOverride',{width:ancho,height:alto,deviceScaleFactor:1,mobile:false})
 await pedir('Page.addScriptToEvaluateOnNewDocument',{source:RELOJ})
 await pedir('Fetch.enable',{patterns:[{urlPattern:'*/juego.js*',requestStage:'Response'}]})
 const evaluar=async f=>{
  const r=await pedir('Runtime.evaluate',{expression:f,awaitPromise:true,returnByValue:true})
  if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description||r.exceptionDetails.text)
  return r.result.value
 }
 const ir=async consulta=>{
  await pedir('Page.navigate',{url:SITIO+consulta})
  for(let k=0;k<240;k++){
   await espera(500)
   if(await evaluar(`!!globalThis.__juego&&document.querySelector('#loading')?.hidden===true`).catch(()=>false))return
  }
  throw Error('No terminó de cargar '+consulta+' '+errores.join('\n'))
 }
 const foto=async ruta=>writeFileSync(ruta,Buffer.from((await pedir('Page.captureScreenshot',{format:'jpeg',quality:95})).data,'base64'))
 const tecla=async(code,key,tipo='pulsar')=>{
  const q={code,key,windowsVirtualKeyCode:key.length===1?key.toUpperCase().charCodeAt(0):0}
  if(tipo!=='soltar')await pedir('Input.dispatchKeyEvent',{type:'keyDown',...q})
  if(tipo!=='apretar')await pedir('Input.dispatchKeyEvent',{type:'keyUp',...q})
 }
 const cerrar=async()=>{ws.close();chrome.kill();await espera(700);rmSync(perfil,{recursive:true,force:true,maxRetries:5})}
 return {pedir,evaluar,ir,foto,tecla,cerrar,errores,espera}
}

// ---- Tomas ----
// camara(s, u): s segundos desde el comienzo de la toma y u de 0 a 1. Alturas en metros sobre el suelo. Corre dentro de la página.
const DORADA=16.9
const vuelo=(a,b,ma,mb,ha,hb,hm=8)=>`(s,u)=>{const m=(a,b)=>a+(b-a)*u;__volar([m(${a[0]},${b[0]}),m(${a[1]},${b[1]}),m(__suelo(${a})+${ha},__suelo(${b})+${hb})],[m(${ma[0]},${mb[0]}),m(${ma[1]},${mb[1]}),m(__suelo(${ma}),__suelo(${mb}))+${hm}])}`
export const TOMAS=[
 {nombre:'aerea',seg:5,lugar:'?lugar=lleras',hora:DORADA,limpia:true,camara:vuelo([19850,140],[19940,70],[20080,-70],[20130,-110],60,44)},
 {nombre:'lleras',seg:4,lugar:'?lugar=lleras',hora:15,limpia:true,teclas:['KeyW']},
 {nombre:'manejar',seg:6.5,lugar:'?calle=19588,60,0',hora:DORADA,carro:true,teclas:['KeyW']},
 {nombre:'provenza',seg:4.5,lugar:'?lugar=provenza',hora:17.4,limpia:true,camara:vuelo([20262,-2],[20243,-42],[20236,-70],[20228,-110],5.5,7,4)},
 {nombre:'cierre',seg:5.5,lugar:'?lugar=poblado',hora:DORADA,limpia:true,cartel:true,camara:vuelo([19400,130],[19440,100],[19620,-60],[19650,-80],58,70,14)}
]
// El suelo se mide sólo en las puntas: siguiéndolo a cada paso, la cámara brincaba con cada desnivel.
const AYUDAS=`globalThis.__cotas={};globalThis.__suelo=(x,z)=>__cotas[x+','+z]??=__juego.altura(x,z)
globalThis.__volar=(o,m)=>{const {camera:c}=__juego;c.position.set(o[0],o[2],o[1]);c.lookAt(m[0],m[2],m[1]);c.updateMatrixWorld()}
globalThis.__tecla=(code,si)=>dispatchEvent(new KeyboardEvent(si?'keydown':'keyup',{code}))`
const CARTEL=`(()=>{const d=document.createElement('div');d.id='cartel';d.style.cssText='position:fixed;inset:0;z-index:99;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;color:#fff;font:600 34px system-ui;text-align:center;background:#0b151899;opacity:0'
 d.innerHTML='<img src="logo.svg" style="width:52%"><div>Medellín en 3D, en tu navegador · Beta</div><div style="font-size:30px;font-weight:600;line-height:1.5">Basado en Bogotown, de Julián Núñez<br>github.com/darvcodev/medallo</div>'
 document.body.append(d)})()`

async function grabar(k,carpeta,muestra){
 const t=TOMAS[k],n=await abrir(),dir=join(carpeta,t.nombre);rmSync(dir,{recursive:true,force:true});mkdirSync(dir,{recursive:true})
 try{
  await n.ir(t.lugar);await n.evaluar(AYUDAS)
  await n.evaluar(`__juego.lighting(${t.hora})`)
  if(t.limpia)await n.tecla('KeyH','h')
  if(t.camara)await n.evaluar(`globalThis.__s=0;globalThis.__toma=()=>(${t.camara})(__s,__s/${t.seg})`)
  await n.espera(5000)
  // Una pasada previa por todo el recorrido: así cargan antes las cuadras, los árboles y las sombras.
  if(t.camara){for(let q=0;q<=12;q++){await n.evaluar(`globalThis.__s=${q/12*t.seg}`);await n.espera(350)}await n.evaluar('globalThis.__s=0');await n.espera(1500)}
  if(t.carro){await n.tecla('KeyE','e');await n.espera(2500)}
  if(t.cartel)await n.evaluar(CARTEL)
  await n.evaluar('__congelar()')
  for(const c of t.teclas||[])await n.evaluar(`__tecla('${c}',true)`)
  const total=Math.round(t.seg*FPS)
  for(let f=0;f<total;f++){
   await n.evaluar(`(async()=>{globalThis.__s=${f/FPS};const d=document.querySelector('#cartel');if(d)d.style.opacity=Math.min(1,Math.max(0,(__s-.8)/.7));await __cuadro()})()`)
   if(!muestra||f%muestra===0)await n.foto(join(dir,String(muestra?f/muestra:f).padStart(4,'0')+'.jpg'))
  }
  console.log(t.nombre,total+' cuadros',n.errores.length?n.errores:'sin errores')
 }finally{await n.cerrar()}
}
function unir(carpeta){
 const F=0.4,args=['-y','-loglevel','error'],usar=TOMAS.filter(t=>existsSync(join(carpeta,t.nombre)))
 for(const t of usar)args.push('-framerate',FPS,'-i',join(carpeta,t.nombre,'%04d.jpg'))
 let filtro='',previo='0:v',largo=usar[0].seg
 for(let i=1;i<usar.length;i++){filtro+=`[${previo}][${i}:v]xfade=transition=fade:duration=${F}:offset=${(largo-F).toFixed(3)}[v${i}];`;previo='v'+i;largo+=usar[i].seg-F}
 filtro+=`[${previo}]fade=t=in:d=0.4,fade=t=out:st=${(largo-.6).toFixed(3)}:d=0.6,format=yuv420p[v]`
 const sal=join(carpeta,'medallo-beta.mp4')
 const r=spawnSync('ffmpeg',[...args.map(String),'-filter_complex',filtro,'-map','[v]','-c:v','libx264','-crf','20','-preset','slow','-maxrate','20M','-bufsize','30M','-movflags','+faststart',sal],{stdio:'inherit'})
 if(r.status)throw Error('ffmpeg falló')
 console.log(sal,largo.toFixed(1)+' s')
}
if(process.argv[1]?.endsWith('video.mjs')){
 const [carpeta,...resto]=process.argv.slice(2)
 if(!carpeta){console.error('Falta la carpeta de salida');process.exit(2)}
 const nums=resto.filter(a=>/^\d+$/.test(a)).map(a=>a-1),muestra=Number(resto.find(a=>a.startsWith('--muestra='))?.slice(10))||0
 if(!resto.includes('--unir'))for(const k of nums.length?nums:TOMAS.keys())await grabar(k,carpeta,muestra)
 if(!muestra&&(!nums.length||resto.includes('--unir')))unir(carpeta)
}
