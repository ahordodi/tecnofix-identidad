"""Prueba de integración del visor local. Requiere Playwright y Chromium."""
from pathlib import Path
import argparse
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import shutil
import threading
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


@contextmanager
def local_server():
    class QuietHandler(SimpleHTTPRequestHandler):
        def log_message(self,*args):
            pass
    handler=partial(QuietHandler,directory=str(ROOT.parents[1]))
    server=ThreadingHTTPServer(('127.0.0.1',0),handler)
    thread=threading.Thread(target=server.serve_forever,daemon=True)
    thread.start()
    try:
        yield f'http://127.0.0.1:{server.server_address[1]}'
    finally:
        server.shutdown()
        server.server_close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chromium',default=shutil.which('chromium') or shutil.which('google-chrome'))
    parser.add_argument('--capturas',type=Path)
    args = parser.parse_args()
    errors = []
    external_requests = []
    with local_server() as origin, sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.chromium,headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
        context = browser.new_context(accept_downloads=True,viewport={'width':1440,'height':1100})
        page = context.new_page()
        page.on('pageerror',lambda error:errors.append(str(error)))
        page.on('request',lambda request:external_requests.append(request.url) if not request.url.startswith(origin+'/') else None)
        url=origin+'/FIXIE_F13/09_Catalogo_40_poses/VER_CATALOGO.html'
        page.goto(url,wait_until='load')
        ready = 'document.querySelector("#preview").complete && document.querySelector("#preview").naturalWidth > 0'
        page.wait_for_function(ready)
        assert page.locator('#grid button').count() == 40
        page.locator('#search').fill('señala')
        assert page.locator('#grid button').count() == 3
        page.locator('#search').fill('P28')
        assert page.locator('#grid button').count() == 1
        page.locator('[data-pose="P28"]').click()
        assert page.locator('#title').inner_text() == 'P28 · Con llave inglesa'
        original = page.locator('#download').get_attribute('href')
        page.locator('#background').select_option('navy')
        assert page.locator('#stage').evaluate('(e)=>getComputedStyle(e).backgroundColor') == 'rgb(20, 44, 58)'
        assert page.locator('#download').get_attribute('href') == original
        with page.expect_download() as download:
            page.locator('#download').click()
        assert download.value.suggested_filename == 'P28_con_llave.png'
        page.locator('#search').fill('')
        page.locator('#category').select_option('Diagnóstico, taller y reparación')
        assert page.locator('#grid button').count() == 10
        page.locator('[data-pose="P37"]').click()
        page.wait_for_function(ready)
        assert page.evaluate('FIXIE_CATALOG.getPose().id') == 'P37'
        assert page.locator('#preview').get_attribute('src') == '01_PNG/P37_en_computadora.png'
        if args.capturas:
            args.capturas.mkdir(parents=True,exist_ok=True)
            page.screenshot(path=str(args.capturas/'escritorio.png'))
        page.locator('#category').select_option('all')
        page.evaluate('FIXIE_CATALOG.setPose("P40")')
        assert page.evaluate('FIXIE_CATALOG.getPose().id') == 'P40'
        page.set_viewport_size({'width':390,'height':844})
        page.evaluate('window.scrollTo(0,0)')
        assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
        if args.capturas:
            page.screenshot(path=str(args.capturas/'celular.png'))
        page.reload(wait_until='load')
        assert page.locator('#grid button').count() == 40
        page.evaluate('FIXIE_CATALOG.setPose("P39")')
        page.wait_for_function(ready)
        assert not errors,errors
        assert not external_requests,external_requests
        browser.close()
    report = dict(status='ok',browser='Chromium',transport='HTTP local',external_requests=external_requests,file_protocol_tested=False,desktop_width=1440,mobile_width=390,horizontal_overflow=False,checks=['40 tarjetas','búsqueda con acentos','búsqueda por código','selección y descarga PNG','filtro de categoría','fondo de vista previa','API de selección','recarga con archivos locales y sin solicitudes externas'],javascript_errors=errors)
    (ROOT/'03_Datos/VALIDACION_VISOR.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False))


if __name__ == '__main__':
    main()
