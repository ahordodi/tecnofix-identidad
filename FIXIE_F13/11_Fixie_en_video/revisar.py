from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,base64
from contextlib import contextmanager
here=Path(__file__).resolve().parent
@contextmanager
def viewer():
 with sync_playwright() as pl:
  b=pl.chromium.launch(executable_path='/usr/bin/chromium',headless=True)
  p=b.new_page(offline=True,reduced_motion='reduce')
  errs=[]
  p.on('pageerror',lambda e:errs.append(str(e)))
  p.set_content((here.parent/'ABRIR_FIXIE.html').read_text())
  assert not errs,errs
  yield p
  b.close()
  assert not errs,errs
def render(p,folder):
 folder.mkdir(exist_ok=True,parents=True)
 for code in p.evaluate('Object.keys(DATA.poses)'):
  p.evaluate('id=>FIXIE.setPose(id)',code)
  (folder/(code+'.svg')).write_text(p.evaluate('FIXIE.getSvg()'))
  (folder/(code+'.png')).write_bytes(base64.b64decode(p.evaluate('FIXIE.exportPNG(640,800)').split(',')[1]))
 for code in p.evaluate('Object.keys(ACTIONS)'):
  for k in range(10):
   img=p.evaluate('async ([id,k])=>{FIXIE.renderAt(id,ACTIONS[id].seconds*k/10);return await FIXIE.exportPNG(320,400)}',[code,k])
   (folder/(code+'_'+str(k)+'.png')).write_bytes(base64.b64decode(img.split(',')[1]))
if __name__=='__main__':
 with viewer() as p:render(p,Path(sys.argv[1]))
