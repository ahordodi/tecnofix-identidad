// Ejecutar desde la raíz con node tools/crear_gesto.cjs > gesto.json
const F=require('../maestro.cjs');
const meta=F.alcanzar('R',-215,-16,178,1);
const clip={
 version:2,nombre:'Confirmación con brazo derecho',base:'libre',segundos:2.6,bucle:true,
 claves:[
  {t:0},
  {t:.13,flexion:25,manoR:'half',hombroR:37,codoR:12},
  {t:.31,flexion:10,manoR:'thumb',ojos:'E03',...meta},
  {t:.5,asentir:.6},
  {t:.65,asentir:0,...meta},
  {t:.74,manoR:'half',ojos:'base'},
  {t:.88,manoR:'relaxed',hombroR:33,codoR:6,munecaR:0},
  {t:1,flexion:8,hombroR:26,codoR:-16}
 ]
};
const a=F.preparar(clip);
for(let i=0;i<a.cuadros;i++)a.cuadro(i);
console.log(JSON.stringify(clip,null,2));
