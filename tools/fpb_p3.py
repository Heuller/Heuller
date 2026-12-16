from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright,expect
import subprocess,sys
root=Path(__file__).resolve().parents[1]
assert (root/"site/fpb.svg").read_bytes()==(root/"experimentos/fpb-p23/mesa.svg").read_bytes()
evidence=root/"fpb-p3-evidence";evidence.mkdir(exist_ok=True)
with TemporaryDirectory() as t:
    out=Path(t)/"site"
    subprocess.run([sys.executable,str(root/"tools/portable.py"),str(out)],check=True)
    assert all((out/x).is_file() for x in ("fpb.html","fpb.svg","fpb.css","fpb-player.js","fpb-motion.js","fpb-scene.js"))
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(out)))
    worker=Thread(target=server.serve_forever,daemon=True);worker.start()
    base=f"http://127.0.0.1:{server.server_port}/"
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch()
            for w in (320,390,768,1366):
                page=browser.new_page(viewport={"width":w,"height":900},reduced_motion="no-preference")
                page.set_default_timeout(12000)
                errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
                page.goto(base+"fpb.html")
                expect(page.locator("h1")).to_have_count(1)
                expect(page.locator(".fpb-chapter")).to_have_count(8)
                for dark in (False,True):
                    if dark:page.locator(".theme").click()
                    for name in ("ensaio","prancha","livro"):
                        page.locator(f".fpb-proof-controls button[data-layout={name}]").click()
                        expect(page.locator(".fpb-opening")).to_have_attribute("data-layout",name)
                        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"),(w,dark,name)
                        if w in (390,1366):
                            page.locator(".fpb-hero").screenshot(path=str(evidence/f"hero-{name}-{w}-{dark}.png"))
                    if w in (390,1366):
                        for id in ("pergunta","metodo","autoria","livro","rigor"):
                            page.locator("section[aria-labelledby="+id+"]").screenshot(path=str(evidence/f"{id}-{w}-{dark}.png"))
                    stage=page.locator("#partilha-stage")
                    stage.locator("img").evaluate("e=>e.decode()")
                    page.locator(".fpb-replay").click()
                    expect(stage).to_have_attribute("data-state","playing")
                    assert stage.locator("svg").count()==1
                    expect(stage).to_have_attribute("data-state","still",timeout=8000)
                    assert stage.locator("svg").count()==0
                    assert stage.locator("img").get_attribute("src")=="fpb.svg"
                page.locator(".fpb-replay").click()
                expect(page.locator("#partilha-stage")).to_have_attribute("data-state","playing")
                page.emulate_media(reduced_motion="reduce")
                expect(page.locator("#partilha-stage")).to_have_attribute("data-state","still")
                expect(page.locator(".fpb-replay")).to_be_hidden()
                page.goto(base+"index.html?modo=indice#obra4")
                expect(page.locator(".project")).to_have_count(5)
                page.locator("#obra4 .study").click()
                expect(page).to_have_url(base+"fpb.html?via=indice")
                page.locator(".case-footer a").first.click()
                expect(page.locator(".projects.list")).to_be_visible()
                expect(page.locator("#obra4 .study")).to_be_focused()
                assert not errors,errors
                page.close()
            page=browser.new_page(java_script_enabled=False,viewport={"width":320,"height":900})
            page.goto(base+"fpb.html")
            expect(page.locator(".fpb-chapter")).to_have_count(8)
            expect(page.locator(".fpb-proof-controls")).to_be_hidden()
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
            page.goto(base+"index.html")
            expect(page.locator("#obra4 .study")).to_have_attribute("href","fpb.html")
            browser.close()
    finally:server.shutdown();server.server_close();worker.join()
print("FPB P3: five projects, export, 24 opening combinations, replay, reduced motion, index return, no JS")
