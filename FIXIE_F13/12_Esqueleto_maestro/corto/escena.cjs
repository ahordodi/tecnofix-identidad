'use strict';
// Todo el decorado se dibuja en el mismo viewBox SVG que el personaje.
const tinta='#142C3A',hueso='#FFFAEF',naranja='#FF8B15',azul='#75D4E7';
const sat=x=>Math.min(1,Math.max(0,x)),suave=x=>sat(x)**2*(3-2*sat(x));
const tramo=(s,a,b)=>suave((s-a)/(b-a));
const grupo=(x,y,k,art)=>'<g transform="translate('+x+' '+y+') scale('+k+')">'+art+'</g>';
const trazo=(d,c=tinta,w=10)=>'<path d="'+d+'" fill="none" stroke="'+c+'" stroke-width="'+w+'"/>';
const caja=(x,y,w,h,r,c,sw=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+c+'" stroke="'+tinta+'" stroke-width="'+sw+'"/>';
const punto=(x,y,r,c)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'"/>';
function destellos(s,t,x,y,r,n=7){
 const q=sat((s-t)/.66);
 if(!q||q===1)return '';
 let out='';
 for(let i=0;i<n;i++){
  const a=(i*360/n)+16,l=suave(q)*r;
  out+='<g transform="rotate('+a+')">'+trazo('M0 '+(-l-r*.45)+'v'+(-r*.48*Math.sin(Math.PI*q)),i%2?naranja:hueso,14*(1-q)+4)+'</g>';
 }
 return grupo(x,y,1,out);
}
function equipo(s){
 if(s<3.86||s>20.62)return '';
 const aparece=tramo(s,3.86,4.26)*(1-tramo(s,20.18,20.62));
 const toque=13.28,exito=17.85, pulso=tramo(s,toque-.085,toque)*(1-tramo(s,toque,toque+.18));
 const progreso=tramo(s,toque,exito);
 const rebote=1+.07*Math.sin(19*(s-4.26))*tramo(s,4.26,4.35)*(1-tramo(s,4.35,4.66));
 const flotacion=8*Math.sin((s-4)*3)*(1-tramo(s,11,12));
 let icono='';
 if(s<toque){
  const k=1+.09*Math.sin(6*s);
  icono=grupo(0,0,k,'<path d="M-9 -47Q0 -63 9 -47L58 33Q65 49 48 49H-48Q-65 49 -58 33Z" fill="'+naranja+'"/>'+trazo('M0 -19V9',tinta,14)+punto(0,29,7,tinta));
 }else if(s<exito){
  icono=caja(-84,-14,168,28,14,'#395268')+caja(-84,-14,Math.max(6,168*progreso),28,14,azul);
  for(let j=-1;j<=1;j++)icono+=punto(j*23,-39,5+3*Math.sin(9*s-j*1.9),hueso);
 }else{
  const k=tramo(s,exito,exito+.28);
  icono=grupo(0,0,k,punto(0,0,49,azul)+trazo('M-24 0L-6 18L26 -20',tinta,13));
 }
 const portatil=caja(-128,-91,256,187,22,hueso,11)+caja(-111,-70,222,145,11,tinta)+
  punto(0,-80,4,tinta)+icono+caja(-150,88,300,27,13,hueso,11)+trazo('M-26 97H26',tinta,7);
 const click=tramo(s,11.54,12.12)*(1-tramo(s,13.34,13.68));
 const boton=click?grupo(-95,175+70*click,click*(1-.2*pulso),punto(0,0,55,tinta)+punto(0,0,44,naranja)+
  trazo('M0 -24V-4',tinta,8)+trazo('M-14 -13A22 22 0 1 0 14 -13',tinta,8)):'';
 const cable=click?trazo('M-37 115 V144 Q-37 164 -57 164 H-75 Q-95 164 -95 184 V'+(184+59*click),tinta,10):'';
 return grupo(-500,-542+flotacion,aparece,grupo(0,0,rebote,portatil)+cable+boton)+
  destellos(s,toque,-595,-297,75,6)+destellos(s,exito,-500,-542,138,7);
}
module.exports=function escena(svg,s){
 const piso='<ellipse cx="-10" cy="631" rx="371" ry="34" fill="#89ACBE"/>';
 const fondo=caja(-710,-924,1420,1776,0,'#B6D4E0')+piso+equipo(s);
 const fx=destellos(s,23.93,-470,-515,98)+destellos(s,24.09,412,-522,98);
 const inicio=svg.indexOf('>')+1;
 return svg.slice(0,inicio)+fondo+svg.slice(inicio,-6)+fx+'</svg>';
};
