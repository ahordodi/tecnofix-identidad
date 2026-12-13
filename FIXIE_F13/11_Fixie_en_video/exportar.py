"""Render sin conexión, WebM VP9 con alfa y GIF con transparencia de un bit."""
from revisar import viewer,here
import tempfile,sys,subprocess,base64,json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

def ff(*args):
 subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y',*args],check=True)

def encode(id,folder):
 source=['-framerate','30','-i',str(folder/'%03d.png')]
 ff(*source,'-c:v','libvpx-vp9','-pix_fmt','yuva420p','-crf','18','-b:v','0','-threads','2','-row-mt','1','-speed','4','-auto-alt-ref','0','-metadata:s:v:0','alpha_mode=1',str(here/'WEBM'/('Fixie_'+id+'.webm')))
 ff(*source,'-filter_complex','fps=20,scale=400:500:flags=lanczos,split[a][b];[a]palettegen=reserve_transparent=1:max_colors=128[p];[b][p]paletteuse=dither=none:alpha_threshold=128','-loop','0',str(here/'GIF'/('Fixie_'+id+'.gif')))
 print(id,flush=True)

def export(tmp,ids):
 for sub in ['WEBM','GIF','Poses_SVG']:(here/sub).mkdir(exist_ok=True)
 with viewer() as p,ThreadPoolExecutor(1) as pool:
  tasks=[]
  for id in p.evaluate("Object.keys(DATA.poses)"):
   p.evaluate('id=>FIXIE.setPose(id)',id)
   (here/'Poses_SVG'/('Fixie_'+id+'.svg')).write_text(p.evaluate('FIXIE.getSvg()'))
  clips=p.evaluate('Object.values(ACTIONS).map(({id,name,seconds,note})=>({id,name,seconds,note}))')
  (here/'indice.json').write_text(json.dumps(clips,ensure_ascii=False,indent=2)+'\n')
  for clip in clips:
   id=clip['id']
   if ids and id not in ids: continue
   folder=tmp/id
   folder.mkdir(exist_ok=True,parents=True)
   for i in range(round(clip['seconds']*30)):
    png=p.evaluate("""async ([id,i])=>{rig.renderAt(id,i/30);return await FIXIE.exportPNG(800,1000)}""",[id,i])
    (folder/('%03d.png'%i)).write_bytes(base64.b64decode(png.split(',')[1]))
   tasks.append(pool.submit(encode,id,folder))
  for t in tasks:t.result()
if __name__=='__main__':
 if len(sys.argv)>1:export(Path(sys.argv[1]),sys.argv[2:])
 else:
  with tempfile.TemporaryDirectory() as tmp:export(Path(tmp),[])
