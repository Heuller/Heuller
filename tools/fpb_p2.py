from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright,expect
import shutil,hashlib
root=Path(__file__).resolve().parents[1]
src=root/"experimentos/fpb-p2"
assert (src/"trama.svg").read_bytes()==(root/"experimentos/fpb-p1/a.svg").read_bytes()
print("Matrix SHA256",hashlib.sha256((src/"trama.svg").read_bytes()).hexdigest(),flush=True)
evidence=root/"fpb-p2-evidence";evidence.mkdir(exist_ok=True)
with TemporaryDirectory() as t:
    out=Path(t);shutil.copytree(src,out/"fpb-p2");shutil.copytree(root/"site/fonts",out/"fonts")
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(out)))
    thread=Thread(target=server.serve_forever,daemon=True);thread.start()
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch()
            for w in (320,390,850,1366):
                page=browser.new_page(viewport={"width":w,"height":900},color_scheme="light",reduced_motion="no-preference")
                page.set_default_timeout(12000)
                errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
                page.goto(f"http://127.0.0.1:{server.server_port}/fpb-p2/")
                stage=page.locator("#large-stage")
                for dark in (False,True):
                    if dark:page.locator("#theme").click()
                    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                    for name in ("conexao","encaixe","viva"):
                        page.locator("#motion-choice").select_option(name)
                        stage.scroll_into_view_if_needed()
                        page.evaluate("document.fonts.ready")
                        still=stage.screenshot()
                        page.locator('[data-play="selected"]').click()
                        expect(stage).to_have_attribute("data-state","playing")
                        assert stage.locator("svg").count()==1
                        assert stage.evaluate("el=>el.getAnimations({subtree:true}).length>10")
                        if w==1366 and not dark:
                            for ms in (500,1400,2300):
                                stage.evaluate("(el,ms)=>el.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=ms})",ms)
                                stage.screenshot(path=str(evidence/f"{name}-{ms}.png"))
                            stage.evaluate("el=>el.getAnimations({subtree:true}).forEach(a=>a.play())")
                        expect(stage).to_have_attribute("data-state","still",timeout=10000)
                        assert stage.locator("svg").count()==0
                        assert stage.screenshot()==still,(w,dark,name,"rest")
                    print(w,dark,"all three motions and canonical rest OK",flush=True)
                page.locator('[data-play="selected"]').click()
                expect(stage).to_have_attribute("data-state","playing")
                page.emulate_media(reduced_motion="reduce")
                expect(stage).to_have_attribute("data-state","still")
                expect(page.locator('[data-play="selected"]')).to_be_disabled()
                assert stage.locator("svg").count()==0
                assert not errors,errors
                page.close()
            page=browser.new_page(viewport={"width":1366,"height":900})
            page.goto(f"http://127.0.0.1:{server.server_port}/fpb-p2/")
            page.locator("#compare-all").click()
            expect(page.locator(".candidate .motion-stage[data-state=playing]")).to_have_count(3)
            assert page.evaluate("(()=>{const ids=[...document.querySelectorAll('svg [id]')].map(x=>x.id);return new Set(ids).size===ids.length})()")
            expect(page.locator(".candidate .motion-stage[data-state=still]")).to_have_count(3,timeout=10000)
            page.close()
            page=browser.new_page(java_script_enabled=False,viewport={"width":390,"height":900})
            page.goto(f"http://127.0.0.1:{server.server_port}/fpb-p2/")
            expect(page.locator(".motion-stage img")).to_have_count(4)
            expect(page.locator(".motion-controls")).to_be_hidden()
            assert page.locator("#large-stage img").evaluate("el=>el.complete&&el.naturalWidth>0")
            browser.close()
    finally:server.shutdown();server.server_close();thread.join()
print("P2: 24 motion/layout/theme combinations, canonical rest, reduced motion, simultaneous unique IDs, no JS OK")
