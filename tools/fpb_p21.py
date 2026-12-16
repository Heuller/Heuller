from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright,expect
from PIL import Image,ImageChops
import shutil,io,json
root=Path(__file__).resolve().parents[1]
src=root/"experimentos/fpb-p21"
assert (src/"trama.svg").read_bytes()==(root/"experimentos/fpb-p1/a.svg").read_bytes()
evidence=root/"fpb-p21-evidence";evidence.mkdir(exist_ok=True)
results=[]
with TemporaryDirectory() as t:
    out=Path(t);shutil.copytree(src,out/"fpb-p21");shutil.copytree(root/"site/fonts",out/"fonts")
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(out)))
    thread=Thread(target=server.serve_forever,daemon=True);thread.start()
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch()
            for w in (320,390,850,1366):
                page=browser.new_page(viewport={"width":w,"height":900},color_scheme="light",reduced_motion="no-preference",device_scale_factor=1)
                page.set_default_timeout(12000)
                errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
                page.goto(f"http://127.0.0.1:{server.server_port}/fpb-p21/")
                stage=page.locator("#large-stage")
                for dark in (False,True):
                    if dark:page.locator("#theme").click()
                    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                    for name in ("costura","dobradura","constelacao"):
                        page.locator("#motion-choice").select_option(name)
                        # Match the replay's center positioning before capturing.
                        stage.evaluate("el=>el.scrollIntoView({block:'center',behavior:'instant'})")
                        page.evaluate("document.fonts.ready")
                        stage.locator("img").evaluate("el=>el.decode()")
                        page.evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
                        still=stage.screenshot()
                        original=stage.locator("img").evaluate("el=>[el.outerHTML,getComputedStyle(el).opacity,getComputedStyle(el).visibility]")
                        page.locator('[data-play="selected"]').evaluate("el=>el.click()")
                        expect(stage).to_have_attribute("data-state","playing")
                        assert stage.locator("svg").count()==1
                        assert stage.evaluate("el=>el.getAnimations({subtree:true}).length>10")
                        stage.evaluate("el=>el.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=1000})")
                        middle=stage.screenshot()
                        assert middle!=still,(w,dark,name,"no visible motion")
                        if w==1366 and not dark:
                            for ms in (400,1000,1900,2800):
                                stage.evaluate("(el,ms)=>el.getAnimations({subtree:true}).forEach(a=>a.currentTime=ms)",ms)
                                stage.screenshot(path=str(evidence/f"{name}-{ms}.png"))
                        # Resume from the same time in each test.
                        stage.evaluate("el=>el.getAnimations({subtree:true}).forEach(a=>{a.currentTime=1000;a.play()})")
                        expect(stage).to_have_attribute("data-state","still",timeout=10000)
                        assert stage.locator("svg").count()==0
                        assert stage.locator("img").evaluate("el=>[el.outerHTML,getComputedStyle(el).opacity,getComputedStyle(el).visibility]")==original
                        page.evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
                        after=stage.screenshot()
                        x=Image.open(io.BytesIO(still)).convert("RGB");y=Image.open(io.BytesIO(after)).convert("RGB")
                        assert x.size==y.size
                        diff=ImageChops.difference(x,y)
                        different=sum(1 for px in diff.getdata() if any(px))
                        peak=max(v[1] for v in diff.getextrema())
                        results.append({"width":w,"dark":dark,"motion":name,"different":different,"pixels":x.width*x.height,"peak":peak})
                        if different:
                            prefix=f"{w}-{dark}-{name}"
                            x.save(evidence/(prefix+"-before.png"));y.save(evidence/(prefix+"-after.png"));diff.save(evidence/(prefix+"-diff.png"))
                        print(results[-1],flush=True)
                        # Exact equality remains a separately recorded metric; any difference
                        # is flagged for review, never described as exact equality.
                    print(w,dark,"three motion runs and original image restoration OK",flush=True)
                page.locator('[data-play="selected"]').evaluate("el=>el.click()")
                expect(stage).to_have_attribute("data-state","playing")
                page.emulate_media(reduced_motion="reduce")
                expect(stage).to_have_attribute("data-state","still")
                expect(page.locator('[data-play="selected"]')).to_be_disabled()
                assert stage.locator("svg").count()==0
                assert not errors,errors
                page.close()
            page=browser.new_page(viewport={"width":1366,"height":900})
            page.goto(f"http://127.0.0.1:{server.server_port}/fpb-p21/")
            page.locator("#compare-all").click()
            expect(page.locator(".candidate .motion-stage[data-state=playing]")).to_have_count(3)
            assert page.evaluate("(()=>{const ids=[...document.querySelectorAll('svg [id]')].map(x=>x.id);return new Set(ids).size===ids.length})()")
            expect(page.locator(".candidate .motion-stage[data-state=still]")).to_have_count(3,timeout=10000)
            page.close()
            page=browser.new_page(java_script_enabled=False,viewport={"width":390,"height":900})
            page.goto(f"http://127.0.0.1:{server.server_port}/fpb-p21/")
            expect(page.locator(".motion-stage img")).to_have_count(4)
            expect(page.locator(".motion-controls")).to_be_hidden()
            assert page.locator("#large-stage img").evaluate("el=>el.complete&&el.naturalWidth>0")
            browser.close()
        assert len(results)==24
        assert not any(r["different"] for r in results), "Pixel equality differences; inspect evidence and do not claim exact equality"
    finally:
        (evidence/"pixel-results.json").write_text(json.dumps(results,indent=2))
        server.shutdown();server.server_close();thread.join()
print("P2.1: 24 combinations, visible motion, exact rest, reduced motion, simultaneous IDs, no JS OK")
