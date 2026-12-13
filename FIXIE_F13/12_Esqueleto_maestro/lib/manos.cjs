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
 const pad=cap('M40 -19Q9 -23 7 -44Q6 -63 26 -72L51 -77Q71 -77 70 -57Q67 -25 40 -19Z',
  'M9 -43Q28 -37 62 -65Q73 -52 52 -26Q33 -10 9 -43Z');
 function open(fold=0){
  const f=1-fold;
  const fingers=digit(-39,-64,40,62+36*f,-14*f)+digit(0,-71,42,64+49*f,0)+digit(38,-65,41,63+41*f,13*f);
  // Base ancha del pulgar unida al borde de la palma.
  const body=cap('M-40 3Q-67 -24 -61 -89Q-21 -102 20 -94Q54 -91 56 -70L56 -57Q86 -95 105 -78Q121 -63 103 -44L64 -8Q29 19 -40 3Z',
   'M-60 -88Q-71 -26 -40 3Q36 20 64 -8L104 -45Q119 -65 103 -76Q101 -58 73 -47Q51 -24 28 -25Q-39 -11 -60 -88Z',11);
  return socket+fingers+body+line('M56 -57 Q31 -44 28 -25',8)+line('M-35 -63Q-11 -72 11 -63',6,S2);
 }
 function relaxed(curl=0){
  // Dorso. Al bajar el brazo el pulgar queda junto a la cadera.
  const h=1-curl;
  const fingers=[[-37,56+26*h],[-1,62+27*h],[35,54+21*h]].map(([x,l],i)=>
   T(x,-62,R(-7+i*2,cap('M-19 -5L-21 -'+(l-28)+'Q-20 -'+l+' 9 -'+l+'Q34 -'+l+' 28 -'+(l-20)+'L17 -9Z',
    'M-18 -13L-20 -'+(l-25)+'Q-16 -'+(l+5)+' 17 -'+l+'Q-4 -'+(l-15)+' -4 -28L0 -9Z',9)))).join('');
  const thumb=cap('M-35 -24Q-86 -18 -91 -75Q-93 -99 -75 -104Q-59 -107 -52 -86L-36 -70Z',
   'M-85 -48Q-95 -96 -75 -104Q-59 -107 -52 -86Q-75 -90 -72 -46Z');
  return socket+fingers+thumb+back;
 }
 function rest(){return R(180,relaxed())}
 // El puño en pronación oculta el pulgar detrás de los dedos.
 function fist(dorsal=false){
  const knuckles=digit(-40,-55,43,69,-3)+digit(0,-58,43,74)+digit(38,-56,41,69,4);
  const tucked=cap('M53 -23Q78 -46 63 -78Q51 -89 10 -85Q-8 -85 -11 -69Q-12 -53 16 -46L24 -27Z',
   'M-10 -70Q6 -52 59 -66Q70 -51 53 -23L24 -27L16 -46Q-11 -51 -10 -70Z');
  return dorsal?socket+knuckles+back:socket+glove+knuckles+tucked;
 }
 function half(dorsal){
  if(dorsal)return relaxed(.73);
  return socket+glove+digit(-38,-60,40,79,-7)+digit(0,-64,41,83)+digit(37,-58,40,78,7)+pad;
 }
 function up(){
  // El pulgar nace en la base radial del puño, no en la fila de nudillos.
  const palm=cap('M-44 5L-57 -54Q-69 -110 -25 -123Q-2 -135 4 -155L9 -181Q13 -203 34 -202Q60 -202 60 -166L57 -132Q86 -102 74 -52Q72 -16 34 4Q2 15 -44 5Z',
   'M35 -201Q60 -202 60 -166L57 -132Q86 -105 74 -50Q70 -8 34 4Q9 17 -44 5L-50 -22Q33 -12 43 -63Q55 -93 36 -129Q53 -188 35 -201Z',12);
  const folded=cap('M-56 -127H-3Q24 -123 21 -103Q19 -92 12 -88Q29 -72 13 -53Q24 -25 -5 -19H-45Q-75 -20 -63 -52Q-86 -65 -72 -86Q-93 -117 -56 -127Z',
   'M-70 -121Q-61 -107 -61 -87L-57 -52Q-58 -32 -30 -32H12Q8 -15 -43 -19Q-75 -17 -63 -52Q-86 -65 -72 -86Q-92 -110 -70 -121Z');
  return socket+palm+folded+line('M-72 -86Q-45 -91 12 -88M-63 -52Q-35 -55 13 -53',9)+line('M23 -119Q36 -113 49 -113',7);
 }
 function point(curl=0){
  return socket+glove+digit(33,-72,44,130-72*curl,2)+digit(-42,-49,42,66,-5)+digit(-4,-56,42,69,0)+
   cap('M43 -14Q79 -37 56 -73Q40 -87 3 -78Q-21 -69 -5 -50Q6 -41 17 -43Q22 -22 43 -14Z',
   'M-8 -64Q20 -43 59 -67Q76 -39 43 -14L17 -43Q-4 -41 -8 -64Z');
 }
 function dorsalPoint(curl=0){
  const thumb=cap('M-38 -17Q-85 -21 -83 -78Q-77 -109 -53 -87L-33 -52Z','M-82 -77Q-78 -103 -55 -88L-61 -39Q-87 -51 -82 -77Z');
  return socket+digit(-34,-58,42,141-64*curl,-2)+digit(6,-55,40,67,0)+digit(42,-56,39,61,6)+thumb+back;
 }
 function thinking(){return R(-9,dorsalPoint(.48))}
 // Vista lateral supinada, pulgar cerca de la muñeca y tres puntas escalonadas.
 function offer(){
  const far=cap('M-46 -18L-89 -35L-137 -67Q-159 -81 -170 -61Q-184 -44 -155 -25L-98 15Z',
   'M-172 -57L-126 -30L-65 -8L-95 16L-163 -30Z');
  const palm=cap('M8 -29Q-19 -41 -68 -20L-108 -24L-153 -43Q-174 -51 -180 -32Q-185 -11 -151 6L-102 33Q-44 56 7 29Z',
   'M-179 -33Q-174 -9 -118 8Q-45 39 8 9L7 29Q-45 56 -103 33L-153 5Q-188 -10 -179 -33Z',11);
  const thumb=cap('M-6 -17Q-9 -42 -36 -52L-76 -78Q-99 -92 -109 -77Q-121 -60 -96 -44L-68 -16Z',
   'M-108 -79Q-101 -55 -49 -39L-22 -26L-67 -16L-96 -44Q-121 -60 -108 -79Z');
  const middle=cap('M-50 -15L-96 -22L-163 -58Q-184 -67 -192 -48Q-199 -28 -172 -14L-91 23Z',
   'M-191 -46Q-190 -27 -115 -6L-91 23L-177 -17Z');
  return R(90,socket)+thumb+far+middle+palm+line('M-153 2L-121 13Q-102 21 -74 17',7);
 }
 function touch(){
  return socket+digit(-36,-57,37,85,-6)+digit(0,-61,39,90)+digit(34,-58,38,79,5)+
   cap('M-43 -11Q-79 -14 -97 -61Q-104 -82 -85 -89Q-71 -94 -53 -68L-27 -47Z','M-96 -76Q-85 -54 -45 -37L-44 -11Q-82 -17 -96 -76Z')+back;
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
 function perfil(giro){
  const t=(giro-60)/39;
  const giroPulgar=T(-43+86*t,-12,R(-9+18*t,digit(0,-8,48,85)));
  const mano=cap('M-36 5Q-58 -34 -42 -95Q-8 -121 34 -99Q60 -52 33 3Q7 18 -36 5Z',
   'M-44 -82Q-26 -18 44 -52Q50 -27 33 3Q7 18 -36 5Q-53 -37 -44 -82Z');
  return socket+giroPulgar+digit(-22,-51,43,76)+digit(19,-54,42,83)+mano;
 }
 return {perfil,typing,open,rest,half,fist,point,dorsalPoint,up,offer,touch,thinking,tool,grasp};
};
