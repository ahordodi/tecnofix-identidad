"""Verifica los videos realmente codificados y el alfa decodificado del WebM."""
from pathlib import Path
import io
import json
import subprocess
import xml.etree.ElementTree as ET
from fractions import Fraction
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]


def require(value,message):
    if not value:raise ValueError(message)


def probe(path):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(path)],text=True))['streams'][0]


def main():
    output=ROOT/'01_Videos'
    manifest=json.loads((output/'indice.json').read_text(encoding='utf-8'))
    require([p['id'] for p in manifest]==[f'D{i:02d}' for i in range(1,11)],'Deben existir los diez videos')
    results=[]
    for item in manifest:
        mp4=probe(output/item['mp4']);webm=probe(output/item['webm'])
        for stream in [mp4,webm]:
            require((stream['width'],stream['height'])==(1080,1350),item['id']+': dimensiones incorrectas')
            require(Fraction(stream['avg_frame_rate'])==30,item['id']+': fps incorrectos')
            require(int(stream['nb_read_frames'])==120,item['id']+': faltan cuadros')
        require(mp4['codec_name']=='h264' and webm['codec_name']=='vp9',item['id']+': códec incorrecto')
        require(abs(float(mp4['duration'])-4)<.001,item['id']+': duración incorrecta')
        tags={k.lower():v for k,v in webm.get('tags',{}).items()}
        require(tags.get('alpha_mode')=='1',item['id']+': falta la marca de alfa')
        # El decoder libvpx expone alfa; el decoder VP9 nativo puede omitirlo.
        payload=subprocess.check_output(['ffmpeg','-hide_banner','-loglevel','error','-c:v','libvpx-vp9','-i',str(output/item['webm']),'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
        with Image.open(io.BytesIO(payload)) as image:
            require(image.mode=='RGBA' and image.getchannel('A').getextrema()==(0,255),item['id']+': WebM sin transparencia real')
        stem=Path(item['mp4']).stem
        with Image.open(ROOT/'02_Cuadros'/f'{stem}.png') as image:
            require(image.size==(1280,1600) and image.getchannel('A').getextrema()==(0,255),item['id']+': cuadro PNG incorrecto')
        svg=ET.parse(ROOT/'02_Cuadros'/f'{stem}.svg').getroot()
        require(not any(e.tag.endswith('}image') for e in svg.iter()),item['id']+': SVG con imagen incrustada')
        parts={e.get('data-fixie-id') for e in svg.iter()}
        required={'head_shell','torso_shell','pelvis','arm_R','arm_L','forearm_R','forearm_L','leg_R','leg_L','shin_R','shin_L','foot_R','foot_L'}
        require(required.issubset(parts) and any(e.tag.endswith('}path') for e in svg.iter()),item['id']+': faltan piezas vectoriales')
        results.append({'id':item['id'],'size':[1080,1350],'fps':30,'frames':120,'seconds':4,'mp4':'H.264','webm':'VP9 RGBA','decoded_alpha_range':[0,255],'native_svg':True})
    comparison=probe(output/'COMPARACION_RIG_F13.mp4')
    require((comparison['width'],comparison['height'])==(1440,1080) and int(comparison['nb_read_frames'])==180,'Comparación incompleta')
    require(Fraction(comparison['avg_frame_rate'])==15 and abs(float(comparison['duration'])-12)<.001,'Duración de comparación incorrecta')
    with Image.open(ROOT/'COMPARACION_RIG_F13.gif') as gif:
        require(gif.size==(640,480) and gif.n_frames>100,'GIF de comparación incompleto')
    report={'status':'PASS','version':'1.3.0','clips':results,'comparison':{'size':[1440,1080],'seconds':12,'frames':180,'fps':15},'animated_gif_size':[640,480]}
    (output/'VALIDACION_VIDEOS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('OK: diez MP4 y diez WebM de 120 cuadros; alfa decodificado; cuadros SVG/PNG y comparación de 12 s.')


if __name__=='__main__':
    main()
