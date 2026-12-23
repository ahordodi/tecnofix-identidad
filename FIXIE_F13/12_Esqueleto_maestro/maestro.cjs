'use strict';
const draw=require('./lib/dibujo.cjs');
const catalogo=require('./catalogo.json');
const rig=require('./rig.json');
const {S,data}=require('./lib/acciones.cjs');
const fps=30;
const manos=['relaxed','half','fist','open','offer','touch','think','thumb','point','wrench','driver'];
// [mínimo, máximo, inicial]. Los controles simétricos se expresan en el sistema local del brazo.
const globales={
 x:[-590,590,0],y:[-700,700,0],escala:[.25,1.25,1],inclinacion:[-30,30,0],
 cabeza:[-25,25,0],giro:[-1,1,0],asentir:[-1,1,0],miradaX:[-2,2,0],miradaY:[-1,1,0],parpadeo:[0,1,0],
 ojos:['base',...Object.keys(data.expressions)]
};
const libre={peso:[-100,100,0],flexion:[0,170,8],torso:[-18,18,0]};
for(const s of ['R','L']){
 for(const [k,v] of Object.entries({hombro:[-75,115,26],codo:[-155,155,-16],muneca:[-100,100,0],elevar:[-20,35,0],mano:manos,
 pieX:[-135,135,0],subirPie:[0,210,0],punta:[-35,35,0]}))libre[k+s]=v;
}
const campos={...globales,...libre};
const objeto=v=>!!v&&typeof v==='object'&&!Array.isArray(v);
const enumerado=spec=>typeof spec[0]==='string';
function error(msg){throw new Error(msg)}
function validar(c){
 if(!objeto(c))error('Se necesita un objeto JSON');
 for(const key of Object.keys(c))if(!['version','nombre','base','segundos','bucle','curva','claves'].includes(key))error('Campo desconocido '+key);
 if(c.version!==2)error('version debe valer 2');
 if(typeof c.nombre!=='string'||!c.nombre.trim()||c.nombre.length>90)error('Escribí un nombre de 1 a 90 caracteres');
 if(c.base!=='libre'&&!Object.hasOwn(catalogo,c.base))error('base debe ser libre o P01 a P41');
 if(!Number.isFinite(c.segundos)||c.segundos<.5||c.segundos>30)error('segundos fuera de 0.5 a 30');
 if(typeof c.bucle!=='boolean')error('bucle requiere true o false');
 if(c.curva!==undefined&&!['suave','lineal'].includes(c.curva))error('curva debe ser suave o lineal');
 if(!Array.isArray(c.claves)||c.claves.length<2||c.claves.length>240)error('Se necesitan de 2 a 240 claves');
 const validos=c.base==='libre'?campos:globales;
 let prev=-1;
 for(const [i,k] of c.claves.entries()){
  if(!objeto(k)||!Number.isFinite(k.t)||k.t<0||k.t>1||k.t<=prev)error('Tiempo inválido o repetido en clave '+i);
  prev=k.t;
  for(const [canal,v] of Object.entries(k)){
   if(canal==='t')continue;
   if(!Object.hasOwn(validos,canal))error('Control '+canal+' no permitido para '+c.base);
   const a=validos[canal];
   if(enumerado(a)?!a.includes(v):!Number.isFinite(v)||v<a[0]||v>a[1])
    error('Clave '+i+' · '+canal+' admite '+(enumerado(a)?a.join(', '):a[0]+' a '+a[1]));
  }
 }
 if(c.claves[0].t!==0||c.claves.at(-1).t!==1)error('Las claves deben empezar en 0 y terminar en 1');
}
function preparar(c){
 validar(c);
 const job=c.base==='libre'?null:{...catalogo[c.base],num:Number(c.base.slice(1))};
 const pistas=Object.entries(job?globales:campos).map(([key,spec])=>{
  const disc=enumerado(spec),initial=disc?spec[0]:spec[2];
  const keys=c.claves.filter(k=>Object.hasOwn(k,key)).map(k=>[k.t,k[key]]);
  if(!keys.length||keys[0][0]!==0)keys.unshift([0,initial]);
  if(c.bucle&&keys.at(-1)[1]!==keys[0][1])error('Al cerrar el bucle, '+key+' debe volver a '+keys[0][1]);
  if(c.bucle&&disc&&keys.length>1&&keys.at(-1)[0]===1&&keys.at(-2)[1]!==keys[0][1])
    error('Restablecé '+key+' antes de t=1 para que se vea en el último cuadro.');
  return {key,disc,keys};
 });
 const cuadros=Math.round(c.segundos*fps);
 function estado(t){
  if(!Number.isFinite(t)||t<0||t>1)error('t debe estar entre 0 y 1');
  const ctrl={};
  for(const {key,disc,keys} of pistas){
   let i=0;
   while(i+1<keys.length&&keys[i+1][0]<=t)i++;
   const [a,x]=keys[i];
   let value=x;
   if(!disc&&keys[i+1]){
    const [b,y]=keys[i+1],r=(t-a)/(b-a);
    value=x+(y-x)*(c.curva==='lineal'?r:r*r*(3-2*r));
   }
   ctrl[key]=value;
  }
  if(ctrl.ojos==='base')ctrl.ojos=null;
  return ctrl;
 }
 // Durante la llegada a cada clave interpolamos parámetros de los dedos.
 // Un gesto conserva la vista elegida en su clave aunque se mueva el brazo.
 const manosLibres=job?[]:['R','L'].map(lado=>{
  const {keys}=pistas.find(p=>p.key==='mano'+lado);
  return {lado,keys:keys.map(([t,g])=>{
   const p=estado(t),a=p['hombro'+lado]+p['codo'+lado]+p['muneca'+lado];
   const arriba=a>65;
   return [t,g==='point'&&!arriba?'down':g==='fist'&&arriba?'up':g];
  })};
 });
 function dedos(keys,t){
  let i=0;
  while(i+1<keys.length&&keys[i+1][0]<=t)i++;
  const [inicio,de]=keys[i];
  if(!keys[i+1])return {[de]:1};
  const [fin,a]=keys[i+1];
  if(de===a||[de,a].some(g=>['driver','wrench'].includes(g)))return {[de]:1};
  const dur=Math.min(.55/c.segundos,(fin-inicio)*.85);
  const r=Math.max(0,1-(fin-t)/dur),v=r*r*(3-2*r);
  return {[de]:1-v,[a]:v};
 }
 function svg(t,ancho=1080){
  if(!Number.isInteger(ancho)||ancho<64||ancho>4320||ancho%4)error('Ancho múltiplo de 4, entre 64 y 4320');
  const ctrl=estado(t);
  for(const {lado,keys} of manosLibres)ctrl['dedos'+lado]=dedos(keys,t);
  return draw(job,t,ancho,ctrl);
 }
 function cuadro(i,ancho=1080){
  if(!Number.isInteger(i)||i<0||i>=cuadros)error('Cuadro fuera del clip');
  try{return svg(i/(c.bucle?cuadros:cuadros-1),ancho)}
  catch(e){error('Cuadro '+i+' · '+e.message)}
 }
 return {estado,svg,cuadro,cuadros,fps,duracion:cuadros/fps};
}
function preset(base){
 if(!Object.hasOwn(catalogo,base))error('Código de catálogo inválido');
 const p=catalogo[base];
 return {version:2,nombre:p.nombre,base,segundos:p.cuadros/fps,bucle:true,claves:[{t:0},{t:1}]};
}
// Convierte una meta en coordenadas locales desde el hombro a una clave de brazo.
function alcanzar(lado,x,y,angulo,rama=-1){
 const a=S.arm(lado,x,y,angulo,rama);
 return {['hombro'+lado]:a['shoulder_'+lado]*(lado==='R'?1:-1),['codo'+lado]:a['elbow_'+lado],['muneca'+lado]:a['wrist_'+lado]};
}
module.exports={rig,catalogo,preparar,preset,alcanzar,globales,libre,validar};
