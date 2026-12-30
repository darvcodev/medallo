// Encargos de Medellín: metas conocidas, dentro del piloto, y tiempos alcanzables.
import assert from 'node:assert/strict'
import {ACTIVO,DX,celdasMedellin} from '../dist/medellin.js'
import {lugaresMedellin as L,misionesMedellin as M} from '../dist/misionesMedellin.js'
assert.ok(ACTIVO)
const dentro=({x,z})=>{const i=Math.round(x/256),j=Math.round((z+115)/256),f=celdasMedellin[i];return !!f&&j>=f[0]&&j<=f[1]}
for(const [k,q] of Object.entries(L))assert.ok(dentro(q)&&Math.abs(q.x-DX)<1408,k+' fuera del piloto')
assert.equal(new Set(M.map(m=>m.id)).size,M.length,'identificadores repetidos')
for(const m of M){
 assert.ok(dentro(m.personaje),m.id+': persona fuera del piloto')
 let desde=m.personaje,total=0
 for(const s of m.pasos)for(const k of s.lugares??(s.lugar?[s.lugar]:[])){
  assert.ok(L[k],m.id+': no existe '+k)
  const d=1.4*Math.hypot(L[k].x-desde.x,L[k].z-desde.z)
  if(s.limite)assert.ok(d/s.limite<11,m.id+': exige '+(d/s.limite*3.6).toFixed(0)+' km/h')
  total+=d;desde=L[k]
 }
 if(m.limite)assert.ok(total/m.limite<11,m.id+': exige '+(total/m.limite*3.6).toFixed(0)+' km/h')
}
console.log(M.length+' encargos dentro del piloto')
