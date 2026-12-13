"""Comprueba ambas secuencias decodificadas y las poses editables."""
from pathlib import Path
import json,subprocess,xml.etree.ElementTree as ET
from PIL import Image
root=Path(__file__).resolve().parent
actions=json.loads((root/'indice.json').read_text())
assert len(actions)==24
results=[]
for clip in actions:
 name='Fixie_'+clip['id']
 with Image.open(root/'GIF'/(name+'.gif')) as im:
  assert im.size==(400,500) and im.info['loop']==0
  assert im.n_frames==round(clip['seconds']*20),(name,im.n_frames)
  count=im.n_frames
  for i in range(count):
   im.seek(i)
   alpha=im.convert('RGBA').getchannel('A')
   assert im.info['duration']==50 and alpha.getextrema()==(0,255)
   l,t,r,b=alpha.getbbox()
   assert min(l,t,400-r,500-b)>0,(name,i)
 path=root/'WEBM'/(name+'.webm')
 stream=json.loads(subprocess.check_output(['ffprobe','-loglevel','error','-show_streams','-of','json',str(path)]))['streams'][0]
 assert (stream['width'],stream['height'],stream['codec_name'],stream['avg_frame_rate'])==(800,1000,'vp9','30/1')
 # libvpx expone el plano alfa de VP9.
 data=subprocess.check_output(['ffmpeg','-loglevel','error','-c:v','libvpx-vp9','-i',str(path),'-vf','alphaextract,scale=80:100:flags=neighbor','-pix_fmt','gray','-f','rawvideo','-'])
 frames=round(clip['seconds']*30)
 assert len(data)==frames*8000,(name,len(data))
 for i in range(frames):
  alpha=data[i*8000:(i+1)*8000]
  assert min(alpha)<5 and max(alpha)>250 and alpha[0]<5
 results.append(dict(id=clip['id'],frames_gif=count,frames_webm=frames))
files=list((root/'Poses_SVG').glob('*.svg'))
assert len(files)==28
for file in files:
 svg=ET.parse(file).getroot()
 ids=[node.get('id') for node in svg.iter() if node.get('id')]
 assert len(ids)==len(set(ids)) and not any(node.tag.endswith('}image') for node in svg.iter())
 assert {'head_shell','hand_R','hand_L','foot_R','foot_L'}<={node.get('data-fixie-id') for node in svg.iter()}
print('OK',len(files),'SVG,',len(results),'GIF y WebM con alfa')
(root/'VALIDACION.json').write_text(json.dumps(dict(version='1.4.0',svg=len(files),alpha=True,clips=results),indent=2)+'\n')
