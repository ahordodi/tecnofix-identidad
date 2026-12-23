import sys,os,json,numpy as np,wave
sys.path.insert(0,'../vox'); os.environ['VOZ']=os.path.abspath('../vox/voz.wav')
import render as R
R.OUT=os.path.abspath('out'); d=json.load(open('sfx.json')); D=d['dur']
R.MAPA_SFX.update(air='whoosh/woosh_fs683096.mp3',drill='taller/impact_drill_fs179725.mp3',slap='golpe/cinematic_impact_fs177242.mp3',slide='whoosh/swipe_whoosh_fs60007.mp3',click='click/ui_button_click_fs467951.mp3')
ev=[e for e in d['sfx'] if e[0]!='fan']; fan=[e for e in d['sfx'] if e[0]=='fan'][0]; ap=[e for e in d['sfx'] if e[0]=='glitch'][0][1]
R.mix(ev,D,4)
w=wave.open('out/mix.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32767
v=R.leer(os.path.join(R.SON,'taller/fan_3_fs352805.mp3')); a,b=int(fan[1]/30*R.SR),int((ap+10)/30*R.SR); n=b-a; v=np.tile(v,n//len(v)+1)[:n]; v/=np.percentile(np.abs(v),99.5)+1e-9
t=np.linspace(0,1,n); env=np.clip(t/.55,.15,1)*np.clip((1-t)/.12,0,1); x[a:b]+=v*env*.075
x/=max(1,np.abs(x).max()/.97)
o=wave.open('out/mix.wav','wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(R.SR); o.writeframes((x*32767).astype(np.int16).tobytes()); o.close(); print('sonido listo',D)
