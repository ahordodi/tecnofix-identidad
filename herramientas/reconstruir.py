from pathlib import Path
import argparse, subprocess, sys, os
ROOT = Path(__file__).resolve().parent
GROUPS = {'logos': 'crear_logos.py', 'perfil': 'crear_perfil.py', 'piezas': 'crear_piezas.py', 'fotos': 'crear_firmas_fotos.py', 'guia': 'crear_guia.py', 'presentacion': 'crear_presentacion.py'}
p = argparse.ArgumentParser(description='Regenera recursos de TECNOFIX R05.')
p.add_argument('grupo', choices=[*GROUPS, 'todo'])
a = p.parse_args()
if (shutil_path := __import__('shutil').which('inkscape')):
    pass
elif a.grupo in ['logos', 'perfil', 'piezas', 'todo']:
    raise SystemExit('No se encuentra Inkscape. Instalalo y agregá su carpeta bin al PATH.')
env = dict(os.environ, PYTHONUTF8='1')
for name in GROUPS if a.grupo == 'todo' else [a.grupo]:
    subprocess.run([sys.executable, str(ROOT / GROUPS[name])], check=True, env=env)
subprocess.run([sys.executable, str(ROOT / 'verificar.py')], check=True, env=env)
