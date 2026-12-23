const {spawn}=require('node:child_process'), path=require('node:path');
const rate=48000, idx=t=>Math.round(t*rate);
async function exec(cmd,args,opt={}){
 const p=spawn(cmd,args,{stdio:['pipe','pipe','inherit']});
 const done=require('node:events').once(p,'close');
 const chunks=[];p.stdout.on('data',b=>chunks.push(b));p.stdin.end(opt.input);
 if((await done)[0]!==0)throw Error('Falló '+cmd);
 return Buffer.concat(chunks)
}
async function decode(file){
  const a=await exec('ffmpeg',['-v','error','-i',file,'-ac','1','-ar',String(rate),'-f','f32le','-'],{maxBuffer:64000000});
  return new Float32Array(a.buffer,a.byteOffset,a.length/4)
}
// Trabajar sobre el audio fuente antes de las pausas de la edición larga.
module.exports=async function mix(plan,src,dir,name){
  const vox=await decode(path.join(src,'proyecto/voz.mp3')), bed=await decode(path.join(src,'proyecto/musica.mp3'));
  const out=new Float32Array(idx(plan.segundos)); let off=0;
  if(bed.length<out.length)throw Error('La música no cubre todo el video');
  for(let i=0;i<out.length;i++)out[i]=bed[i]*plan.musica*Math.min(1,i/960,(out.length-i)/30000);
  for(const [a,b] of plan.voz){
    const n=idx(b)-idx(a);
    if(a<0||n<=0||idx(b)>vox.length+1200||off+n>out.length)throw Error('Revisá los cortes de voz');
    for(let i=0;i<n;i++) out[i+off]+=(vox[i+idx(a)]||0)*Math.min(1,i/360,(n-i)/480);
    off+=n
  }
  // Dos notas breves para el desplazamiento y la llegada de cada acento.
  plan.acentos.forEach((t,k)=>{
    const f=[392,523.25,659.25][k%3];
    for(let i=0;i<7680&&idx(t)+i<out.length;i++){
      const s=i/rate;out[idx(t)+i]+=0.055*Math.sin(2*Math.PI*(f*s+7*(1-Math.exp(-65*s))))*Math.min(i/120,1)*Math.exp(-38*s);
    }
  });
  const file=path.join(dir,name+'.wav');
  await exec('ffmpeg',['-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','loudnorm=I=-15:TP=-2:LRA=7','-ar','48000','-c:a','pcm_s24le',file],{input:Buffer.from(out.buffer)});
  const srt=t=>new Date(Math.round(t*1000)).toISOString().slice(11,23).replace('.',',');
  require('node:fs').writeFileSync(path.join(dir,name+'.srt'),plan.texto.map(([start,words],k)=>[k+1,srt(start)+' --> '+srt(plan.texto[k+1]?.[0]??plan.segundos),words.replaceAll('*','').replaceAll('|','\n')+'\n'].join('\n')).join('\n'));
  return file
}
