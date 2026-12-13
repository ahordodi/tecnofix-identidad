'use strict';
// Lee la orientación de cada muñeca en el SVG final, con sus grupos padre.
// Solo necesitamos rotación y signo del espejo. Las escalas del rig que
// anteceden a la muñeca son uniformes salvo la reflexión de lado.
const F=require('../maestro.cjs'),assert=require('node:assert/strict');
function angulos(svg){
 const pila=[{g:0,m:1}],out={};
 let lado;
 for(const [tag] of svg.matchAll(/<g [^>]+>|<\/g>|<ellipse [^>]+>/g)){
  if(tag==='</g>'){pila.pop();continue}
  let {g,m}=pila.at(-1);
  if(tag.startsWith('<ellipse')){
   if(lado){out[lado]=g;lado=null}
   continue;
  }
  const giro=tag.match(/rotate\(([^)]+)\)/);
  if(giro)g+=m*Number(giro[1]);
  if(tag.includes('scale(-'))m*=-1;
  if(tag.includes('data-mano'))lado=tag.match(/data-mano="([RL])"/)[1];
  pila.push({g,m});
 }
 assert(Number.isFinite(out.R)&&Number.isFinite(out.L));
 return out;
}
let total=0;
function medir(clip){
 const a=F.preparar(clip);
 let prev=angulos(a.cuadro(clip.bucle?a.cuadros-1:0)),max=0;
 for(let i=0;i<a.cuadros;i++){
  const actual=angulos(a.cuadro(i));
  for(const lado of ['R','L']){
   const delta=Math.abs(((actual[lado]-prev[lado]+540)%360)-180);
   max=Math.max(max,delta);
  }
  prev=actual;total++;
 }
 return max;
}
const muestras=[...Object.keys(F.catalogo).map(F.preset),...['aviso','doble_ok','escaneo','paso'].map(k=>require('../ejemplos/'+k+'.json'))];
const maximo=Math.max(...muestras.map(medir)),corto=medir(require('../corto/taller.json'));
console.log(total,'cuadros. Mayor giro en un cuadro · biblioteca y ejemplos',maximo.toFixed(2),'° · corto',corto.toFixed(2),'°');
// Umbrales de regresión de las tomas distribuidas a 30 fps.
assert(maximo<16,'Revisá los giros de la biblioteca');
assert(corto<11,'Revisá las muñecas de la toma de taller');
