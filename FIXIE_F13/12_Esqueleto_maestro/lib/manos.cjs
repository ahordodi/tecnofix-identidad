'use strict';
// Mano anatómica R, dedos hacia arriba. El brazo L refleja el conjunto una vez.
// La cámara ve el pulgar en +X en vista palmar, en -X en vista dorsal.
module.exports=function manos({T,R,M,cel,line,rect,ell,path,patch,C,H,S1,S2,N,V,A,B,Y,K}){
 const socket=ell(0,0,47,29,N,10)+line('M-27 3 Q0 12 27 3',6,V);
 const cap=(d,s,w=10)=>cel(d,s,C,S1,w);
 const glove=cap('M-39 5Q-61 -17 -61 -66Q-62 -106 -27 -109H21Q62 -108 63 -68Q67 -22 38 5Q-1 20 -39 5Z',
 'M-55 -86Q-61 -40 -35 -3Q-7 18 37 8Q64 -8 63 -62Q35 -16 -14 -34Q-44 -48 -55 -86Z');
 const back=cap('M-40 3Q-63 -15 -61 -71Q-60 -91 -35 -94H30Q56 -93 59 -70L56 -26Q47 7 23 8Q-23 14 -40 3Z',
 'M-60 -72Q-59 -16 -40 3Q24 24 48 -6L56 -35Q11 -12 -24 -30Q-52 -40 -60 -72Z');
 // Dedo con una yema continua. Los segmentos emergen por detrás del metacarpo.
 function digit(x,y,w,h,a=0){
  const r=w/2;
  return T(x,y,R(a,rect(-r,-h,w,h,r,C,0)+
   line('M'+(-r+7)+' '+(-h+19)+' V-21 Q'+(-r+7)+' -10 0 -10H'+(r-7),8,S1)+
   rect(-r,-h,w,h,r,'none',9)));
 }
 // Pose local con dedos arriba. La rotación de la palma se controla
 // independientemente de la dirección del antebrazo en la pantalla.
 function articulada(pesos){
  const {open:o=0,point:p=0,down:d=0,think:t=0,fist:f=0,up:a=0,thumb:b=0,
   offer:v=0,half:h=0,touch:k=0,relaxed:r=0}=pesos;
  const roll=o+p+b+a+.60*v;
  const face=-Math.cos(Math.PI*roll);
  const side=Math.sin(Math.PI*roll);
  const width=1-.28*side;
  const closed=f+d+t+a+p+b;
  const front=p+a;
  const palm=M(width,1,back);
  // Pulgar del lado lejano. Se oculta al pasar de canto.
  const far=T(-48*width,-35,R(-27+12*closed,digit(0,15,44,87+9*k-22*closed)));
  let fingers='';
  const upLength=[151,166,154],foldLength=[118,126,121];
  for(let i=0;i<3;i++){
   const j=i-1,idx=i===2?1:0;
   const x=j*(38*face+12*v);
   const end=upLength[i]-9*r-30*(1-face*face)*(1-v)+(11-4*j*j)*o-26*h-4*k
    +(foldLength[i]-upLength[i])*closed+idx*(79*(d+p)+46*t)+v*(25-7*j);
   const spread=(o*13+v*6+k*5+r*3)*j*face;
   // Las tres falanges se pliegan horizontalmente en el pulgar arriba.
   const sx=x*(1-b)+b*6,sy=-69*(1-b)+b*(-77+j*35);
   const len=Math.max(41,end-69)*(1-b)+b*(74-j*5);
   fingers+=T(sx,sy,R(spread-90*b,digit(0,16,41,len+16)));
  }
  // El borde superior del guante deja ver los dedos al cerrar el puño.
  const w=Math.max(0,Math.min(1,(roll-.36)/.56+v*.58));
  const z=w*w*(3-2*w);
  const frontCap=M(width,1-.62*front-.77*b,back);
  const farView=T(48*(1+face),0,far);
  const palmThumb=T(45-7*b,-39-6*b,R(39*o+24*v-49*(p+a)-4*b,digit(0,16,48+8*b,82*o+79*v+87*(p+a)+148*b+49*(1-roll))));
  const nearView=T(43*(1-z),-40*(1-z),M(z,z,palmThumb));
  const crease=o>.01?T(0,-61,M(o,o,line('M-32 0Q-12 -9 13 1',6,S2))):'';
  return socket+(roll<.5?farView:'')+palm+fingers+frontCap+crease+
   (z>0?nearView:'');
 }
 function tool(type){
 const metal=cel('M-20 39V-177Q-87 -215 -45 -277L-21 -234L17 -236L33 -285Q90 -224 20 -177V39A35 35 0 1 1 -20 39Z',
 'M34 -277Q65 -222 6 -189L5 52Q24 81 -22 91Q43 111 20 39V-177Q92 -232 34 -277Z',S1,S2,12)+line('M-3 -170V-127',6,H)+ell(0,67,13,13,N,6);
 const drive=cel('M-11 -147V-266L-18 -299H18L11 -266V-147Z','M0 -146V-298H18L11 -266V-147Z',S1,S2,9)+cel('M-35 43Q0 66 35 43L29 -121L42 -145Q0 -163 -42 -145L-29 -121Z','M14 -147L42 -145L29 -121L35 43Q0 66 -35 43L9 35Z',A,B,10)+line('M-12 -123V-97 M-12 0V29',7,Y);
 const handle=type==='wrench'?metal:drive;
 return socket+glove+handle+[-92,-56,-22].map((y,i)=>T(-20+i*2,y,R(-90,digit(0,48,40,88-i*4)))).join('')+
  cap('M23 -9Q61 2 70 -47Q79 -89 41 -108Q13 -122 4 -104Q-5 -86 21 -72Q7 -36 23 -9Z',
  'M68 -76Q63 -40 19 -26L23 -9Q56 1 67 -36Z');
 }
 // Agarre en el borde de un equipo. Los dedos envuelven el canto, pulgar oculto.
 function grasp(){
  return socket+back+digit(-39,-47,39,65,-5)+digit(-3,-52,41,73)+digit(34,-50,39,65,4);
 }
 // Perfil sobre el teclado. Cada falange pivota desde el dorso de la mano.
 function typing(press){
  const palm=cap('M-8 -35Q18 -60 62 -55Q86 -53 85 -22L74 6Q51 32 -8 23Q-25 -3 -8 -35Z',
   'M-7 -6Q41 8 82 -26L74 6Q51 32 -8 23Q-24 1 -7 -6Z');
  const finger=(x,y,a)=>T(x,y,R(a,cap('M-8 -16Q33 -16 42 3L53 33Q55 53 38 54Q23 56 20 38L12 20L-6 17Q-26 16 -24 -1Q-23 -15 -8 -16Z',
   'M-23 -5L17 6L30 31Q31 48 52 37Q50 54 38 54Q23 56 20 38L12 20L-6 17Q-26 16 -23 -5Z',8)));
  const thumb=T(0,1,R(4,digit(46,43,35,56,34)));
  return R(90,socket)+thumb+finger(78,-36,19*press-8)+finger(62,-20,10-17*press)+palm+finger(41,-11,-6*press);
 }
 return {articulada,typing,tool,grasp};
};
