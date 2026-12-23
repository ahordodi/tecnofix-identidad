"""Renderiza un instante como SVG usando los mismos keyframes que JavaScript."""
from pathlib import Path
import argparse
import json
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'herramientas'))
from fixie_f13 import build, animation_data
from movimiento import normalize_clip, sample_normalized


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--clip',type=Path,default=Path(__file__).with_name('C01_presentacion.json'))
    parser.add_argument('--time',type=float,default=1.2)
    parser.add_argument('--out',type=Path,default=Path(__file__).parents[1]/'salidas/cuadro.svg')
    args=parser.parse_args();data=animation_data()
    clip=normalize_clip(json.loads(args.clip.read_text(encoding='utf-8')),data)
    state=sample_normalized(clip,args.time,data['default'])
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(build(state['expression'],state['params'],state['hands']),encoding='utf-8')
    print(f'Cuadro SVG: {args.out} · t={args.time:g} s')


if __name__=='__main__':main()
