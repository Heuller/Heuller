"""P3: editorial layout, image loading, replay and fallback."""
from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright, expect
import subprocess,sys
root=Path(__file__).resolve().parents[1]
assert (root/"site/prisma.svg").read_bytes()==(root/"experimentos/prisma-p11/hibrido.svg").read_bytes()
with TemporaryDirectory() as temp:
    out=Path(temp)/"export"
    subprocess.run([sys.executable,str(root/"tools/portable.py"),str(out)],check=True)
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(out)))
    worker=Thread(target=server.serve_forever,daemon=True);worker.start()
    base=f"http://127.0.0.1:{server.server_port}/"
    evidence=root/"p32-evidence";evidence.mkdir(exist_ok=True)
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch()
            for width in (320,390,768,1366):
                page=browser.new_page(viewport={"width":width,"height":844},reduced_motion="reduce")
                page.set_default_timeout(8000)
                errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
                page.goto(base+"prisma.html")
                page.evaluate("document.fonts.ready")
                expect(page.locator("main section")).to_have_count(11)
                expect(page.locator("#espectro-replay")).to_be_hidden()
                for dark in (False,True):
                    if dark: page.locator(".theme").click()
                    assert page.evaluate("Promise.race([Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode()})).then(()=>true),new Promise((_,reject)=>setTimeout(()=>reject(new Error('image decode timeout')),10000))])")
                    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"),(width,dark)
                    assert page.locator(".context-fields span").evaluate_all("nodes=>getComputedStyle(nodes[0]).backgroundColor===getComputedStyle(nodes[1]).backgroundColor")
                    if width in (390,1366): page.locator(".prisma-authorship").screenshot(path=str(evidence/f"{width}-{'dark' if dark else 'light'}.png"))
                expect(page.locator(".author-transfers article")).to_have_count(3)
                expect(page.locator(".author-comparison article")).to_have_count(2)
                expect(page.locator(".author-link")).to_have_attribute("href","sobre.html")
                page.locator('a[href="#contexto"]').click()
                expect(page.locator("#contexto")).to_be_in_viewport()
                page.locator(".prisma-sources summary").click()
                expect(page.locator(".prisma-sources")).to_have_attribute("open","")
                assert not errors,errors
                page.close()
            page=browser.new_page(viewport={"width":1366,"height":844},reduced_motion="no-preference")
            page.goto(base+"prisma.html")
            expect(page.locator("#espectro-replay")).to_be_visible()
            page.locator("#espectro-replay").click()
            page.wait_for_function("document.querySelector('#espectro-stage svg').getAnimations({subtree:true}).length>20")
            page.wait_for_function("!document.querySelector('#espectro-stage svg').getAnimations({subtree:true}).length")
            browser.close()
        print("P3.2 editorial, authorship, themes, widths, image loading, links and gyro replay OK")
    finally:
        server.shutdown();server.server_close();worker.join()
