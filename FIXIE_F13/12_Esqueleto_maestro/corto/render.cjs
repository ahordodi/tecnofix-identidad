'use strict';
const fs=require('node:fs'),path=require('node:path'),{once}=require('node:events');
const {spawn}=require('node:child_process'),sharp=require('sharp');
const F=require('../maestro.cjs'),escena=require('./escena.cjs');
const clip=process.argv[2]?JSON.parse(fs.readFileSync(process.argv[2],'utf8')):require('./coreografia.cjs');
const carpeta=process.argv[3]||'salidas';
const anim=F.preparar(clip),ancho=1080,alto=1350;
async function render(){
 fs.mkdirSync(carpeta,{recursive:true});
 const final=path.join(carpeta,'Fixie_taller.mp4'),tmp=final+'.'+process.pid+'.tmp.mp4';
 const ff=spawn(process.env.FFMPEG||'ffmpeg',['-y','-v','error','-f','rawvideo','-pixel_format','rgb24',
  '-video_size',ancho+'x'+alto,'-framerate',String(anim.fps),'-i','pipe:0','-c:v','libx264',
  '-threads','2','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',tmp],
 {stdio:['pipe','inherit','inherit']});
 let fallo;
 ff.stdin.on('error',e=>{fallo=e});
 const fin=once(ff,'close').catch(e=>{fallo=e;return [1]});
 try{
  for(let i=0;i<anim.cuadros;i++){
   const svg=escena(anim.cuadro(i,ancho),i/anim.fps);
   const pix=await sharp(Buffer.from(svg)).removeAlpha().raw().toBuffer();
   if(pix.length!==ancho*alto*3)throw Error('Dimensiones inválidas');
   if(fallo||ff.stdin.destroyed)throw fallo||Error('Se detuvo FFmpeg');
   await new Promise((ok,bad)=>ff.stdin.write(pix,e=>e?bad(e):ok()));
  }
  ff.stdin.end();
  if((await fin)[0]!==0)throw fallo||Error('Falló la exportación MP4');
  fs.renameSync(tmp,final);
  console.log(final,anim.cuadros,'cuadros');
 }finally{
  if(ff.exitCode===null)ff.kill();
  await fin;fs.rmSync(tmp,{force:true});
 }
}
render().catch(e=>{console.error(e);process.exitCode=1});
