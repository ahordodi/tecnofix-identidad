#!/usr/bin/env node
'use strict';
const fs=require('node:fs'),path=require('node:path');
const {spawn,spawnSync}=require('node:child_process');
const {once}=require('node:events');
const F=require('./maestro.cjs');
const [modo,entrada,destino,indice]=process.argv.slice(2);
const out=destino||'salidas';
const read=f=>Object.hasOwn(F.catalogo,f)?F.preset(f):JSON.parse(fs.readFileSync(f,'utf8').replace(/^\uFEFF/,''));
function check(a){
 for(let i=0;i<a.cuadros;i++){
  const svg=a.cuadro(i);
  if(/NaN|Infinity|undefined/.test(svg))throw Error('Geometría inválida en cuadro '+i);
 }
}
function borde(p,w,h){
 const alpha=i=>p[i*4+3]>0;
 for(let x=0;x<w;x++)if(alpha(x)||alpha(w*(h-1)+x))return true;
 for(let y=0;y<h;y++)if(alpha(w*y)||alpha((y+1)*w-1))return true;
 return false;
}
async function video(a,sharp,base){
 const w=1080,h=1350;
 const ff=process.env.FFMPEG||'ffmpeg';
 if(spawnSync(ff,['-version'],{stdio:'ignore'}).status!==0)throw Error('Instalá FFmpeg y agregalo al PATH o indicá la ruta en FFMPEG');
 const tmp=['mov','webm'].map(ext=>base+'.'+process.pid+'.tmp.'+ext);
 const args=['-y','-loglevel','error','-f','rawvideo','-pixel_format','rgba','-video_size','1080x1350','-framerate','30','-i','pipe:0',
  '-filter_complex','[0:v]split=2[a][b];[a]format=argb[m];[b]scale=out_color_matrix=bt709,format=yuva420p[w]',
  '-map','[m]','-c:v','qtrle',tmp[0],'-map','[w]','-c:v','libvpx-vp9','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
  '-b:v','0','-crf','13','-auto-alt-ref','0','-deadline','realtime','-cpu-used','6','-threads','2','-metadata:s:v:0','alpha_mode=1',tmp[1]];
 const child=spawn(ff,args,{stdio:['pipe','inherit','inherit']});
 const done=once(child,'close');let fallo;
 child.stdin.on('error',e=>{fallo=e});
 try{
  for(let i=0;i<a.cuadros;i++){
   const p=await sharp(Buffer.from(a.cuadro(i))).ensureAlpha().raw().toBuffer();
   if(p.length!==w*h*4||borde(p,w,h))throw Error('Revisá el encuadre en el cuadro '+i+' y reducí escala.');
   // Color de línea debajo del alfa cero para evitar bordes de color en VP9.
   for(let j=3;j<p.length;j+=4)if(!p[j]){p[j-3]=8;p[j-2]=10;p[j-1]=16}
   if(fallo||child.stdin.destroyed)throw Error('FFmpeg se detuvo. Comprobá los códecs.');
   if(!child.stdin.write(p))await new Promise((ok,bad)=>{const clear=()=>{child.stdin.off('drain',ready);child.stdin.off('close',stop)};const ready=()=>{clear();ok()};const stop=()=>{clear();bad(Error('FFmpeg interrumpido'))};child.stdin.once('drain',ready);child.stdin.once('close',stop)});
  }
  child.stdin.end();
  if((await done)[0]!==0)throw Error('Falló FFmpeg. Se necesitan qtrle y libvpx-vp9.');
  tmp.forEach((file,i)=>fs.renameSync(file,base+(i?'.webm':'.mov')));
 }finally{
  if(child.exitCode===null)child.kill();
  await done;for(const file of tmp)fs.rmSync(file,{force:true});
 }
}
async function main(){
 if(modo==='lista'){for(const [id,p] of Object.entries(F.catalogo))console.log(id,p.nombre,p.cuadros+' cuadros');return}
 if(!entrada||!['validar','svg','png','video','json'].includes(modo))throw Error('Uso: node fixie.cjs lista | validar|svg|png|video|json P21|archivo.json [carpeta] [cuadro]');
 const c=read(entrada),a=F.preparar(c);check(a);
 console.log(c.nombre+' · '+a.cuadros+' cuadros · '+a.duracion+' s');
 if(modo==='validar')return;
 const base=path.join(out,'Fixie_'+path.parse(entrada).name.replace(/[^a-zA-Z0-9_-]/g,'_'));
 fs.mkdirSync(out,{recursive:true});
 if(modo==='json')return fs.writeFileSync(base+'.json',JSON.stringify(c,null,2)+'\n');
 let sharp;
 if(modo!=='svg'){
  try{sharp=require('sharp')}catch{throw Error('Instalá sharp con npm install --include=optional desde la carpeta del proyecto.')}
 }
 if(modo==='video')await video(a,sharp,base);
 else for(let i of indice===undefined?Array.from({length:a.cuadros},(_,k)=>k):[Number(indice)]){
  const svg=a.cuadro(i),file=base+'_'+String(i).padStart(4,'0')+'.'+modo;
  if(modo==='svg')fs.writeFileSync(file,svg);
  else await sharp(Buffer.from(svg)).png().toFile(file);
 }
 console.log('Guardado en '+path.resolve(out));
}
main().catch(e=>{console.error(e.message);process.exitCode=1});
