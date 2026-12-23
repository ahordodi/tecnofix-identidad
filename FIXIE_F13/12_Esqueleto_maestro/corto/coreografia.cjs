'use strict';
// Tiempo de dirección en segundos. Una pista independiente para cada control.
const F=require('../maestro.cjs');
const segundos=30, claves=new Map();
function en(s,datos){
 if(s<0||s>segundos)throw Error('Tiempo fuera de la toma');
 const k=claves.get(s)||{t:s/segundos};
 Object.assign(k,datos);
 claves.set(s,k);
}
function brazo(lado){
 return (s,h,c,m,mano,elevar=0)=>en(s,{['hombro'+lado]:h,['codo'+lado]:c,['muneca'+lado]:m,
  ['elevar'+lado]:elevar,...(mano?{['mano'+lado]:mano}:{})});
}
const R=brazo('R'),L=brazo('L');
const cuerpo=(s,peso,flexion,torso)=>en(s,{peso,flexion,torso});
const mira=(s,cabeza,giro,asentir,miradaX,miradaY,ojos)=>en(s,
 {cabeza,giro,asentir,miradaX,miradaY,...(ojos?{ojos}:{})});
const pie=(s,lado,x,y,angulo)=>en(s,{['pieX'+lado]:x,['subirPie'+lado]:y,['punta'+lado]:angulo});
const reposo=(s,lado)=>lado(s,26,-16,0,'relaxed');

// 0–4. Saludo a cámara. Las botas quedan apoyadas al inclinar el torso.
en(0,{escala:.93,y:35});
reposo(0,L);reposo(0,R);cuerpo(0,0,8,0);mira(0,0,0,0,0,0,'base');
cuerpo(.42,13,28,2);mira(.4,3,0,.45,0,.3);
L(.4,34,-21,-6,'half');R(.48,30,-18,2);
L(1.27,48,106,17,'open',13);R(1.2,23,-19,1);
cuerpo(1.26,-24,10,-3);mira(1.11,-6,.16,-.24,.12,-.32,'E03');
for(const [i,m] of [38,5,39,6,36,16].entries()){
 L(1.56+i*.29,47+2*(i%2),106,m,null,10+3*(i%2));
}
cuerpo(2.18,-19,19,-1);cuerpo(3.05,-27,10,-3);
mira(2.1,-2,.15,.18,.22,0);mira(3.05,-6,.09,-.23,.2,-.2);
L(3.54,40,39,4,'half');L(3.85,33,3,2,'relaxed');R(3.91,32,-19,-3);
cuerpo(3.94,0,23,0);mira(3.67,1,0,.32,0,.1,'base');

// 4–8. Una alerta a la izquierda. Apoya el peso antes de levantar el pie.
mira(4.02,0,0,0,-.1,0);mira(4.35,-8,-.85,-.6,-1.8,-.96,'E04');
cuerpo(4.4,30,13,4);L(4.45,39,-4,2,'half',12);R(4.39,36,-11,3,'half',12);
mira(4.99,-5,-.7,-.21,-1.5,-.55,'E02');cuerpo(5.05,48,32,2);
pie(5.04,'R',0,0,0);pie(5.4,'R',-17,65,-8);pie(5.8,'R',-59,0,0);
cuerpo(5.42,21,18,-1);cuerpo(5.89,-54,36,-4);
R(5.88,23,5,-8,'relaxed');L(5.88,31,-29,4,'relaxed');
cuerpo(6.44,-76,21,-5);mira(6.34,9,-.76,-.17,-1.63,-.67);
mira(7.16,-6,-.85,.18,-1.68,-.35,'E07');cuerpo(7.44,-69,29,-3);
R(7.48,23,-15,-2);L(7.55,36,-35,-6);

// 8–12. Inspección. La derecha toca el mentón y la izquierda queda en la cintura.
R(8.42,-32,-153,57,'think',7);L(8.4,47,-103,-12,'fist');
cuerpo(8.46,-29,13,-1);mira(8.37,6,-.38,.26,-1,-.54,'E05');
mira(9.12,8,-.21,-.27,.47,-1);R(9.16,-31,-151,55,null,10);
cuerpo(9.51,-23,18,1);mira(9.93,-4,-.64,-.13,-1.5,-.53);
R(10.07,-32,-153,57,null,5);mira(10.44,-5,-.57,.31,-1.4,-.3);
// La izquierda libera la cintura antes de que la derecha baje del mentón.
L(9.83,47,-103,-12);L(10.51,39,-52,-3,'half');L(10.87,39,-52,-3);
cuerpo(10.56,-17,38,3);R(10.59,8,-96,34,'half');R(11.18,30,-15,0,'half');
mira(11.12,-4,-.3,-.42,-.87,-.63,'E04');cuerpo(11.31,-33,17,-2);
L(11.65,44,-101,-11,'fist');
R(12.03,48,107,13,'point',12);mira(12.04,-3,-.55,-.47,-1.46,-.9,'E09');
cuerpo(12.05,-38,8,-2);

// 12–18. El índice pulsa el panel, arranca el diagnóstico y la mirada lo sigue.
R(12.64,45,105,8,null,7);mira(12.64,-6,-.8,-.25,-1.54,-.89,'E06');
cuerpo(12.7,-40,22,-2);
R(13.28,40,92,4,null,10);cuerpo(13.28,-54,11,-3);
R(13.58,42,99,5,null,8);cuerpo(13.66,-38,22,-1);
mira(13.63,-5,-.69,.13,-1.65,-.55);L(13.62,42,-94,-10);
R(13.96,30,49,3,'half');R(14.54,26,-12,2,'relaxed');L(14.61,27,-26,-1,'relaxed');
cuerpo(14.68,-19,12,1);mira(14.57,3,-.56,-.35,-1.34,-.93);
mira(15.58,-5,-.75,-.08,-1.63,-.68,'E02');cuerpo(15.74,-33,20,-2);
R(15.7,28,-18,-7);L(15.74,32,-19,-2);
mira(16.64,4,-.61,-.29,-1.47,-1);cuerpo(16.85,-22,11,0);
mira(17.49,-4,-.69,.12,-1.57,-.71,'E07');cuerpo(17.59,-38,26,-3);
R(17.58,25,-16,0);L(17.58,27,-20,0);

// 18–23. Resultado, presentación y aprobación.
mira(18.05,-7,-.64,-.52,-1.51,-.97,'E04');cuerpo(18.13,-12,10,2);
R(18.18,36,6,-3,'half',11);L(18.17,38,-7,0,'half',10);
R(18.94,19,83,3,'offer',7);L(18.95,27,-21,0,'relaxed');
cuerpo(18.95,-19,17,1);mira(18.83,4,-.05,.09,-.28,0,'E03');
mira(19.43,1,.05,.48,0,.13);mira(19.81,-3,0,-.12,0,-.14,'E09');
R(19.85,21,85,4,null,10);cuerpo(19.88,-28,10,-2);
R(20.55,32,56,14,'half');cuerpo(20.56,-26,33,1);
L(20.58,31,-7,2,'half');
R(21.34,38,105,36,'thumb',9);L(21.56,38,105,36,'thumb',9);
cuerpo(21.51,-25,10,-2);mira(21.41,-4,0,-.14,0,-.14,'E03');
cuerpo(21.85,-22,22,0);mira(21.85,1,0,.54,0,.22);
cuerpo(22.23,-28,12,-1);mira(22.25,-4,0,-.26,0,0);
R(22.55,38,105,36,null,7);L(22.55,38,105,36,null,7);
R(23.25,43,14,-3,'half');L(23.3,43,14,-3,'half');
cuerpo(23.38,-49,43,0);mira(23.37,0,0,.66,0,.24,'E01');

// 23–30. Festejo, vuelta al centro, agradecimiento y despedida.
R(24.08,59,98,4,'open',17);L(24.14,59,98,4,'open',17);
cuerpo(24.12,-36,8,-1);mira(24.11,-3,0,-.58,0,-.65,'E03');
cuerpo(24.61,-25,17,1);R(24.72,57,94,6,null,9);L(24.74,57,94,6,null,9);
cuerpo(25.09,25,29,3);pie(25.09,'R',-59,0,0);
pie(25.46,'R',-41,61,6);pie(25.85,'R',0,0,0);
R(25.39,33,36,2,'half');L(25.4,33,38,2,'half');R(25.72,26,-15,1,'relaxed');L(25.72,26,-15,1,'relaxed');
mira(25.56,2,0,.24,0,.24,'E08');cuerpo(25.92,1,25,0);
R(26.62,10,-127,16,'touch',8);cuerpo(26.69,-10,18,-2);
mira(26.57,-3,0,-.07,0,0,'E03');mira(27.08,2,0,1,0,.54,'E12');
cuerpo(27.1,3,48,2);R(27.2,10,-127,16,null,8);
mira(27.59,-4,0,-.18,0,-.13,'E03');cuerpo(27.63,-14,12,-2);
L(27.18,30,-13,0,'half');L(28.05,46,109,24,'open',13);
reposo(28.16,R);L(28.34,46,109,4,null,9);L(28.65,46,109,39,null,13);
L(28.94,46,109,11,null,8);L(29.56,31,24,2,'half');cuerpo(28.8,-18,17,-2);
mira(28.83,-5,.05,.16,0,0,'E11');mira(29.35,0,0,.19,0,0,'base');
cuerpo(29.67,4,21,1);reposo(29.83,L);cuerpo(30,0,8,0);mira(30,0,0,0,0,0,'base');
for(const s of [.49,3.7,5.81,7.92,10.56,13.43,15.75,17.72,19.89,23.39,25.84,29.27]){
 en(s-.087,{parpadeo:0});en(s,{parpadeo:1});en(s+.104,{parpadeo:0});
}
const clip={version:2,nombre:'Fixie · Alerta en el taller',base:'libre',segundos,bucle:true,claves:[...claves.values()].sort((a,b)=>a.t-b.t)};
module.exports=clip;
if(require.main===module){
 const anim=F.preparar(clip);
 for(let i=0;i<anim.cuadros;i++)anim.cuadro(i);
 require('fs').writeFileSync(require('path').join(__dirname,'taller.json'),JSON.stringify(clip,null,2)+'\n');
 console.log(clip.claves.length,'claves ·',anim.cuadros,'cuadros');
}
