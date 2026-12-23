// Verifica físicamente cada contacto y cada cadena cadera-rodilla-tobillo.
const F=require('../maestro.cjs'),assert=require('node:assert/strict');
const trace=console.error,trazas=[];
try{
 process.env.GAIT_LOG='1';
 console.error=s=>trazas.push(JSON.parse(s));
 for(const [id,v] of [['P21',843],['P22',843],['P23',651],['P24',1500]]){
  trazas.length=0;
  const a=F.preparar(F.preset(id));
  for(let i=0;i<a.cuadros;i++)a.cuadro(i);
  assert.equal(trazas.length,a.cuadros*2);
  const G=F.rig.marcha,P=F.rig.piernas;
  for(const {q,near,x,y,fx,fy,kx,ky,rot} of trazas){
   const side=near?-1:1,r=rot*Math.PI/180;
   const pivot=G.anchoBota*(rot<0?-79:177);
   const dy=fy+152*Math.cos(r)+pivot*Math.sin(r)-(G.pieY-side*G.profundidad+152);
   const dx=fx-(id==='P24'?207:id==='P23'?168:223)-side*G.pieX+q*v-pivot*(1-Math.cos(r))-152*Math.sin(r);
   assert(Math.abs(Math.hypot(kx-x,ky-y)-182*P.muslo[1]/180)<1e-5);
   assert(Math.abs(Math.hypot(fx-kx,fy-ky)-233*P.tibia[1]/235)<1e-5);
   if(q<(id==='P24'?.34:.556))assert(Math.abs(dx)+Math.abs(dy)<1e-5);
   else assert(dy<.001);
  }
  console.log(id,'·',a.cuadros,'cuadros con paso verificado');
 }
}finally{console.error=trace;delete process.env.GAIT_LOG}
