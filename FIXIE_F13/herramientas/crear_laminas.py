"""Hojas técnicas derivadas del mismo maestro y de sus pivotes reales."""
import json
import math
from fixie_f13 import BASE, PAPER, INK, ORANGE, GRAY, svg, path, circle, rr, text, inner, build


def multiply(a,b):
    return [sum(a[r*3+k]*b[k*3+c] for k in range(3)) for r in range(3) for c in range(3)]


def positions(rig):
    matrices={None:[1,0,0,0,1,0,0,0,1]}; result={}
    for node in rig['nodes']:
        x,y=node['local_pivot']; r=math.radians(node['rest_angle']); m=node['reflection_x'];c=math.cos(r);s=math.sin(r)
        matrix=multiply(matrices[node['parent']],[c*m,-s,x,s*m,c,y,0,0,1])
        matrices[node['id']]=matrix; result[node['id']]=[round(matrix[2],3),round(matrix[5],3)]
    return result


def main():
    rig=json.loads((BASE/'05_Rig_2D/pivotes_y_capas.json').read_text(encoding='utf-8'))
    pivots=positions(rig);rig['stage_pivots_rest']=pivots
    rig['draw_order']='Piernas R/L → pelvis → torso → brazos R/L → cuello → cabeza; ojos sobre visor.'
    (BASE/'05_Rig_2D/pivotes_y_capas.json').write_text(json.dumps(rig,ensure_ascii=False,indent=2),encoding='utf-8')
    out=rr(0,0,1800,1540,0,PAPER,None,0)+text('FIXIE F13 · Construcción 2D',55,65,42,weight=700)
    out+=text('Maestro frontal · 1280 × 1600 unidades · Proporciones robustas',55,108,23,GRAY)
    out+=f'<g transform="translate(10 120) scale(.82)">{inner(build(),"construction_")}</g>'
    marks=[(108,'Aleta · y 108'),(174,'Corona de la carcasa · y 174'),(470,'Base de la cabeza · y 470'),(615,'Pivote de hombros · y 615'),(833,'Pivote de torso · y 833'),(904,'Caderas · y 904'),(1084,'Rodillas · y 1084'),(1500,'Apoyo visual · y ≈ 1500')]
    for y,label in marks:
        yy=120+y*.82
        out+=path(f'M55 {yy}H960',None,GRAY,1,stroke_dasharray='7 7')+text(label,1000,yy+7,22)
    x=1000;y=1450
    out+=text('H = aleta a mentón ≈ 362 u.',x,y,23,weight=700)+text('Altura total ≈ 3,84 H. No estirar por eje.',x,y+38,22,GRAY)
    (BASE/'02_Vector/FIXIE_F13_construccion.svg').write_text(svg(out,1800,1540,defs=False),encoding='utf-8')
    out=rr(0,0,1800,1540,0,PAPER,None,0)+text('FIXIE F13 · Pivotes y jerarquía',55,65,42,weight=700)
    out+=text('Centros calculados desde los transforms del SVG. R / L son anatómicos.',55,108,23,GRAY)
    out+=f'<g transform="translate(10 120) scale(.82)">{inner(build(),"pivot_")}</g>'
    for i,(name,(x,y)) in enumerate(pivots.items()):
        xx=10+x*.82; yy=120+y*.82
        out+=circle(xx,yy,9,ORANGE,INK,2)+text(str(i+1),xx+13,yy-10,19,weight=700)
        out+=text(f'{i+1:02d}  {name}',1010,170+i*55,22,weight=700)
        out+=text(f'({x:g}, {y:g})',1450,170+i*55,20,GRAY)
    (BASE/'05_Rig_2D/FIXIE_F13_pivotes.svg').write_text(svg(out,1800,1540,defs=False),encoding='utf-8')
    print('Construcción y pivotes calculados.')


if __name__=='__main__':main()
