'use strict';
const F=require('../maestro.cjs'),assert=require('node:assert/strict'),fs=require('node:fs');
process.chdir(require('node:path').join(__dirname,'..'));
let total=0;
function probar(c){
 const a=F.preparar(c);
 for(let i=0;i<a.cuadros;i++){
  const v=a.cuadro(i);
  assert(v.startsWith('<svg')&&v.endsWith('</svg>'));
  assert(!/NaN|Infinity|undefined|<script|<image/.test(v));
  for(const lado of ["R","L"])assert.equal(v.split('data-mano="'+lado+'"').length,2,c.nombre+" · muñeca "+lado+" · cuadro "+i);
  assert.equal(v.match(/<g /g).length,v.match(/<\/g>/g).length);
  total++;
 }
 const t=.41;
 assert.equal(a.svg(t),a.svg(t));
 if(c.bucle)assert.deepEqual(a.estado(0),a.estado(1));
 return a;
}
for(const id of Object.keys(F.catalogo))probar(F.preset(id));
assert.equal(total,3528);
console.log(total,'cuadros de biblioteca válidos');
for(const f of fs.readdirSync('ejemplos').filter(x=>x.endsWith('.json')))probar(require('../ejemplos/'+f));
const taller=require('../corto/taller.json');
assert.deepEqual(taller,require('../corto/coreografia.cjs'));
const escena=probar(taller);assert.equal(escena.cuadros,900);
assert.equal(escena.svg(0),escena.svg(1));
const libre={...F.preset('P01'),base:'libre'};
const sample=claves=>F.preparar({...libre,claves});
for(const key of [{falso:1},{manoR:'cualquiera'},{codoR:260},{t:1},{ojos:'E90'},{parpadeo:.5},{giro:'1'}])
 assert.throws(()=>sample([{t:0},{t:.5,...key},{t:1}]));
assert.throws(()=>F.preparar({...F.preset('P21'),claves:[{t:0,codoL:0},{t:1}]}));
assert.throws(()=>sample([{t:0,peso:100,flexion:0},{t:1}]).cuadro(0),/alcance/);
assert.throws(()=>F.alcanzar('R',400,0,0));
assert.throws(()=>F.preparar({...libre,base:'__proto__'}));
const c=sample([{t:0},{t:.5,cabeza:12},{t:1,cabeza:0}]);
assert.equal(c.estado(.25).cabeza,6);
const h=F.alcanzar('R',-215,-16,178,1);
assert(Math.abs(h.hombroR+h.codoR+h.munecaR-178)<1e-8);
assert.equal(c.cuadro(0),c.svg(0));
console.log('OK ·',total,'cuadros, interpolación, alcance y entradas inválidas');
