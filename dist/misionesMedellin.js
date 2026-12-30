// Encargos del piloto de El Poblado. Los usa misiones.js cuando el mapa es el de Medellín; ahí están los tipos de paso.
// Las personas están en andenes libres y las metas, en la calzada. Los límites suponen unos 32 km/h por la vía.
const ir=(lugar,extra={})=>({tipo:'ir',lugar,...extra}),carro=()=>({tipo:'carro'})
export const lugaresMedellin={
 lleras:{x:20010.4,z:-9.3,nombre:'Parque Lleras'},
 provenza:{x:20250.6,z:-26,nombre:'Provenza'},
 poblado:{x:19519,z:3,nombre:'Parque de El Poblado'},
 presidenta:{x:19718.1,z:144.4,nombre:'Parque Lineal La Presidenta'},
 metro:{x:18788.7,z:208.6,nombre:'Estación Poblado · Metro'}
}
export const misionesMedellin=[
 {id:'m-paseo',titulo:'Primer paseo',pago:5000,
  personaje:{nombre:'Don Hernán',modelo:0,persona:'hombre03',x:20003.4,z:-29.4},
  frase:'¡Quiubo, mijo! ¿Me hace un favor? Suba a pie hasta Provenza y me cuenta si ya abrieron el café.',
  pasos:[ir('provenza',{aPie:true,texto:'Llega a pie a Provenza'})]},
 {id:'m-reloj',titulo:'Contra el reloj',pago:15000,
  personaje:{nombre:'Manuela',modelo:1,persona:'mujer05',x:20235.6,z:-52},
  frase:'¡Parce, voy tardísimo! Consiga carro y lléveme este recado al Parque de El Poblado en menos de dos minutos.',
  pasos:[carro(),ir('poblado',{limite:115,texto:'Llega al Parque de El Poblado'})]},
 {id:'m-bandeja',titulo:'Domicilio: almuerzo',pago:14000,domicilio:true,
  personaje:{nombre:'Doña Gloria',modelo:1,persona:'mujer09',x:19505.5,z:-14.4},
  frase:'Tengo una bandeja paisa que tiene que llegar calientica a Provenza. Dos minutos largos, y no me la vaya a voltear.',
  pasos:[carro(),ir('provenza',{limite:125,texto:'Entrega la bandeja paisa en Provenza'})]},
 {id:'m-metro',titulo:'Que no lo deje el Metro',pago:25000,domicilio:true,
  personaje:{nombre:'Doctor Restrepo',modelo:2,persona:'oficina06',x:20046.4,z:-3.3},
  frase:'Un cliente me espera estos papeles en la Estación Poblado. Le pago bien si llegan rápido y sin un rayón.',
  pasos:[carro(),ir('metro',{limite:190,texto:'Entrega los papeles en la Estación Poblado'})]},
 {id:'m-tinto',titulo:'El tinto del jefe',pago:14000,sinChoques:true,
  personaje:{nombre:'Andrés',modelo:2,persona:'oficina05',x:19722.1,z:123.5},
  frase:'Mi jefe está en el Lleras y si no le llega el tinto caliente me echa. Y ojo pues: un solo totazo y se riega.',
  pasos:[ir('lleras',{limite:90,texto:'Lleva el tinto al Parque Lleras sin chocar'})]},
 {id:'m-abuela',titulo:'Taxi para la abuela',pago:22000,domicilio:true,
  personaje:{nombre:'Doña Inés',modelo:3,persona:'mujer14',x:20295.6,z:-31.2},
  frase:'Mijito, ¿me lleva a misa al Parque de El Poblado? Pero despacito en esas lomas, que yo no estoy pa’ sustos.',
  pasos:[carro(),ir('poblado',{limite:220,texto:'Lleva a Doña Inés al Parque de El Poblado (maneja suave)'})]},
 {id:'m-lomas',titulo:'Piques en las lomas',pago:28000,limite:160,
  personaje:{nombre:'El Flaco',modelo:0,persona:'hombre17',x:19528.3,z:43.8},
  frase:'¿Usted sí es capaz con estas lomas o qué? La Presidenta, el Lleras y Provenza en menos de 160 segundos, y le pago.',
  pasos:[carro(),ir('presidenta',{texto:'Anillo 1: La Presidenta'}),ir('lleras',{texto:'Anillo 2: Parque Lleras'}),ir('provenza',{texto:'Meta: Provenza'})]},
 {id:'m-mensajero',titulo:'Mensajero',pago:30000,limite:280,
  personaje:{nombre:'Lucho',modelo:0,persona:'repartidor01',x:20010.4,z:59.7},
  frase:'Se me enfermó el otro mensajero. Son tres paquetes: Provenza, La Presidenta y el Metro. En el orden que quiera, pero hágale pues.',
  pasos:[{tipo:'varios',lugares:['provenza','presidenta','metro'],texto:'Entrega los 3 paquetes'}]},
 {id:'m-vigilancia',titulo:'Vigilancia',pago:24000,
  personaje:{nombre:'Detective Rojas',modelo:2,persona:'hombre07',x:19588.5,z:27.6},
  frase:'Necesito que siga a un carro sin que lo pille. Ni muy cerca ni muy lejos. Un minuto, y me cuenta para dónde va.',
  pasos:[carro(),{tipo:'seguir',duracion:60,texto:'Sigue al carro marcado sin acercarte mucho'}]}
]
