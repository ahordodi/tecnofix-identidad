// Fixie F13 v2. Las variantes se dibujan con las mismas piezas y ajustes.
const rig=require('../rig.json'),{at,D,S,data}=require('./acciones.cjs');
const {cabeza:H0,brazos:B0,piernas:P,marcha:G,paleta:color}=rig;
const {linea:K,marfil:C,luz:H,sombra:S1,metal:S2,tinta:N,visor:V,naranja:A,naranjaOscuro:Bcolor,brillo:Y}=color;
const B=Bcolor;
module.exports=function dibujar(job,u,width,ctrl){
 const BRA=B0;
const tr=(tf,content)=>'<g transform="'+tf+'">'+content+'</g>',T=(x,y,s)=>tr('translate('+x+' '+y+')',s),R=(a,s)=>tr('rotate('+a+')',s),M=(x,y,s)=>tr('scale('+x+' '+y+')',s);
const path=(d,fill=C,w=15,stroke=K)=>'<path fill="'+fill+'" stroke="'+(w?stroke:'none')+'" stroke-width="'+w+'" d="'+d+'"/>';
const line=(d,w=7,col=K)=>path(d,'none',w,col),patch=(d,c)=>path(d,c,0),cel=(d,shade,fill=C,sh=S1,w=15,extra='')=>patch(d,fill)+patch(shade,sh)+extra+line(d,w);
const ell=(x,y,rx,ry,f=C,w=10,c=K)=>'<ellipse cx="'+x+'" cy="'+y+'" rx="'+rx+'" ry="'+ry+'" fill="'+f+'" stroke="'+(w?c:'none')+'" stroke-width="'+w+'"/>';
const rect=(x,y,w,h,r,fill=C,sw=10)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+fill+'" stroke="'+(sw?K:'none')+'" stroke-width="'+sw+'"/>';
const pin=(x,y,r=10)=>ell(x,y,r,r,S2,6)+ell(x-2,y-2,r*.42,r*.42,H,0);
const {cos,sin,PI}=Math,rad=PI/180;
const sat=a=>Math.max(0,Math.min(1,a)),ease=a=>(a=sat(a),a*a*(3-2*a)),mix=(x,y,k)=>x+(y-x)*k,pulse=(u,a,b,c,d)=>ease((u-a)/(b-a))*ease((d-u)/(d-c));
function joint(x,y,r){return ell(x,y,r,r,N,12)+ell(x,y,r*.64,r*.64,V,7)+ell(x,y,r*.27,r*.27,K,0)+line('M'+(x-.65*r)+' '+(y-.52*r)+'q'+(.18*r)+' '+(-.29*r)+' '+(.55*r)+' '+(-.29*r),6,S2)}
function face(p,expression,n,u){
 const tilt=p.nod, turn=p.turn, yaw=turn*.48, pitch=tilt*.27, dx=79*sin(yaw), dy=101*sin(pitch);
 const fin=cel('M-6 -133L33 -211 Q40 -225 56 -225H101Q123 -225 130 -200L158 -111Z',
   'M96 -225Q123 -225 130 -200L158 -111L103 -126Z',A,B,15,line('M30 -172 L49 -206 H81',8,Y));
 let ears='';
 for(let m of [-1,1]){
  const d=1-m*.54*turn;
  ears+=T(m*(204-14*Math.abs(turn)),11-tilt*13,M(m*d,1,ell(20,0,33,61,S1,15)+rect(-33,-75,56,149,20,C,0)+patch('M-18 38 Q10 38 23 4V52Q23 74 4 74H-25Z',S1)+rect(-33,-75,56,149,20,'none',13)+line('M-4 43H22',7)));
 }
 const hull='M-186 48V-39C-186 -121 -129 -157 -54 -157H54C138 -157 186 -114 186 -39V48C186 117 141 146 71 146H-71C-145 146 -186 115 -186 48Z';
 const shade='M109 -146Q189 -118 186 -39V48C186 117 141 146 71 146H-71Q-160 146 -181 86Q-135 112 -66 112H67Q147 112 147 44V-56Q147 -112 109 -146Z';
 let head=T(dx*.54,-dy*.12,fin)+ears+cel(hull,shade,C,S1,16,line('M-156 -71 Q-138 -129 -66 -132',9,H));
 if(Math.abs(turn)>.015){
  let q=Math.abs(turn);
  head+=M(Math.sign(turn),1,patch('M-178 -38Q-169 -99 '+(-165+70*q)+' -132Q'+(-175+53*q)+' -92 '+(-175+53*q)+' -22V58Q'+(-174+53*q)+' 107 '+(-152+67*q)+' 130Q-178 119 -178 45Z',S1)+line('M'+(-170+70*q)+' -127Q'+(-176+54*q)+' -86 '+(-176+54*q)+' -22V58Q'+(-176+54*q)+' 96 '+(-147+62*q)+' 126',6));
 }
 const w=153*cos(yaw),fh=63*cos(pitch),centerY=dy+10;
 const vx=dx,vy=centerY;
 let mask=rect(-w,-fh,2*w,2*fh,46,S2,9)+rect(-w+10,-fh+10,2*w-20,2*fh-21,37,N,8);
 mask+=patch('M'+(-w+15)+' 8V-13Q'+(-w+15)+' -47 '+(-w+49)+' -47H'+(w-49)+'Q'+(w-22)+' -47 '+(w-16)+' -24Q12 -49 '+(-w+15)+' 8Z',V);
 mask+=line('M'+(-w+25)+' -21 q6 -16 25 -16 h12',6,'#7393AA');
 const expr=data.expressions[expression].eyes;
 for(let ix=0;ix<2;ix++){
  const sign=ix===0?-1:1;
  let e=expr[ix],f=1-turn*sign*.1,x=sign*61*cos(yaw)+p.gaze_x*6,y=p.gaze_y*6+(e.cy-44.7)*4;
  const eyeH=Math.max(6,e.h*4.9*(1-p.blink))*f,eyeW=e.w*5.65*f*(n===19&&expression==="E04"?1.36:1);
  mask+=T(x,y,R(expression==="E07"?e.rot*1.97:e.rot, e.kind==='arc'?
    line('M-23 9 Q0 '+(9-(1-p.blink)*57)+' 23 9',15,C):
    rect(-eyeW/2,-eyeH/2,eyeW,eyeH,Math.min(eyeH,eyeW)*.5,C,0)));
 }
 let face=T(vx,vy,mask);
 for(const m of [-1,1]){
  let px=m*91*cos(yaw)+dx*.93;
  face+=pin(px,-92+dy*.83,8)+pin(px,103+dy*.78,8);
  const xx=m*116*cos(yaw)+dx*.98;
  face+=line('M'+(m*59+dx*.65)+' -154 Q'+xx+' -143 '+xx+' '+(vy-60),6);
 }
 return head+face+line(hull,15);
}
function body(){
 const d='M-180 -143 Q-174 -209 -121 -278 Q-94 -310 -46 -310H46Q96 -310 122 -278Q177 -211 180 -143Q182 -90 126 -59H-126Q-182 -91 -180 -143Z';
 return rect(-108,-87,216,100,28,N,14)+line('M-101 -31H100',10,K)+line('M-73 -19H40',6,V)+
 cel(d,'M67 -305 Q112 -296 132 -261Q174 -202 180 -143Q182 -90 126 -59H-126L-153 -81Q140 -69 124 -183Q110 -245 67 -305Z',C,S1,15)+
 patch('M-134 -261Q-179 -188 -174 -144Q-171 -123 -155 -115Q-152 -190 -103 -276ZM134 -261Q179 -188 174 -144Q171 -123 155 -115Q152 -190 103 -276Z',N)+
 cel('M-109 -155L-68 -224Q-63 -233 -48 -233H48Q62 -233 68 -224L109 -155Z','M47 -232Q65 -232 68 -224L109 -155H-107L-94 -176H45Q69 -176 47 -232Z',A,B,11,line('M-74 -185L-54 -217H-15',8,Y))+
 cel('M-164 -99L-135 -145Q-126 -163 -103 -163H103Q126 -163 135 -145L164 -99Q143 -61 102 -58H-102Q-145 -61 -164 -99Z',
 'M113 -160Q135 -147 163 -99Q143 -61 102 -58H-102Q-141 -62 -164 -99Q-119 -87 -70 -89H62Q109 -90 113 -160Z',C,S1,12)+pin(-92,-117,9)+pin(92,-117,9)+pin(-85,-263,8)+pin(85,-263,8);
}
const pelvis=cel('M-120 -4Q0 16 120 -4L146 40Q89 70 39 122Q0 131 -39 122Q-89 70 -146 40Z','M-139 34Q0 63 114 12L146 40Q89 70 39 122Q0 131 -39 122Z',C,S1,14);
function leg(p,m){
 const s=m===1?'R':'L',a=p['hip_'+s],k=p['knee_'+s],b=p['ankle_'+s];
 return T(-P.caderaX*m,P.caderaY,R(a,M(m,1,thigh+T(...P.muslo,R(k,shin+T(...P.tibia,R(b,boot)))+joint(0,0,47)))));
}
const {articulada,typing,tool,grasp}=
 require('./manos.cjs')({T,R,M,cel,line,rect,ell,path,patch,C,H,S1,S2,N,V,A,B,Y,K});
// Lado anatómico y gesto, constantes a lo largo del clip. Al bajar el
// brazo se recorre el mismo camino de vuelta sin invertir el pulgar.
function gesto(n,id,active){
 if(n===3||n===6)return active==='relaxed'?'relaxed':'offer';
 if(n===19)return 'open';
 if(n===13&&id==='R')return 'down';
 if(n===14&&id==='R')return 'thumb';
 if(n===26)return 'fist';
 if(n===10||n===23&&id==='R')return 'up';
 return active;
}
function arm(s,p,m,n,u){
 const id=m===1?'R':'L',lift=p['lift_'+id];
 let a=p['shoulder_'+id]*m,b=a+p['elbow_'+id],c=b+p['wrist_'+id];
 const mode=s.hands[id];
 // El gesto de presentar sale de la misma orientación en ambos lados.
 if(n===6||n===3&&id===(s.presenta||'L')){
  const k=pulse(u,.065,.335,.655,.94);
  const destino=102;
  const centro=pulse(u,.28,.385,.63,.735);
  a=mix(mix(26,16,k),a,centro);
  b=mix(mix(10,destino,k),b,centro);
  c=b+mix(4*k,p['wrist_'+id],centro);
 }
 let hand;
 if(mode==='wrench'||mode==='driver')hand=R(c-180,tool(mode));
 else{
  let weights;
  if(n===0)weights=ctrl['dedos'+id];
  else{
   const active= n===26?'fist':s.hands[id];
   // Las claves discretas de la biblioteca original solo indican el destino.
   const pose=gesto(n,id,active);
   const value=pose==='relaxed'?0:n===26?ease(p.flight/100):
    n===10?pulse(u,.095,.32,.46,.705):
    n===2?pulse(u,.11,.32,.68,.915):
    n===14?pulse(u,.17,.365,.69,.925):
    pulse(u,.13,.327,.665,.865);
   weights={relaxed:1-value};
   if(pose!=='relaxed')weights[pose]=value;
  }
  hand=R(c-180,articulada(weights));
 }
 let foreshorten=1;
 if([4,2,8,11,12,18,19,10].includes(n)&&b>0)foreshorten-=.34*Math.pow(Math.sin(Math.min(b,180)*rad),6)*ease((b-15)/50);
 if([3,6].includes(n))foreshorten-=.08*ease((b-23)/54);
 if(n===15)foreshorten-=.35*pulse(u,.15,.265,.755,.86);
 if(n===23&&id==='L')foreshorten-=.095;

 const x=-BRA.hombroX,y=BRA.hombroY-lift;
 const ex=x-BRA.brazo*sin(a*rad),ey=y+BRA.brazo*cos(a*rad);
 const fx=ex-BRA.antebrazo*sin(b*rad)*foreshorten,fy=ey+BRA.antebrazo*cos(b*rad)*foreshorten;
 const wrap=children=>M(m,1,children);
 const size=1.03;
 return [wrap(T(x,y,R(a,upper))+T(x,y,shoulder)),wrap(T(ex,ey,R(b,M(1,foreshorten,fore))+joint(0,0,39))),wrap(T(fx,fy,M(size,size,gloved(hand,m))))];
}
function render(id,u,width,num){if(id==="D00")return extra(num,u,width);
 let n=+id.slice(1),s=at(id,u),p={...s.params},v=pulse(u,.12,.34,.66,.9);
 if(n===2){
  const arriba=pulse(u,.06,.32,.655,.945);
  p.shoulder_L=-26-14*arriba;
  p.elbow_L=-16+133*arriba;
  p.wrist_L=arriba*(17+18*sin(2*PI*(u-.27)*4.5));
 }
 // Las acciones rápidas mantienen el alcance, con más cuadros de
 // anticipación y frenado para evitar latigazos de la muñeca.
 if([4,10,19].includes(n)){
  for(const lado of ['R','L']){
   const shift=lado==='L'&&n!==10?.018:0;
   const z=u-shift;
   const reach=n===10?pulse(z,.036,.316,.439,.729):
    n===4?pulse(z,.04,.316,.625,.962):pulse(z,.045,.365,.647,.955);
   const sign=lado==='R'?1:-1;
   const a=n===19?67:n===10?56:54+6*sin(4*PI*u);
   const b=n===19?201:n===10?159:157+5*sin(5*PI*u);
   p['shoulder_'+lado]=sign*mix(26,a,reach);
   p['elbow_'+lado]=mix(-16,b-a,reach);
   p['wrist_'+lado]=reach*(n===19?-11:n===4?7*sign*sin(6*PI*u):0);
  }
 }
 if(n===14||n===18){
  const factor=pulse(u,.052,.365,.635,.955);
  const medio=pulse(u,.31,.39,.615,.705);
  const a=n===14?38:50,b=n===14?143:160;
  p.shoulder_R=mix(26,a,factor);
  p.elbow_R=mix(-16,b-a,factor);
  p.wrist_R=mix((n===14?34:11)*factor,p.wrist_R,medio);
 }
 if(n===5){p.turn-=.19*v;p.nod+=.13*v;
   const q=S.arm('R',62,-33,-127);
   for(const key in q)p[key]=mix(data.default[key],q[key],pulse(u,.105,.365,.642,.94));
 }
 if(n===21)p.gaze_y-=.45*v;
 if(n===4||n===19||n===10){p.lift_L+=6*v;p.lift_R+=6*v}
 if(n===14||n===18||n===16)p.head+=1.3*v*sin((u-.17)*PI*4);
 if(n===23||n===24)p.wrist_L+=7;
 if(n===14){p.turn-=.27*v}
 if(n===9||n===1){p.nod-=.11*sin(u*4*PI)}
 if(n===22){p.turn*=1.19;p.gaze_x+=1.1*v;p.head+=3*v}
 if(n===15){p.head-=3*v;p.gaze_x+=1.35*sin(4*PI*u)*v;p.nod+=.2*v}
 if(n===7){p.nod*=1.34;p.head+=p.nod*2.3;}
 if(n===11||n===12)p.turn*=1.22;
 if(n===17)p.nod-=.14*v;
 if(n===23)p.turn=.27*v;
 if(n===10)p.nod+=.43*pulse(u,.47,.55,.56,.68);
 if(n===13)p.nod+=.15*v;
 if(n===19)p.head+=3*v;
 return frontal(p,s,n,u,width,n===4?1470:1420);
}
function pieces(){
 const thigh=cel('M-70 10Q-37 -43 32 -12 Q92 30 61 112L27 173H-56Q-107 90 -70 10Z','M-70 10Q-57 -8 -33 -12Q-62 96 49 131L27 173H-56Q-107 90 -70 10Z')+line('M-45 3Q-74 54 -47 126',7)+pin(-65,86,8);
 const shin=cel('M-124 185Q-118 34 -57 23Q3 11 51 32Q91 80 81 175L55 249H-113Q-133 231 -124 185Z','M47 31Q91 80 81 175L55 249H-113Q-133 231 -124 185Q-81 218 -13 188Q51 155 47 31Z')+
 line('M-105 94Q-22 51 70 91',9)+line('M-94 154Q-95 132 -90 118',9,H)+pin(-75,112,9)+pin(43,110,9)+pin(-85,177,8)+pin(35,176,8);
 const boot=cel('M-179 132Q-173 3 -54 -8Q84 -17 99 127Q-22 169 -179 132Z','M40 12Q95 43 99 127Q-22 169 -179 132L-173 95Q-121 120 -10 96Q50 80 40 12Z')+line('M-157 94Q-137 31 -60 24Q43 16 69 98',8)+line('M-118 80Q-98 56 -72 54',9,H)+pin(40,83,9)+cel('M-182 116Q-51 139 103 116L108 164Q-27 190 -186 163Z','M-184 144Q-20 160 106 133L108 164Q-27 190 -186 163Z',V,N,14);
 return {thigh,shin,boot};}
function arms(){ const shoulder=cel('M-123 1C-109 -70 -59 -121 5 -119Q74 -120 111 -76Q58 -32 39 49Q-49 58 -123 1Z',
 'M-114 -26Q-45 21 15 4Q30 -57 76 -102L111 -76Q58 -32 39 49Q-49 58 -123 1Z',C,S1,15,line('M-80 -52Q-52 -91 -6 -94',9,H))+pin(-12,-34,11);
 const upper=cel('M-49 -3Q0 -33 46 -6L55 111Q35 161 0 177Q-53 144 -58 105Z','M19 -10L46 -6L55 111Q35 161 0 177Q-53 144 -58 105Q12 141 19 -10Z')+path('M-54 29Q-12 60 49 41L52 71Q-3 91 -55 58Z',N,10);
 const fore=cel('M-52 10Q-115 60 -78 167Q-7 144 61 170Q108 52 49 11Q-5 -15 -52 10Z','M31 3Q70 127 -86 128L-78 167Q-7 144 61 170Q112 48 49 11Z')+
 line('M-81 66Q-20 32 75 64',8)+pin(32,94,11)+line('M-65 89L-64 107',8,H)+path('M-80 151Q-3 132 66 153L56 188Q-3 169 -67 186Z',N,12);
return {shoulder,upper,fore}}
const pieces0=pieces(),arms0=arms(),{boot}=pieces0,{shoulder}=arms0;
const thigh=M(1,P.muslo[1]/180,pieces0.thigh),shin=M(1,P.tibia[1]/235,pieces0.shin);
const upper=M(1,BRA.brazo/167,arms0.upper),fore=M(1,BRA.antebrazo/185,arms0.fore);
function gloved(hand,m){
 const k=rig.manos.escala;
 return '<g data-mano="'+(m===1?'R':'L')+'">'+M(k,k,hand)+'</g>';
}
function frontal(p,s,n,u,width,w){
 const right=arm(s,p,1,n,u),left=arm(s,p,-1,n,u);
 const top=collar+body()+right[0]+left[0]+right[1]+left[1]+look(p,s.expression,n)+right[2]+left[2];
 return media(T(p.root_x,p.root_y,leg(p,1)+leg(p,-1)+pelvis+R(p.body,top)),width,w);
}
const tau=PI*2, wave=(u,delay=0)=>sin(tau*(u-delay)), blink=(u,t,r=.036)=>Math.pow(cos(PI*.5*sat(Math.abs(u-t)/r)),2);
function look(p,e,n=0){
 const head={...p,head:p.head+ctrl.cabeza,turn:Math.max(-1.25,Math.min(1.25,p.turn+ctrl.giro)),nod:Math.max(-1.35,Math.min(1.5,p.nod+ctrl.asentir)),
 gaze_x:p.gaze_x+ctrl.miradaX,gaze_y:p.gaze_y+ctrl.miradaY,blink:Math.max(p.blink,ctrl.parpadeo)};
 return T(H0.giroX*head.turn,-H0.altura+H0.asentirY*head.nod,R(head.head,M(H0.escala,H0.escala,face(head,ctrl.ojos||e,n,0))));
}
const collar=rect(-78,-379,156,83,24,S1,13)+rect(-83,-347,166,40,21,C,11);
function media(art,width,w=1420,cy=-36){
 w*=rig.ancho/1420;cy+=rig.centroY+36;
 const content=T(ctrl.x,ctrl.y,R(ctrl.inclinacion,M(ctrl.escala,ctrl.escala,art)));
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="'+(-w/2)+' '+(cy-w*.625)+' '+w+' '+w*1.25+'" width="'+width+'" height="'+width*1.25+'" stroke-linecap="round" stroke-linejoin="round">'+content+'</svg>';
}
function legIK(p,m,x,y,angle=0){
 const side=m===1?'R':'L';
 const sol=D.solveLeg(p,side,{x:640+x,y:833+y,angle},data);
 Object.assign(p,sol.params);return leg(p,m);
}
function swivel(m,v,amount=1){
 let out={...v};for(const part of ['shoulder','wrist','elbow','lift']){
  let c=part==='shoulder'?-1:1;
  out[part+'_R']=c*v[part+'_L'];out[part+'_L']=c*v[part+'_R']
 }
 for(let key of ['gaze_x','head','turn','body','root_x','hip_R','hip_L'])out[key]*=-1;
 for(const key of ['hip','ankle','knee'])[out[key+'_R'],out[key+'_L']]=[out[key+'_L'],out[key+'_R']];
 return out
}
function reach(m,x,y,ang,hand,o={}){
 const sx=o.sx??-BRA.hombroX*m,sy=o.sy??BRA.hombroY;
 const xx=x-sx,yy=y-sy,dist=Math.hypot(xx,yy);
 const d=Math.min(BRA.brazo+BRA.antebrazo-1,Math.max(Math.abs(BRA.brazo-BRA.antebrazo)+4,dist));
 const k=m*(o.bend||-1)*Math.acos((d*d-BRA.brazo**2-BRA.antebrazo**2)/(2*BRA.brazo*BRA.antebrazo));
 const a=Math.atan2(-xx,yy)-Math.atan2(BRA.antebrazo*sin(k),BRA.brazo+BRA.antebrazo*cos(k));
 const ex=sx-BRA.brazo*sin(a),ey=sy+BRA.brazo*cos(a);
 const b=Math.atan2(ex-x,y-ey)/rad;
 const upperArm=T(sx,sy,R(a/rad,M(m,1,upper))+M(m,1,shoulder));
 const sleeve=T(ex,ey,R(b,M(m,Math.hypot(ex-x,ey-y)/BRA.antebrazo,fore))+joint(0,0,40));
 const fingers=T(x,y,R(ang,M(m,1,gloved(hand,m))));
 return [upperArm,sleeve,fingers];
}
function simple(p,u,num){
 let v=pulse(u,.08,.31,.7,.96),e='E01',s={hands:{R:'relaxed',L:'relaxed'}},n=1,cover='';
 const w=wave(u),q=wave(u*2);
 if(num===8){
  e=v>.45?'E12':'E08';p.nod=.73*v;p.head=-4*v+.9*w;p.lift_L=p.lift_R=-10*v;p.blink=Math.max(blink(u,.184),blink(u,.84));
  p.root_y+=13*v;p.shoulder_R-=4*v;p.shoulder_L+=4*v;
 }else if(num===9){
  e='E02';p.head=-10*v+2.3*q*v;p.body=-3.5*v;p.turn=-.55*v;p.gaze_x=-1.38*v;p.gaze_y=-.32*v;p.lift_R=9*v;p.nod=.22*v*q;
  p.elbow_R-=12*v;p.shoulder_R+=6*v;p.root_x=-17*v;p.blink=blink(u,.19)+blink(u,.78);
 }else if(num===11||num===18||num===28){
  const a=at(num===28?'D24':'D03',u);
  p=swivel(1,a.params);s.hands={R:num===28?'wrench':a.hands.L,L:a.hands.R};e=a.expression;n=3;s.presenta=num===28?'ninguna':'R';
  if(num===18){
    p.head-=7*v;p.nod-=.5*v;p.turn=.25*v;p.gaze_x=.56*v;p.lift_R+=10*v;p.lift_L+=20*v;p.elbow_R+=18*v;p.shoulder_L-=6*v;p.elbow_L-=8*v;
    e=v>.28?'E05':'E01';p.blink=blink(u,.15)+blink(u,.88);
  }
  if(num===28){p.wrist_R+=12;p.turn=-.64*v;p.head=5*v;p.nod=.2*q*v}
 }else if(num===26){
  // Vertical drop followed by a deep impact and a second, smaller recovery.
  const t=sat((u-.095)/.46),height=171*4*t*(1-t);
  const impact=pulse(u,.551,.632,.65,.809);
  p.root_y=8+28*pulse(u,0,.059,.06,.095)-height+57*impact+6*pulse(u,.809,.87,.88,.97);
  p.flight=height;p.head=-2*w;p.nod=impact-.4*height/171;
  p.lift_R=p.lift_L=13*impact;
  p.shoulder_R=26+24*height/171+13*impact;
  p.shoulder_L=-p.shoulder_R;p.elbow_L=p.elbow_R=-16+43*height/171-8*impact;
  e=impact>.45?'E06':'E02';p.blink=blink(u,.565,.031);s.hands={R:height>38?'fist':'relaxed',L:height>38?'fist':'relaxed'};
 }
 if(num===26)n=26;
 const ar=arm(s,p,1,n,u),al=arm(s,p,-1,n,u);
 let legs='';
 for(const m of [-1,1]){
  let height=p.flight||0;
  legs+=legIK(p,m,-m*(P.pieX+.25*height),P.pieY-height*1.24,-m*height*.05);
 }
 const upper=collar+body()+ar[0]+al[0]+ar[1]+al[1]+look(p,e)+ar[2]+al[2];
 return T(p.root_x,p.root_y,legs+pelvis+R(p.body,upper))
}
// Local +X is the direction of travel. Leg order never changes at crossings.
const shadowed=svg=>svg.replaceAll(C,'#C8D7E1').replaceAll(S1,'#8198B1').replaceAll(H,'#E7EFF3').replaceAll(V,'#20394D');
const strideThigh=cel('M-73 23Q-68 -42 -8 -47Q51 -52 68 8C77 50 72 90 58 128L43 171Q0 188 -42 169L-63 113Q-80 70 -73 23Z',
'M-73 23Q-68 -42 -8 -47Q-44 -15 -37 57Q-28 118 55 134L43 171Q0 188 -42 169L-63 113Q-80 70 -73 23Z')+
line('M-34 -12 Q-60 20 -37 96',7)+pin(-44,58,8)+line('M24 -13Q42 2 44 29',8,H);
const strideShin=cel('M-61 32Q0 8 55 29Q111 63 103 179L85 225Q-1 247 -85 226Q-112 171 -102 119Q-97 56 -61 32Z',
'M-61 32Q-109 58 -102 151Q-102 198 -85 226Q-1 247 85 225L102 181Q30 198 -19 172Q-78 143 -61 32Z')+
line('M-94 84Q-37 55 93 88',8)+pin(-57,105,8)+pin(61,111,8)+pin(-50,171,8)+pin(64,174,8)+line('M-29 90Q12 81 36 92',7,H);
const strideShoe=cel('M-93 107Q-96 16 -43 -11Q9 -38 86 -5Q181 25 192 111Q59 141 -93 107Z',
'M-48 -9Q-75 94 38 92L182 78Q192 93 192 111Q59 141 -93 107Q-98 15 -48 -9Z')+
line('M-5 95Q4 35 80 21Q147 18 180 76',8)+line('M44 56Q76 33 112 42',9,H)+pin(-52,67,9)+
cel('M-94 104Q43 114 189 99L196 138Q192 151 177 152H-79Q-96 151 -98 138Z','M-97 122Q-36 138 193 124L196 138Q192 151 177 152H-79Q-96 151 -98 138Z',V,N,14)+line('M-66 124H-24',6,S2);
const basin=cel('M-102 -17 Q-62 -31 95 -17Q140 -7 136 49Q134 106 62 132Q-19 151 -102 107Q-154 49 -102 -17Z',
'M-103 -11Q-155 54 -102 107Q-19 151 62 132Q105 118 124 89Q-24 136 -103 -11Z')+line('M-110 4Q17 36 120 9',10,N);
const hub=cel('M-96 -82Q-110 -46 -99 -7Q-97 14 5 15Q99 15 102 -3L101 -79Z','M-96 -82Q-110 -46 -99 -7Q-97 14 5 15Q99 15 102 -3L101 -37Q63 -14 -62 -29L-65 -82Z',V,N,13)+line('M-97 -36 Q0 -12 97 -34',8,K);
const strideChest=T(13,0,M(.88,1,body().replace(/^.*?(?=<path [^>]*M-180 -143)/,'')));
function interpolateTrack(points,t){
 let i=0;while(i<points.length-2&&points[i+1][0]<t)i++;
 const a=points[i],b=points[i+1],dt=b[0]-a[0],f=sat((t-a[0])/dt);
 return mix(a[1],b[1],ease(f))+dt*f*(1-f)*((1-f)*(a[2]||0)-f*(b[2]||0))
}
function contact(q,run,short){
 const c=run?.34:.556, h=run?207:short?168:223, rate=run?1500:short?651:843;
 const heel=run?-11:short?-11:-16,toe=run?30:short?14:18;
 function planted(t){
  const ramp=run?.148:.16;
  const a=heel*Math.pow(Math.max(0,1-t/(run?.076:.126)),2)+toe*Math.pow(Math.max(0,(t-c+ramp)/ramp),1.75),k=a*rad;
  const pivot=(a<0?-79:177)*G.anchoBota;
  return [h-rate*t+pivot*(1-cos(k))+152*sin(k),152*(1-cos(k))-pivot*sin(k),a]
 }
 if(q<c)return planted(q);
 const [bx,by]=planted(c),[ex,ey]=planted(0),s=(q-c)/(1-c);
 const vel=(t,i)=>(planted(t+.00001)[i]-planted(t-.00001)[i])*50000*(1-c);
 const spline=(i,vals)=>interpolateTrack([[0,planted(c)[i],vel(c,i)],...vals,[1,planted(0)[i],vel(0,i)]],s)
 const dx=spline(0,run?[[.19,-302],[.55,-79,1090],[.875,202]]:[[.078,bx-3],[.44,-58,short?532:758],[.90,ex+6]]);
 const dy=spline(1,run?[[.28,-214],[.64,-118,270]]:[[.32,short?-98:-108],[.68,short?-67:-78,171]]);
 const ang=spline(2,run?[[.24,64],[.82,-19]]:[[.26,short?29:38],[.84,heel-4]]);
 return [dx,dy,ang];
}
function walkingLeg(near,q,py,run,short){
 const [delta,rise,rot]=contact(q,run,short);
 const side=near?-1:1;
 const x=side*G.caderaX+10*cos(q*tau),y=py+G.caderaY-side*G.profundidad;
 const fx=side*G.pieX+delta,fy=G.pieY+rise-side*G.profundidad;
 const dx=fx-x,dy=fy-y,d=Math.hypot(dx,dy);
 const L=182*P.muslo[1]/180,B=233*P.tibia[1]/235;
 const a=Math.atan2(dx,dy)+Math.acos(Math.max(-1,Math.min(1,(L*L+d*d-B*B)/(2*L*d))));
 const kx=x+L*sin(a),ky=y+L*cos(a),b=Math.atan2(fx-kx,fy-ky);
 const outer=T(x,y,joint(0,-6,66)+R(-a/rad,M(1,L/182,strideThigh)))+T(kx,ky,R(-b/rad,M(1,B/233,strideShin)))+T(kx,ky,joint(0,0,47))+
  T(fx,fy,joint(0,0,47)+R(rot,M(G.anchoBota,1,strideShoe)));
 if(typeof process!=="undefined"&&process.env.GAIT_LOG)console.error(JSON.stringify({near,q,py,x,y,fx,fy,kx,ky,d,rot,b:b/rad}));
 return near?outer:shadowed(outer)
}
function walkingArm(near,q,run,short){
 const m=near?1:-1,t=cos((q-.032)*tau),amp=short?.74:1;
 const x=near?G.hombroR:G.hombroL,y=G.hombroY+7*t;
 const a=run?(near?39:-21)+45*t:(near?24:-12)+amp*27*t,b=run?(near?-58:-97)+(near?49:39)*cos((q-.059)*tau):(near?2:-43)+amp*(near?17:20)*cos((q-.059)*tau);
 const ex=x-162*BRA.brazo/167*sin(a*rad),ey=y+162*BRA.brazo/167*cos(a*rad),wx=ex-182*BRA.antebrazo/185*sin(b*rad),wy=ey+182*BRA.antebrazo/185*cos(b*rad);
 const limb=T(x,y,R(a,M(m,1,upper)))+T(ex,ey,R(b,M(m,1,fore))+joint(0,0,40))+
  T(wx,wy,R(run?180+b*.93:b*.71+5,M(m,1,gloved(run?articulada({fist:1}):R(180,articulada({relaxed:1})),m))))+T(x,y,R(a*.21,M(m*(near?1:.88),1,shoulder)));
 return near?limb:shadowed(limb);
}
function stride(num,u,p){
 const run=num===24,short=num===23,phase=2*u+(num===22?.5:short?.25:0);
 const q=phase%1,n=(q+.5)%1,phi=q*tau;
 const py=run?66+31*cos(2*phi-1.94):(short?35:49)+(short?9:11)*cos(2*phi-1.5);
 const pitch=run?12+1.7*sin(phi*2):3+1.1*sin(phi*2);
 const x=run?-71:-25;
 p.turn=1.17+.08*sin(phi);p.nod=.115*cos(2*phi-.5);p.gaze_x=1.2;p.head=(run?-5:-2)+1.6*sin(phi);p.blink=blink(u,.19)+blink(u,.805);
 const rotate=art=>T(0,py,R(pitch,art));
 return T(x,0,rotate(walkingArm(false,q,run,short))+walkingLeg(false,q,py,run,short)+
   T(0,py,basin+hub)+walkingLeg(true,n,py,run,short)+
   rotate(T(12,0,collar)+strideChest+walkingArm(true,n,run,short)+look(p,run?'E06':'E02')));
}
const housing=(x,y,w,h,r=22)=>rect(x,y,w,h,r,metalColor,12);
const metalColor='#92AEC5';
function seatedLeg(m){
 const a=36-m*98,k=107-m*87;
 return T(a,37,R(-53,M(m,.76,thigh)))+T(k,129,M(m,.91,shin)+joint(0,0,45))+T(k-13*m,341,M(m*.92,1,boot))
}
function shop(num,u,p){
 const v=pulse(u,.06,.3,.7,.96),sw=wave(u),q=wave(u*2),tap=sin(6*PI*u);
 let x=0,y=10+4*sw,bgArt='',behind='',front='',prop='',over='',legs='',under='',art='',e='E06',a,b;
 let r=arm({hands:{R:'relaxed',L:'relaxed'}},p,1,1,u),l=arm({hands:{R:'relaxed',L:'relaxed'}},p,-1,1,u);
 p.head=1.1*q;p.body=0;p.blink=blink(u,.142)+blink(u,.751);
 if(num===32){
  const tx=97+13*sw,ty=-124+14*q,rot=10-3*q;
  x=-26;p.turn=.46+.16*q;p.nod=.5+.37*v;p.head=4+3*sw;p.gaze_y=.53;p.gaze_x=1.15*q;
  const bodyTablet=rect(-133,-167,266,336,28,N,13)+rect(-139,-173,261,324,26,metalColor,12)+
   patch('M-128 24L93 -166L112 -157L112 -125L-128 62Z','#B9D1E2')+
   rect(-114,-151,73,38,17,N,7)+ell(-94,-132,10,10,S1,4)+ell(-65,-132,8,8,S2,4)+
   line('M-42 128H30',7,N)+ell(-9,-8,25,25,S1,0);
  const touchV=pulse(u,.16,.23,.27,.36)+pulse(u,.46,.5,.53,.58)+pulse(u,.6,.64,.66,.74);
  // La pantalla mira a Fixie. La punta pasa detrás del borde visible.
  const wx=tx-325+62*touchV,wy=ty+37+20*sw;
  r=reach(1,wx,wy,83+5*sw, M(.85,.9,articulada({point:.83,up:.17})),{bend:-1});
  behind=r[2];r[2]='';
  l=reach(-1,tx+210,ty+58, -83+rot,grasp());
  prop=T(tx,ty,R(rot,bodyTablet));
  e=u>.62&&u<.78?'E03':'E06';
  p.blink=Math.max(p.blink,blink(u,.62),blink(u,.78));
 }else if(num===33){
  y=117+84*v+11*q;x=-44+24*sw;p.body=8+6*v;p.turn=.38+.44*v;
  p.nod=.68+.3*v;p.head=6+4*sw;p.gaze_y=.76;p.gaze_x=1.45*q;
  r=reach(1,-147+43*sw,108+19*q,151+13*sw,M(.96,.94,articulada({down:.8,fist:.2})));
  l=reach(-1,232,4+12*q,-135,grasp());
 }else if(num===34||num===35){
  const tired=num===34,m=tired?-1:1;
  y=12+12*v+4*q;
  const h=pulse(u,.04,.37,.625,.975),rub=sin(12*PI*u)*h;
  p.body=m*(-2.4*v);p.nod=(tired?.74:.19)*v;p.turn=m*.18*v;
  p.head=(tired?8:-8)*v+1.2*q;
  e=v>.5?(tired?'E10':'E05'):'E01';
  p.blink=blink(u,.18)+blink(u,.83);
  const ang=mix(11,180+(tired?47:24)+rub*6,h);
  const ax=-(323+136*sin(h*PI)-h*(tired?175:117)+rub*18)*m;
  const ay=110-(tired?643:601)*h+rub*11;
  const hand=articulada({relaxed:1-h,touch:h});
  const lifted=reach(m,ax,ay,m*(ang-180),hand,{bend:1,sy:BRA.hombroY-22*h});
  if(tired)l=lifted;else r=lifted;
  if(!tired){behind=r[2];r[2]=''}
 }else if(num===37){
  x=-125;y=151; p.turn=.81+.29*sw;p.nod=.35+.53*(1-q);p.head=5+4.4*q;p.gaze_y=.24+.79*sw;
  bgArt=T(-153,-100,rect(-175,-164,250,323,62,N,14)+rect(-146,-165,220,306,53,V,14)+line('M-105 -129Q-128 -114 -124 -63',10,S2))+
  rect(-79,196,42,209,10,S2,12)+rect(-93,272,71,119,12,V,12)+
  path('M-57 375 L-269 417L-263 440L-55 412L155 440L160 410Z',V,12)+[-248,-58,142].map(cx=>ell(cx,448,28,27,N,11)).join('')+
  rect(-278,112,448,94,36,N,13)+rect(-257,110,416,59,27,V,11);
  legs=seatedLeg(-1)+seatedLeg(1);
  const press=.5+.5*sin(16*PI*u);
  r=reach(1,-92+10*sw,-20+17*press,1,typing(press));
  l=reach(-1,205+9*q,-3-17*press,-1,typing(1-press));
  under=rect(-270,116,43,383,7,metalColor,11)+rect(510,116,43,383,7,metalColor,11);
  prop=path('M-281 81H569L512 0H-222Z',S1,12)+rect(-283,72,855,43,9,metalColor,13)+
   path('M-54 48H446V77H-45Z',S2,10)+path('M-39 49L13 21H414L443 49Z',V,9)+line('M-10 36H293',5,S1);
  over=cel('M158 61L236 -187Q239 -203 257 -203H536Q555 -203 548 -184L473 61Z',
   'M528 -198Q553 -208 547 -183L472 61H156L163 40H449Z',metalColor,S2,12)+
   path('M275 -188L211 23L319 -79L350 -188Z','#B5CDDE',0)+ell(354,-69,22,26,C,0)+
   rect(146,53,335,20,8,V,9);
 }else if(num===38){
  p.turn=.55+.18*sw;p.nod=.22-.16*q;p.head=-2+q*2;p.gaze_x=sw;
  x=-24+29*sw;y=20+11*q;
  const cx=59+7*sw,cy=-72+9*q;
  prop=T(cx,cy,path('M-194 -189L60 -168L183 -212L-76 -228Z',S1,12)+
    path('M60 -168L183 -212V154L60 202Z',S2,13)+
    path('M-194 -189L60 -168V202L-194 183Z',metalColor,14)+
    rect(-161,-143,175,97,12,V,10)+line('M-139 -112H-12M-139 -80H-12',9,K)+
    ell(-82,10,23,23,N,8)+ell(-82,10,10,10,A,0)+
    [0,1,2,3,4,5].map(i=>line('M-146 '+(69+i*13)+' h126',6)+line('M93 '+(i*17-103)+' l58 -21',8,N)).join('')+pin(124,136,8));
  r=reach(1,cx-232,cy+117,66,grasp());
  l=reach(-1,cx+239,cy+89,-72,grasp());
  p.root_x=x;p.root_y=y;legs=legIK(p,1,-151,P.pieY-22*Math.max(0,-sw)**2,0)+legIK(p,-1,151,P.pieY-22*Math.max(0,sw)**2,0);
 }else if(num===39){
  x=-8;y=215;p.turn=.71+.22*sw;p.nod=.55+.31*q;p.head=7+3*q;p.gaze_y=.47;
  const push=pulse(u,.21,.45,.58,.81);
  const cx=290+104*push,cy=-72+11*q;
  legs=T(-88,65,R(14,M(1,1.36,thigh)))+T(-173,303,R(85,M(1,.84,shin))+joint(0,0,47))+T(-366,279,R(74,boot))+
   T(93,63,R(-94,thigh))+T(258,44,M(-1,.96,shin)+joint(0,0,48))+T(270,271,M(-1,1,boot));
  const cord='M-606 481C-381 436 -186 539 -79 217Q-39 93 43 64C161 17 '+(cx-120)+' '+cy+' '+cx+' '+cy;
  prop=line(cord,42,K)+line(cord,22,V)+T(cx,cy,rect(-92,-33,121,66,9,N,10)+rect(7,-51,90,102,12,metalColor,12)+rect(97,-31,60,62,6,S1,10)+
  line('M21 -54L51 -70H93',9,N)+line('M119 -17V12',7,S2)+line('M-74 -26V22 M-54 -26V22',8,S2));
  r=reach(1,-36,61,85,grasp());
  l=reach(-1,cx+13,cy+76,-7,grasp());
 }
 p.root_x=x;p.root_y=y;
 if(!legs)legs=legIK(p,1,num===33?-212:-P.pieX,P.pieY,0)+legIK(p,-1,num===33?225:P.pieX,P.pieY,0);
 const back=collar+body()+r[0]+l[0]+r[1]+l[1]+behind+look(p,e);
 const top=back+prop+r[2]+l[2]+over;
 return T(x,y,bgArt+legs+pelvis+under+R(p.body,top))
}
function extra(num,u,width){
 let p={...at('D01',u).params};
 const art=num>=21&&num<=24?stride(num,u,p):num>=32?shop(num,u,p):simple(p,u,num);
 return media(art,width,num===26?1490:1420,num===26?-96:-36);
}

// Pose frontal editable. Los pies se fijan en coordenadas de la escena.
function libre(){
 const p={...data.default,root_x:ctrl.peso,root_y:ctrl.flexion,body:ctrl.torso,
   turn:0,head:0,nod:0,blink:0,gaze_x:0,gaze_y:0};
 for(const side of ['R','L']){
  const m=side==='R'?1:-1;
  p['lift_'+side]=ctrl['elevar'+side];
  p['shoulder_'+side]=m*ctrl['hombro'+side];
  p['elbow_'+side]=ctrl['codo'+side];
  p['wrist_'+side]=ctrl['muneca'+side];
  const goal={x:640-m*P.pieX+ctrl['pieX'+side],y:833+P.pieY-ctrl['subirPie'+side],angle:ctrl['punta'+side]};
  const sol=D.solveLeg(p,side,goal,data);
  if(sol.error>0.01)throw Error('Pie '+side+' fuera de alcance por '+sol.error.toFixed(1)+' unidades. Aumentá flexion o acercá el pie.');
  Object.assign(p,sol.params);
 }
 return frontal(p,{expression:'E01',hands:{R:ctrl.manoR,L:ctrl.manoL}},0,u,width,1420);
}
return job?render(job.accion,u,width,job.num):libre();
};
