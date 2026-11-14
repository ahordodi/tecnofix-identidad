"""Motor determinista de tiempos y controles. No dibuja ni modifica carcasas."""
import math

CONTROLS = {
    'root_x': dict(label='Desplazamiento X',min=-2000,max=2000,unit='u'),
    'root_y': dict(label='Desplazamiento Y',min=-2000,max=2000,unit='u'),
    'body': dict(label='Torso',min=-5,max=5,unit='deg'),
    'head': dict(label='Cabeza',min=-12,max=12,unit='deg'),
    'shoulder_R': dict(label='Hombro derecho',min=-40,max=60,unit='deg'),
    'shoulder_L': dict(label='Hombro izquierdo',min=-60,max=40,unit='deg'),
    'elbow_R': dict(label='Codo derecho',min=-135,max=135,unit='deg'),
    'elbow_L': dict(label='Codo izquierdo',min=-135,max=135,unit='deg'),
    'wrist_R': dict(label='Muñeca derecha',min=-35,max=35,unit='deg'),
    'wrist_L': dict(label='Muñeca izquierda',min=-35,max=35,unit='deg'),
    'hip_R': dict(label='Cadera derecha',min=-15,max=15,unit='deg'),
    'hip_L': dict(label='Cadera izquierda',min=-15,max=15,unit='deg'),
    'knee_R': dict(label='Rodilla derecha',min=-35,max=35,unit='deg'),
    'knee_L': dict(label='Rodilla izquierda',min=-35,max=35,unit='deg'),
    'ankle_R': dict(label='Tobillo derecho',min=-20,max=20,unit='deg'),
    'ankle_L': dict(label='Tobillo izquierdo',min=-20,max=20,unit='deg'),
    'gaze_x': dict(label='Mirada X',min=-1.8,max=1.8,unit='head_u'),
    'gaze_y': dict(label='Mirada Y',min=-.8,max=.8,unit='head_u'),
    'blink': dict(label='Parpadeo',min=0,max=1,unit='ratio'),
}
EASINGS = ['smoothstep','linear','easeInQuad','easeOutCubic','easeInOutSine']


def finite(value,label):
    if isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value):
        raise ValueError(f'{label}: se necesita un número finito')
    return value


def validate_params(params,defaults):
    if not isinstance(params,dict):raise ValueError('params debe ser un objeto')
    for key,value in params.items():
        if key not in defaults:raise ValueError(f'Control desconocido: {key}')
        finite(value,key)
        rule=CONTROLS[key]
        if not rule['min']<=value<=rule['max']:raise ValueError(f'{key}: fuera de {rule["min"]}..{rule["max"]}')


def ease(name,u):
    if name=='linear':return u
    if name=='easeInQuad':return u*u
    if name=='easeOutCubic':return 1-(1-u)**3
    if name=='easeInOutSine':return (1-math.cos(math.pi*u))/2
    if name=='smoothstep':return u*u*(3-2*u)
    raise ValueError(f'Curva desconocida: {name}')


def normalize_clip(clip,data):
    if not isinstance(clip,dict):raise ValueError('La acción debe ser un objeto')
    seconds=finite(clip.get('seconds'),'seconds')
    fps=finite(clip.get('fps',24),'fps')
    if not 0<seconds<=120 or not 1<=fps<=60 or int(fps)!=fps:raise ValueError('Duración 0..120 s y fps entero 1..60')
    mode=clip.get('stateMode','midpoint');curve=clip.get('ease','smoothstep')
    if mode not in ['midpoint','hold']:raise ValueError('stateMode debe ser midpoint o hold')
    if curve not in EASINGS:raise ValueError(f'Curva desconocida: {curve}')
    raw=clip.get('frames')
    if not isinstance(raw,list) or len(raw)<2:raise ValueError('Se necesitan al menos dos keyframes')
    frames=[];previous=-1
    for spec in raw:
        if not isinstance(spec,dict):raise ValueError('Cada keyframe debe ser un objeto')
        t=finite(spec.get('t'),'t')
        if not 0<=t<=seconds or t<=previous:raise ValueError('Los tiempos deben crecer estrictamente dentro de la duración')
        previous=t
        pose={}
        if 'pose' in spec:
            if spec['pose'] not in data['poses']:raise ValueError(f'Pose desconocida: {spec["pose"]}')
            pose=data['poses'][spec['pose']]
        if not isinstance(spec.get('params',{}),dict):raise ValueError('params debe ser un objeto')
        if not isinstance(spec.get('hands',{}),dict):raise ValueError('hands debe ser un objeto')
        params={**data['default'],**pose.get('params',{}),**spec.get('params',{})}
        validate_params(params,data['default'])
        expression=spec.get('expression',pose.get('expression','E01'))
        if expression not in data['expressions']:raise ValueError(f'Expresión desconocida: {expression}')
        hands={**dict(R='relaxed',L='relaxed'),**pose.get('hands',{}),**spec.get('hands',{})}
        if set(hands)!=set(['R','L']) or any(h not in data['hands'] for h in hands.values()):raise ValueError('Mano o lado desconocido')
        arrival=spec.get('ease',curve)
        if arrival not in EASINGS:raise ValueError(f'Curva desconocida: {arrival}')
        frames.append(dict(t=t,params=params,expression=expression,hands=hands,ease=arrival))
    if frames[0]['t']!=0 or frames[-1]['t']!=seconds:raise ValueError('El primer keyframe debe estar en 0 y el último en seconds')
    blinks=clip.get('blinks',[])
    if not isinstance(blinks,list):raise ValueError('blinks debe ser una lista')
    for interval in blinks:
        if not isinstance(interval,list) or len(interval)!=2:raise ValueError('Cada parpadeo es [inicio, fin]')
        start,end=interval;finite(start,'inicio de parpadeo');finite(end,'fin de parpadeo')
        if not 0<=start<end<=seconds:raise ValueError('Intervalo de parpadeo inválido')
    return dict(name=clip.get('name','Mi acción'),seconds=seconds,fps=int(fps),stateMode=mode,ease=curve,frames=frames,blinks=blinks)


def sample_normalized(clip,t,defaults):
    t=max(0,min(finite(t,'tiempo'),clip['seconds']))
    keys=clip['frames'];lo,hi=keys[0],keys[-1]
    for left,right in zip(keys,keys[1:]):
        if left['t']<=t<=right['t']:lo,hi=left,right;break
    u=(t-lo['t'])/(hi['t']-lo['t']);v=ease(hi['ease'],u)
    params={k:lo['params'][k]+(hi['params'][k]-lo['params'][k])*v for k in defaults}
    for start,end in clip['blinks']:
        if start<=t<=end:params['blink']=max(params['blink'],math.sin(math.pi*(t-start)/(end-start))**2)
    categorical=hi if (u>=.5 if clip['stateMode']=='midpoint' else t>=hi['t']) else lo
    return dict(params=params,expression=categorical['expression'],hands=dict(categorical['hands']))
