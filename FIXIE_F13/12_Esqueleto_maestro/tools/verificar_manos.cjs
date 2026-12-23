'use strict';
const F=require('../maestro.cjs'),sharp=require('sharp'),assert=require('node:assert/strict');
const fs=require('node:fs'),path=require('node:path');

// Conserva todas las transformaciones de la muñeca, sin el cuerpo ni la otra mano.
// Lee únicamente el subconjunto SVG que genera el motor.
function silueta(svg,lado){
 const pila=[];
 let dibujo='',nivel=0;
 for(const [tag] of svg.matchAll(/<[^>]+>/g)){
  if(tag.startsWith('<svg')||tag==='</svg>')dibujo+=tag;
  else if(tag.startsWith('<g ')){
   pila.push(tag);
   if(tag.includes('data-mano="'+lado+'"')){
    nivel=pila.length;
    dibujo+=pila.join('');
   }else if(nivel)dibujo+=tag;
  }else if(tag==='</g>'){
   if(pila.length===nivel){dibujo+=tag.repeat(nivel);nivel=0}
   else if(nivel)dibujo+=tag;
   pila.pop();
  }else if(nivel)dibujo+=tag;
 }
 return sharp(Buffer.from(dibujo)).extractChannel(3).raw().toBuffer();
}
async function probar(id,clip){
 const a=F.preparar(clip);
 const ancho=['P07','P37','P39','P40'].includes(id)?360:144;
 let cruces=0;
 for(let i=0;i<a.cuadros;i++){
  const svg=a.cuadro(i,ancho);
  const [r,l]=await Promise.all(['R','L'].map(s=>silueta(svg,s)));
  assert(r.includes(255)&&l.includes(255),id+' sin mano en '+i);
  for(let j=0;j<r.length;j++){
   if(l[j]>127&&r[j]>127){
    assert.equal(id,'P40',id+' manos cruzadas en cuadro '+i);
    cruces++;break;
   }
  }
 }
 if(id==='P40')assert(cruces>0&&cruces<a.cuadros,'Revisar la unión de manos al hacer la reverencia');
 return a.cuadros;
}
async function main(){
 let total=0;
 for(const id of Object.keys(F.catalogo))total+=await probar(id,F.preset(id));
 total+=await probar('taller',require('../corto/taller.json'));
 const dir=path.join(__dirname,'../ejemplos');
 for(const name of fs.readdirSync(dir).filter(n=>n.endsWith('.json'))){
  total+=await probar(name,require(path.join(dir,name)));
 }
 console.log('Manos verificadas en',total,'cuadros. Cruce intencional en P40.');
}
main().catch(err=>{console.error(err);process.exitCode=1});
