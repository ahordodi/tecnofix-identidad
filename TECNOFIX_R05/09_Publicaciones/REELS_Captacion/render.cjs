'use strict';
const {createCanvas,loadImage,GlobalFonts}=require('@napi-rs/canvas');
const fs=require('node:fs'), path=require('node:path'), {once}=require('node:events'), {execFileSync,spawn}=require('node:child_process');
const planes=require('./plan.json'), {tinta:N,naranja:O,marfil:I,usuario,localidad}=planes.marca;
const W=1080,H=1920,FPS=30, TAU=2*Math.PI, PI=Math.PI;
const local=(...v)=>path.join(__dirname,...v),mat=local('materiales'),pack=fs.existsSync(mat);
const src=pack?mat:local('..'), brand=pack?mat:local('../..'), fonts=pack?mat:local('../../../.claude/skills/becario-reels/assets/plantilla/public/fuentes');
const F=require(path.join(process.env.FIXIE_MAESTRO||path.join(mat,'maestro'),'maestro.cjs'));
const out=process.env.SALIDA||local('salida'), args=process.argv.slice(2), muestra=args.includes('--muestra');
fs.mkdirSync(out,{recursive:true});
for(let [file,family] of [['anton-latin-400-normal.woff2','Display'],['space-grotesk-latin-700-normal.woff2','Space']])
 if(!GlobalFonts.registerFromPath(path.join(fonts,file),family))throw Error(file);
const screen=createCanvas(W,H), c=screen.getContext('2d'), imgs={},rigs={},poses={};
let cover=false,plan,fg,bg,bright,t,dt,len,progress,txt,ts;
const sat=t=>Math.max(0,Math.min(1,t)), ease=t=>1-(1-sat(t))**3, smooth=t=>sat(t)**2*(3-2*sat(t));
function scope(x,y,r,draw){c.save();c.translate(x,y);c.rotate(r);draw();c.restore()}
function rect(x,y,w,h,col,r=0){c.fillStyle=col;if(!r)c.fillRect(x,y,w,h);else{c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}}
function line(x,y,X,Y,col,w){c.beginPath();c.moveTo(x,y);c.lineTo(X,Y);c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.stroke()}
function arc(x,y,r,col,w,a=0,b=TAU){c.beginPath();c.arc(x,y,r,a,b);if(w){c.strokeStyle=col;c.lineWidth=w;c.lineCap='round';c.stroke()}else{c.fillStyle=col;c.fill()}}
function font(size,face='Space'){c.font=size+'px '+face}
function tw(str){return c.measureText(str).width}
function label(str,x,y,size,col,face='Space',align='left',max=930){
 font(size,face);c.fillStyle=col;c.textAlign=align;c.fillText(str,x,y,max)
}
function display(str,x,y,size,col,max=855){
 font(size,'Display');const s=Math.min(size,size*max/tw(str));label(str,x,y,s,col,'Display','left',max);return s
}
function drop(x,y,r,col){
 c.beginPath();c.moveTo(x,y-1.6*r);c.bezierCurveTo(x+.52*r,y-.87*r,x+r,y-.35*r,x+r,y+.12*r);c.arc(x,y+.12*r,r,0,PI);c.bezierCurveTo(x-r,y-.35*r,x-.52*r,y-.87*r,x,y-1.6*r);c.fillStyle=col;c.fill()
}
function symbol(x,y,r,time){
 if(bright){drop(x,y+5,r*.8,N);arc(x,y+9,r*.5,I,7,.6,1.4)}
 else{arc(x,y,r*.82,O,13,-1.04,4.18);line(x,y-r,x,y-4,O,13)}
 const a=time*1.8;arc(x,y,r*1.22,bright?O:I,5,a,a+1+ease(time/2)*2.5)
}
function header(){
 c.save();if(cover)c.translate(0,112);const im=imgs[bright?'color':'oscuro'];c.drawImage(im,70,148,288,81);
 label(plan.tema,926,205,39,fg,'Space','right',525);
 rect(72,258,854,3,fg+'40');rect(72,256,854*t/plan.segundos,7,O);c.restore()
}
function ticks(x,y,h,dark=false){
 for(let i=0;i<=32;i++){
  const w=i%4===0?43:18;
  rect(x,y+i*h/32,w,4,i/32<progress?O:(dark?I:fg)+'66')
 }
}
function photo(id,x,y,w,h,motion=0){
 const img=imgs[id], scale=Math.min(w/img.width,h/img.height)*(1+motion);
 const a=img.width*scale,b=img.height*scale,l=x+(w-a)*.5,top=y+(h-b)*.5;
 c.drawImage(img,l,top,a,b);return [l,top,a,b]
}
function tab(str,x,y,invert=false,size=42){
 font(size);const w=tw(str)+56;
 rect(x,y,w,size+36,invert?O:N);label(str,x+28,y+size+4,size,invert?N:I);return w
}
function caption(words,elapsed,y=1440){
 let ls=words.split('|'),s=59;
 for(const row of ls){font(s);s=Math.min(s,s*854/tw(row.replaceAll('*','')))}
 const dy=(1-ease(elapsed/.18))*12;
 ls.forEach((row,i)=>{
  font(s);const h=s+18,base=y+(i-ls.length+1)*h+dy;
  let x=70;
  for(let [j,v] of row.split('*').entries()){
   label(v,x,base,s,j%2?O:I);x+=tw(v)
  }
 })
}
async function fix(id,x,y,w,phase=progress){
 const frame=Math.round(phase*50), key=id+'-'+frame;
 if(!poses[key]){
  const anim=rigs[id]??=F.preparar(F.preset(id));
  poses[key]=await loadImage(Buffer.from(anim.svg(frame/50,432)))
 }
 c.drawImage(poses[key],x,y+40*(1-ease(dt/.25)),w,w*1.25)
}
function headline(a,b,top=451){
 // La frase está completa incluso en el fotograma cero.
 const k=ease(dt/.32);if(a.includes("Ó"))top+=29;
 display(a,68,top,178,fg);
 const s=display(b,68+30*(1-k),top+168,178,bright?N:O,850);
 if(bright)rect(72,top+186,Math.min(tw(b),855)*(.35+.65*k),12,O)
}
function intro(scene,b){
 const [,kind,id,a,b1,alt,alt2]=scene;
 const x=72,y=cover?764:689;
 const [l,top,w,h]=photo(id,x,y,750,1000,cover?0:.108*(smooth(progress)-.5));
 ticks(864,915,710);symbol(885,cover?855:776,54,dt);
 headline(b?alt:a,b?alt2:b1,cover?530:451);
 rect(l-1,top-1,120+250*ease(dt/.65),13,O);
 if(kind==='titular'){
   pin(l+.43*w,top+.41*h,98,dt);
   const u=smooth((dt-.35)/.62);
   line(l+.5*w,top+.35*h,l+.5*w+183*u,top+.35*h-140*u,O,12);
   if(dt>.97)tab('TINTA VIEJA',l+.55*w,top+.13*h,true,42)
 }
 if(bright&&kind==='inicio'&&!cover){
   const r=100*ease(dt/.3),v=sat((dt-.1)/1.52);
   arc(730,849,r+9,N);arc(730,849,r,O);
   if(dt>.12){
    arc(730,849,r*.74,N,10,-PI/2,TAU*(1-v)-PI/2);
    label(String(Math.round(99*(1-v))).padStart(2,'0'),730,880,80,N,'Display','center');
   }
 }
 if(!bright&&!cover){
  const k=smooth((dt-.3)/2.35);
  const seconds=Math.floor(k*1200);
   const clock=[Math.floor(seconds/60),seconds%60].map(n=>String(n).padStart(2,'0')).join(':');
   rect(72,690,298,129,dt<2.57?N:O);
   label(clock,220,792,98,dt<2.57?I:N,'Display','center');
   rect(72,819,298*(1-k),11,O);
  scope(965,1630,-PI/2,()=>{rect(0,0,715,8,fg+'30');rect(0,0,715*k,8,O)})
 }
}
function pin(x,y,r,time){
 const a=ease(time/.42);
 for(const [w,col] of [[15,N],[8,O]])arc(x,y,r+5*Math.sin(time*5),col,w,-1.5,-1.5+a*TAU*.97)
}
function title(str){rect(72,321,14,88,O);display(str,112,407,105,fg,802)}
async function evidence([,kind,id,head,mark,pose]){
 title(head);
 const isVideo=kind==='video', wide=imgs[id].width>imgs[id].height;
 const y=462;
 const [l,top,w,h]=photo(id,72,y,wide?850:(isVideo?450:600),wide?660:800,.045*(progress-.5));
 if(!wide)ticks(878,473,756);
 if(mark&&!isVideo)tab(mark,l+1,top+1,mark==='DESPUÉS');
 const detail={antes15:[.77,.58],antes14:[.71,.32],antes25:[.33,.64],antes26:[.51,.56],despues04:[.69,.565],bandeja:[.58,.63],nuevas:[.5,.43],viejas:[.48,.41],raspado:[.44,.46]};
 if(id==='bandeja'){pin(l+.58*w,top+.61*h,119,dt);scope(793,843,0,()=>drop(0,-118+95*(dt%1)**2,46,N))}else if(detail[id]){
  const [fx,fy]=detail[id],cx=l+w*fx,cy=top+h*fy,r=(isVideo?185:145)*(.48+.52*ease(dt/.65)),X=isVideo?734:781,Y=pose?677:821;
  const q=(1.62+.84*smooth(progress))*(isVideo?1.1:1);
  pin(cx,cy,55,dt);
  line(cx+53,cy,X,Y,N,11);line(cx+53,cy,X,Y,O,5);
  arc(X,Y,r+10,N);arc(X,Y,r+4,O);c.save();c.beginPath();c.arc(X,Y,r,0,TAU);c.clip();
  c.drawImage(imgs[id],X-w*fx*q,Y-h*fy*q,w*q,h*q);c.restore()
 }
 if (id==='antes25' && dt>.65) {
  // Mostrar que el segundo chip también tenía restos de pasta.
  pin(l+.63*w,top+.44*h,92,dt-.65)
 }
 if (id==='nuevas' && dt>.73) {
  const k=ease((dt-.73)/.42),u=smooth((dt-1.02)/.54);
  if(dt>1.28){const z=smooth((dt-1.28)/.38);rect(761-282*z,990,282*z,124,N);if(z>.78)label('LISTA',526,1077,66,I,'Display')}
  arc(761,1052,82*k,N);
  if (u>0) {
   line(722,1049,722+29*sat(2*u),1049+32*sat(2*u),O,16);
   if(u>.5)line(751,1081,751+52*(2*u-1),1081-65*(2*u-1),O,16)
  }
 }
 if(isVideo){tab('EN EL TALLER',561,1105,true,34)}
 if(pose)await fix(pose,wide?663:634,wide?955:875,wide?246:300);
 footer()
}
function footer(){
 rect(0,1284,1080,640,N);rect(70,1284,108+150*ease(dt/.55),10,O);
 caption(txt,t-ts);label(localidad,70,1560,35,I+'AA')
}
function compare([,,a,b,head,start]){
 title(head);
 const k=smooth((dt-start+.24)/.48);
 const [x,y,w,h]=bright?[72,460,600,800]:[68,470,780,1040];
 photo(a,x,y,w,h,-.07*(1-smooth(dt/start)));
 c.save();c.beginPath();c.rect(x,y,w*k,h);c.clip();photo(b,x,y,w,h,-.068*smooth((dt-start)/(len-start)));c.restore();
 if(k>0&&k<1)rect(x+w*k-6,y,12,h,O);
 ticks(878,490,720);
 tab(k<.5?'ANTES':'DESPUÉS',x,y,k>=.5,49);
 if(bright){const dropY=752+196*progress**2;drop(791,dropY,80,N);arc(791,dropY+5,46,I,10,.5,1.4);footer()}
}
function airflow(time){
 // Esquema del flujo. Al obstruirse la salida, las trazas vuelven al interior.
 const jam=smooth((time-.55)/1.15);
 scope(257,893,time*5,()=>{
  arc(0,0,168,I,10);
  for(let i=0;i<7;i++)scope(0,0,i*TAU/7,()=>{
   c.beginPath();c.moveTo(30,-16);c.bezierCurveTo(85,-40,110,-68,145,-5);c.bezierCurveTo(172,58,100,8,35,26);c.closePath();c.fillStyle=I;c.fill()
  });
  arc(0,0,50,O);arc(0,0,22,N)
 });
 for(let i=0;i<7;i++)rect(736,681+i*68,46,43,I,7);
 for(let j=0;j<5;j++){
  c.beginPath();
  for(let i=0;i<=80;i++){
   const q=i/80,x=460+q*(467-253*jam)-jam*200*smooth((q-.6)*2.5), y=748+j*68+12*Math.sin(q*8-time*4)-jam*170*q**3;
   if(i)c.lineTo(x,y);else c.moveTo(x,y)
  }
  c.setLineDash([34,25]);c.lineDashOffset=-time*150;c.strokeStyle=time<2?I:O;c.lineWidth=11;c.stroke();c.setLineDash([])
 }
 for(let i=0;i<32;i++)arc(691+Math.cos(i*37)*21,696+i*13,1+jam*(10+i%7),O)
}
function ink(time){
 const k=smooth((time-.9)/2.55);
 rect(170,996,682,185,N,28);rect(190,1016,642,143,I,16);
 c.save();c.beginPath();c.rect(189,1160-145*k,644,145*k);c.clip();rect(190,1016,642,143,N,16);c.restore();
 for(let i=0;i<18;i++)for(let j=0;j<4;j++)arc(215+34.8*i,1038+j*32,6,j+4*k>=3.5?I:N);
 const x=502+Math.sin(time*3.8)*144;
 rect(93,744,810,16,N);rect(x-119,662,238,140,N,22);rect(x-72,790,144,39,O,7);
 for(let j=0;j<2;j++){
  const p=(time*1.7+.5*j)%1;
  drop(502+Math.sin((time-p/1.7)*3.8)*144,843+161*p*p,19,N)
 }
}
function diagram(air){
 const phase=dt>(air?2.1:1.8);
 headline(...(air?(phase?['EL CALOR','QUEDA ADENTRO']:['EL POLVO','TAPA LA SALIDA']):(phase?['¿ADÓNDE VA','ESA TINTA?']:['LIMPIEZA','DEL CABEZAL'])),433);
 if(air)airflow(dt);else ink(dt);
 footer()
}
function reset(){
 title('CONTADOR');
 photo('nuevas',72,475,580,774,.032*(progress-.5));
 rect(72,475,757,187,N);
 for(let i=0;i<4;i++){
  let k=dt*.91-i*.18;let u=sat(k),d=Math.floor((1-ease(u))*9);
  label(String(d),122+128*i,623,139,I,'Display')
 }
 arc(721,566,54,O,11,-PI/2,TAU*sat(dt/1.69)-PI/2);if(dt>1.61){line(698,569,715,585,O,9);line(715,585,744,545,O,9)}
 footer()
}
async function end([,kind,id,a,b,cta]){
 headline(a,b);
 const contact=kind==='contacto';
 const y=716;
 photo(id,70,y,785,510,.11*(smooth(progress)-.5));
 if(contact){
  rect(0,1225,W,695,N);rect(72,1225,180,11,O);
  // Una sola acción e identidad persistente al final.
  label(cta,70,1340,58,I,'Space','left',861);
  label(usuario,70,1455,90,O,'Space','left',793);
  label(localidad,72,1540,39,I);
  const kArrow=smooth((t-plan.texto.at(-1)[0]-.32)/.84);
  if(kArrow>0){const a=867-116*kArrow;line(912,1426,a,1426,O,12);line(a,1426,a+34,1392,O,12);line(a,1426,a+34,1460,O,12)}
  if(t>=plan.texto.at(-1)[0]){
   const k=smooth((t-plan.texto.at(-1)[0])/.52);
   if(bright){const u=ease((t-plan.texto.at(-1)[0]-.19)/.30);if(u>0)scope(127*(u-1),0,0,()=>tab('ESCRIBINOS',72,1100,true,48))}else
   scope(0,0,0,()=>{c.beginPath();c.rect(72,1095,426*k,96);c.clip();tab('ESCRIBINOS',72,1100,true,48)})
  }
  await fix('P03',611,825,337)
 }else{
  tab('TECNOFIX',70,1265,true,40);label(localidad,70,1448,48,I);await fix('P27',590,952,353)
 }
}
async function draw(time,b=false){
 t=time;
 let scene=plan.escenas.findLast(e=>e[0]<=t);dt=t-scene[0];len=(plan.escenas[plan.escenas.indexOf(scene)+1]?.[0]??plan.segundos)-scene[0];
 progress=sat(dt/len);[ts,txt]=plan.texto.findLast(e=>e[0]<=t);const kind=scene[1];
 rect(0,0,W,H,bg);header();
 c.save(); if(['foto','video','par'].includes(kind))c.translate(0,24*(1-ease(dt/.22)));
 if(kind==='inicio'||kind==='titular')intro(scene,b&&kind==='inicio');
 if(kind==='foto'||kind==='video'){
   if(kind==='video')imgs[scene[2]]=await loadImage(path.join(out,'video',String(Math.round(dt*FPS)+1)+'.jpg'));
   await evidence(scene)
 }
 if(kind==='par')compare(scene);
 if(kind==='aire'||kind==='tinta')diagram(kind==='aire');
 if(kind==='contador')reset();
 if(kind==='contacto'||kind==='fin')await end(scene);
 c.restore();
}
function prepareVideo(folder,sc){
 const vd=path.join(out,'video');fs.mkdirSync(vd,{recursive:true});
 const duration=plan.escenas[plan.escenas.indexOf(sc)+1][0]-sc[0];
 execFileSync('ffmpeg',['-loglevel','error','-y','-ss',String(sc[4]),'-i',path.join(folder,'fotos',sc[2]+'.mp4'),'-t',String(duration+.1),'-vf','fps=30,scale=720:1280','-q:v','2',path.join(vd,'%d.jpg')],{stdio:'inherit'})
}
async function movie(name,sec,drawFrame,sound){
 const alpha=!sound, file=path.join(out,name+(alpha?'.mov':'.mp4'));
 const codec=alpha?['-c:v','png','-threads','2','-pix_fmt','rgba']:['-i',sound,'-c:v','libx264','-preset','veryfast','-threads','2','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart'];
 const enc=spawn('ffmpeg',['-loglevel','error','-y','-f','rawvideo','-pixel_format','rgba','-video_size','1080x1920','-r','30','-i','-',...codec,'-map_metadata','-1',file],{stdio:['pipe','ignore','inherit']});
 const done=once(enc,'close');
 for(let i=0;i<Math.round(sec*FPS);i++){
  await drawFrame(i/FPS);
  if(!enc.stdin.write(alpha?Buffer.from(c.getImageData(0,0,W,H).data.buffer):screen.data()))await once(enc.stdin,'drain')
 }
 enc.stdin.end();if((await done)[0]!==0)throw Error(file);console.log('OK',file)
}
async function main(){
 for(let variant of ['color','oscuro'])imgs[variant]=await loadImage(path.join(brand,pack?'':'01_Logos','TECNOFIX_R05_horizontal_'+variant+'.svg'));
 if(args.includes('--capas'))return capas();
 for(let key of ['ps3','impresora']){
  if(args.some(a=>!a.startsWith('--'))&&!args.includes(key))continue;
  plan=planes[key];bright=plan.claro;[fg,bg]=bright?[N,I]:[I,N];const folder=path.join(src,plan.origen);
  for(let sc of plan.escenas){
   if(sc[1]==='video'){prepareVideo(folder,sc);continue}
   for(let id of sc.slice(2,sc[1]==='par'?4:3))imgs[id]=await loadImage(path.join(folder,'fotos',id+'.jpg'))
  }
  const sound=muestra?null:await require('./audio.cjs')(plan,folder,out,key);
  for(let v of key==='ps3'?['A','B']:['']){
   const name=key+v;
   cover=true;await draw(1.4,v==='B');await fix('P04',646,1226,338,.43);cover=false;fs.writeFileSync(path.join(out,name+'.png'),screen.toBuffer('image/png'));
   if(muestra){
    const sheet=createCanvas(960,Math.ceil(plan.escenas.length/4)*426), g=sheet.getContext('2d');
    for(const [i,sc] of plan.escenas.entries()){
     await draw(sc[0]+.69,v==='B');g.drawImage(screen,240*(i%4),426*Math.floor(i/4),240,426)
    }
    fs.writeFileSync(path.join(out,name+'-check.jpg'),sheet.toBuffer('image/jpeg',93))
   }else await movie(name,plan.segundos,tt=>draw(tt,v==='B'),sound)
  }
 }
}
main().catch(err=>{console.error(err);process.exit(1)})

// Pistas con canal alfa. Una por archivo, sin música ni fondo de muestra.
async function capas(){
 const capas=[
  ['01_Detalle',2.3,()=>{
   pin(520,854,194,dt);const k=ease((dt-.24)/.46);
   if(k>0){
    const x=650+146*k,y=713-162*k;
    line(650,713,x,y,N,20);line(650,713,x,y,O,10);
    if(dt>.58)tab('MIRÁ ACÁ',545,487,true,52)
   }
  }],
  ['02_Comparacion',3.2,()=>{
   const k=smooth((dt-1.3)/.6);tab(k<.5?'ANTES':'DESPUÉS',76,340,k>=.5,61);
   if(k>0&&k<1){rect(W*k-12,0,24,H,N);rect(W*k-6,0,12,H,O)}
  }],
  ['03_Contacto',4,async()=>{
   const q=ease(dt/.42);scope(-W*(1-q),0,0,()=>{
    rect(0,1232,941,313,N);rect(0,1232,18,313,O);
    label('Mandanos tu consulta',67,1323,57,I);
    label(usuario,65,1431,88,O);label(localidad,67,1505,40,I)
   });
   await fix('P02',608,905,315)
  }],
  ['04_Aire',4.1,()=>{
   rect(34,514,959,733,N,37);tab(dt<2.1?'SALIDA DE AIRE':'CALOR ATRAPADO',78,546,true,44);
   airflow(dt)
  }],
  ['05_Tinta',3.45,()=>{
   rect(36,489,949,764,I,37);tab('TINTA RESIDUAL',76,524,false,44);
   ink(dt)
  }],
  ['06_Firma',4,()=>{
   const k=ease(dt/.36);
   scope(68,278,0,()=>{
    rect(0,0,400*k,130,N);rect(0,0,11,130,O);
    c.beginPath();c.rect(0,0,400*k,130);c.clip();c.drawImage(imgs.oscuro,29,14,346,98)
   })
  }]
 ];
 for(const [name,sec,layer] of capas){
  await movie(name,sec,async time=>{
   dt=t=time;len=sec;progress=t/sec;c.clearRect(0,0,W,H);c.save();
   c.globalAlpha=Math.min(1,t/.1,(sec-t)/.18);
   await layer();c.restore()
  })
 }
}
