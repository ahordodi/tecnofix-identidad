"""Actuación F13: tiempos por canal, anticipación, apoyos y recuperación."""
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT.parent/'herramientas'))
from fixie_f13 import DEFAULT

REST={**DEFAULT,'root_y':8}


def track(key,*points):
    return [[0,REST[key]],*[list(p) for p in points],[4,REST[key]]]


def foot(*points):
    return [[0,0],*[list(p) for p in points],[4,0]]


def action(code,name,legacy,tracks,expression='E02',hands=None,feet=None,note=''):
    expressions=[[0,'E01'],[.58,expression],[3.48,'E01'],[4,'E01']]
    if expression=='E01':expressions=[[0,'E01'],[4,'E01']]
    neutral={'R':'relaxed','L':'relaxed'}
    hand_cues=[[0,neutral],[.32,{**neutral,**(hands or {})}],[3.55,neutral],[4,neutral]]
    blinks=[[.49,.67],[2.55,2.73],[3.39,3.57]] if expression!='E01' else [[.85,1.04],[2.7,2.9]]
    return dict(kind='fixie-dynamic',id=code,name=name,legacy=legacy,seconds=4,fps=30,
                tracks=tracks,feet=feet or {},expressions=expressions,hands=hand_cues,blinks=blinks,note=note)


def library():
    t=track
    actions=[
      action('D01','Espera con balance','A01',{
        'root_x':t('root_x',(.95,-10),(2.05,2),(3.05,11)),
        'root_y':t('root_y',(1.1,12),(2.1,8),(3.15,11)),
        'body':t('body',(.9,-1.3),(2.1,.3),(3.05,1.3)),
        'head':t('head',(1.12,1.5),(2.25,-.3),(3.3,-1.4)),
        'shoulder_R':t('shoulder_R',(1.2,28),(2.4,24),(3.3,26)),
        'shoulder_L':t('shoulder_L',(.95,-24),(2.1,-28),(3.15,-26)),
        'wrist_R':t('wrist_R',(1.4,2),(2.5,-2)),
        'wrist_L':t('wrist_L',(1.1,-2),(2.4,2)),
        'gaze_x':t('gaze_x',(.62,-.8),(1.7,0),(2.7,.8),(3.5,0)),
      },expression='E01',note='Cambios de peso pequeños; ambos tobillos anclados.'),
      action('D02','Saludo con impulso','A02',{
        'root_x':t('root_x',(.24,-6),(.74,18),(1.4,12),(2.3,16),(3.28,-3)),
        'root_y':t('root_y',(.23,17),(.66,9),(1.2,13),(1.8,9),(2.4,12),(3.25,10)),
        'body':t('body',(.22,-1.1),(.69,2.7),(1.42,1.6),(2.35,2.2),(3.3,-.6)),
        'head':t('head',(.37,2.4),(.91,-4.6),(1.8,-2.5),(2.7,-3.2),(3.5,.8)),
        'gaze_x':t('gaze_x',(.16,1.2),(.85,.4),(2.8,0)),
        'shoulder_L':t('shoulder_L',(.24,-18),(.63,-46),(.89,-38),(2.65,-38),(3.5,-26)),
        'elbow_L':t('elbow_L',(.32,-25),(.78,131),(1.0,119),(2.7,125),(3.55,-16)),
        'wrist_L':t('wrist_L',(.46,-8),(.94,22),(1.29,-21),(1.66,22),(2.03,-20),(2.42,17),(2.8,-6),(3.6,0)),
        'shoulder_R':t('shoulder_R',(.8,29),(1.55,23),(2.65,28)),
        'elbow_R':t('elbow_R',(.9,-21),(2.2,-12)),
      },expression='E03',hands={'L':'open'},note='El peso anticipa el brazo y la muñeca termina el gesto.'),
      action('D03','Explica con intención','A03',{
        'root_x':t('root_x',(.27,-5),(.87,17),(1.7,10),(2.5,19),(3.3,0)),
        'root_y':t('root_y',(.3,14),(.85,9),(1.7,14),(2.5,9),(3.5,11)),
        'body':t('body',(.3,-.8),(.78,2.7),(1.65,1.1),(2.4,2.5),(3.4,-.4)),
        'head':t('head',(.45,-1),(.98,4.6),(1.9,-2.7),(2.75,3.8),(3.6,-.6)),
        'gaze_x':t('gaze_x',(.22,1.5),(1.2,.8),(1.6,0),(2.14,1.3),(3.1,0)),
        'shoulder_L':t('shoulder_L',(.23,-31),(.72,-9),(1.2,-15),(2.35,-10),(3.45,-26)),
        'elbow_L':t('elbow_L',(.37,-25),(.89,104),(1.5,78),(2.34,100),(2.9,87),(3.65,-16)),
        'wrist_L':t('wrist_L',(.53,-12),(1.02,12),(1.78,-5),(2.54,11),(3.55,0)),
        'shoulder_R':t('shoulder_R',(.95,24),(2.3,29)),
      },hands={'L':'open'},note='Dos acentos de explicación con mirada previa y recuperación del torso.'),
      action('D04','Celebra con rebote','A04',{
        'root_x':t('root_x',(.35,-6),(1.0,10),(1.55,-8),(2.2,9),(3.25,0)),
        'root_y':t('root_y',(.32,25),(.91,5),(1.45,19),(1.93,6),(2.4,17),(3.25,10)),
        'body':t('body',(.32,-2),(1.0,2.8),(1.65,-2.6),(2.24,2.1),(3.45,-.5)),
        'head':t('head',(.45,2.5),(1.16,-4),(1.88,3),(2.52,-2),(3.6,.5)),
        'shoulder_R':t('shoulder_R',(.36,8),(.97,54),(1.3,46),(2.4,50),(3.5,26)),
        'shoulder_L':t('shoulder_L',(.35,-8),(.89,-54),(1.3,-46),(2.35,-50),(3.5,-26)),
        'elbow_R':t('elbow_R',(.4,-30),(1.09,127),(1.55,111),(2.4,121),(3.6,-16)),
        'elbow_L':t('elbow_L',(.38,-30),(1.0,127),(1.52,112),(2.35,121),(3.6,-16)),
        'wrist_R':t('wrist_R',(1.3,9),(1.88,-7),(2.5,5)),
        'wrist_L':t('wrist_L',(1.24,-9),(1.8,7),(2.5,-5)),
      },expression='E03',hands={'R':'open','L':'open'},note='Preparación, extensión y dos rebotes con las botas apoyadas.'),
      action('D05','Piensa y encuentra','A05',{
        'root_x':t('root_x',(.3,4),(.95,-17),(2.2,-12),(3.25,3)),
        'root_y':t('root_y',(.32,13),(1.0,11),(2.2,16),(3.1,9)),
        'body':t('body',(.32,.7),(.9,-2.1),(2.4,-1.4),(3.3,.5)),
        'head':t('head',(.47,-1.5),(1.15,8),(2.13,5),(2.7,8),(3.6,-.8)),
        'gaze_x':t('gaze_x',(.2,-1),(1.2,-.6),(2.22,.8),(3.1,0)),
        'gaze_y':t('gaze_y',(.5,-.5),(2.45,-.3),(3.25,0)),
        'shoulder_R':t('shoulder_R',(.34,30),(.85,-38),(1.12,-34),(2.7,-35),(3.5,26)),
        'elbow_R':t('elbow_R',(.4,-7),(1.02,-131),(1.4,-124),(2.7,-127),(3.6,-16)),
        'wrist_R':t('wrist_R',(.65,3),(1.25,-13),(2.65,-7),(3.6,0)),
        'elbow_L':t('elbow_L',(.9,-23),(2.6,-19)),
      },expression='E05',hands={'R':'fist'},note='La mirada empieza antes de que la mano llegue al mentón.'),
      action('D06','Presenta con ambas','A06',{
        'root_x':t('root_x',(.3,-6),(.95,10),(1.85,-12),(2.7,13),(3.4,0)),
        'root_y':t('root_y',(.28,18),(.86,8),(1.8,14),(2.6,9),(3.4,11)),
        'body':t('body',(.3,-1.2),(.9,1.8),(1.8,-1.8),(2.7,2),(3.5,-.4)),
        'head':t('head',(.42,1.4),(1.15,-3.4),(2.08,3.3),(2.95,-2.6),(3.7,.3)),
        'gaze_x':t('gaze_x',(.2,-1.2),(1.45,1.2),(2.8,0)),
        'shoulder_R':t('shoulder_R',(.32,30),(.79,11),(1.17,16),(2.7,15),(3.5,26)),
        'shoulder_L':t('shoulder_L',(.34,-30),(.9,-10),(1.27,-16),(2.65,-15),(3.5,-26)),
        'elbow_R':t('elbow_R',(.4,-23),(.93,105),(1.4,90),(2.6,99),(3.6,-16)),
        'elbow_L':t('elbow_L',(.45,-23),(1.05,104),(1.5,91),(2.75,99),(3.65,-16)),
        'wrist_R':t('wrist_R',(1.14,-11),(1.85,-3),(2.8,-8),(3.7,0)),
        'wrist_L':t('wrist_L',(1.26,11),(2.0,3),(2.8,8),(3.7,0)),
      },hands={'R':'open','L':'open'},note='Los dos brazos llegan con un pequeño desfase y el cuerpo acompaña.'),
      action('D07','Asiente con el cuerpo','A07',{
        'root_x':t('root_x',(.6,-6),(1.45,4),(2.25,-3),(3.1,0)),
        'root_y':t('root_y',(.55,10),(.95,16),(1.3,8),(1.75,14),(2.1,8),(3.25,10)),
        'body':t('body',(.6,-.7),(1.0,1.5),(1.37,-.6),(1.8,1.2),(2.3,0)),
        'head':t('head',(.6,-4),(1.12,8),(1.48,-3.4),(1.94,6),(2.42,-1.5),(3.2,0)),
        'elbow_R':t('elbow_R',(.85,-12),(1.8,-18),(2.8,-14)),
        'elbow_L':t('elbow_L',(.95,-12),(1.85,-18),(2.85,-14)),
        'gaze_y':t('gaze_y',(.92,.4),(1.4,0),(1.78,.25),(2.3,0)),
      },expression='E08',note='Dos acentos de asentimiento acompañados por rodillas y torso.'),
      action('D08','Despedida cálida','A08',{
        'root_x':t('root_x',(.25,-4),(.88,16),(1.75,11),(2.5,17),(3.3,-2)),
        'root_y':t('root_y',(.28,15),(.84,8),(1.65,12),(2.4,9),(3.4,11)),
        'body':t('body',(.27,-1),(.82,2.3),(1.8,1.3),(2.55,2),(3.4,-.4)),
        'head':t('head',(.46,-1),(1.08,5.4),(1.95,3.5),(2.8,4),(3.65,-.5)),
        'shoulder_L':t('shoulder_L',(.3,-30),(.75,-15),(1.05,-20),(2.8,-20),(3.5,-26)),
        'elbow_L':t('elbow_L',(.35,-23),(.93,124),(1.3,113),(2.7,117),(3.6,-16)),
        'wrist_L':t('wrist_L',(.6,3),(1.12,20),(1.58,-17),(2.02,20),(2.5,-13),(2.95,7),(3.65,0)),
        'shoulder_R':t('shoulder_R',(.95,28),(2.45,24)),
      },expression='E03',hands={'L':'open'},note='Saludo más pequeño, con transferencia de peso y cierre progresivo.'),
      action('D09','Pasos en el lugar','A01',{
        'root_x':t('root_x',(.45,-21),(1.12,-17),(1.9,21),(2.65,16),(3.4,-8)),
        'root_y':t('root_y',(.4,12),(1.0,8),(1.55,14),(2.2,8),(2.95,14),(3.5,9)),
        'body':t('body',(.5,-2),(1.2,-1),(1.95,2),(2.7,1),(3.45,-.8)),
        'head':t('head',(.7,2),(1.45,.3),(2.15,-2),(2.9,-.3),(3.6,.8)),
        'shoulder_R':t('shoulder_R',(.85,34),(1.5,25),(2.3,18),(3.15,28)),
        'shoulder_L':t('shoulder_L',(.85,-18),(1.5,-25),(2.3,-34),(3.15,-24)),
        'elbow_R':t('elbow_R',(1.05,-24),(2.5,-8)),
        'elbow_L':t('elbow_L',(1.05,-8),(2.5,-24)),
      },feet={
        'L':{'x':foot((.5,0),(.94,24),(1.4,0)),'y':foot((.5,0),(.94,-28),(1.4,0))},
        'R':{'x':foot((1.95,0),(2.4,-24),(2.9,0)),'y':foot((1.95,0),(2.4,-28),(2.9,0))},
      },note='Dos pasos frontales alternos. El pie de apoyo queda fijo; cada pie vuelve a su sitio.'),
      action('D10','Saltito con aterrizaje','A04',{
        'root_y':t('root_y',(.43,27),(.76,11),(1.12,-56),(1.38,-56),(1.79,29),(2.08,8),(2.4,15),(2.9,8)),
        'root_x':t('root_x',(.45,-3),(1.2,2),(1.82,-2),(2.4,0)),
        'body':t('body',(.45,-1.6),(1.05,1.4),(1.5,-.8),(1.85,1.3),(2.4,-.4)),
        'head':t('head',(.56,3),(1.2,-3),(1.9,2.5),(2.5,-1)),
        'shoulder_R':t('shoulder_R',(.46,10),(1.12,52),(1.5,47),(2.05,22),(2.6,28)),
        'shoulder_L':t('shoulder_L',(.46,-10),(1.12,-52),(1.5,-47),(2.05,-22),(2.6,-28)),
        'elbow_R':t('elbow_R',(.5,-27),(1.2,122),(1.5,115),(2.15,-25),(2.8,-16)),
        'elbow_L':t('elbow_L',(.5,-27),(1.2,122),(1.5,115),(2.15,-25),(2.8,-16)),
      },expression='E03',hands={'R':'fist','L':'fist'},feet={
        'R':{'y':foot((.77,0),(1.12,-67),(1.38,-67),(1.76,0))},
        'L':{'y':foot((.77,0),(1.12,-67),(1.38,-67),(1.76,0))},
      },note='Preparación, despegue, vuelo y absorción del impacto sin escalar las carcasas.'),
    ]
    return {a['id']:a for a in actions}


def write_actions():
    actions=library()
    (ROOT/'acciones.json').write_text(json.dumps(actions,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (ROOT/'fixie-actions.js').write_text('(function(g){const actions='+json.dumps(actions,ensure_ascii=False)+';if(typeof module==="object"&&module.exports)module.exports=actions;else g.FIXIE_ACTIONS=actions;})(typeof globalThis!=="undefined"?globalThis:this);\n',encoding='utf-8')
    return actions


if __name__=='__main__':
    write_actions()
