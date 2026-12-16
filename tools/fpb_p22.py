from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright,expect
from PIL import Image,ImageChops
import xml.etree.ElementTree as ET
import shutil,io,json
root=Path(__file__).resolve().parents[1];src=root/"experimentos/fpb-p22"
names=("sedimento","vestigio","partilha")
for n in names:
    svg=ET.parse(src/(n+".svg")).getroot()
    assert svg.attrib["viewBox"]=="0 0 800 600"
    assert svg.find("{http://www.w3.org/2000/svg}desc") is not None
evidence=root/"fpb-p22-evidence";evidence.mkdir(exist_ok=True)
results=[]
with TemporaryDirectory() as t:
    out=Path(t);shutil.copytree(src,out/"fpb-p22");shutil.copytree(root/"site/fonts",out/"fonts")
    for n in ("gabi","braghin","jackeline","prisma"):shutil.copy(root/"site"/(n+".svg"),out)
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(out)))
    thread=Thread(target=server.serve_forever,daemon=True);thread.start()
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch()
            for w in (320,390,850,1366):
                page=browser.new_page(viewport={"width":w,"height":900},color_scheme="light",reduced_motion="no-preference",device_scale_factor=1)
                page.set_default_timeout(12000)
                errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
                page.goto(f"http://127.0.0.1:{server.server_port}/fpb-p22/")
                stage=page.locator("#large-stage")
                for dark in (False,True):
                    if dark:page.locator("#theme").click()
                    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                    for n in names:
                        page.locator("#motion-choice").select_option(n)
                        for id in ("scene-art","collection-art"):expect(page.locator("#"+id)).to_have_attribute("src",n+".svg")
                        stage.evaluate("el=>el.scrollIntoView({block:'center',behavior:'instant'})")
                        page.evaluate("document.fonts.ready")
                        stage.locator("img").evaluate("el=>el.decode()")
                        page.evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
                        still=stage.screenshot()
                        original=stage.locator("img").evaluate("el=>[el.outerHTML,getComputedStyle(el).opacity,getComputedStyle(el).visibility]")
                        page.locator('[data-play="selected"]').evaluate("el=>el.click()")
                        expect(stage).to_have_attribute("data-state","playing")
                        assert stage.locator("svg").count()==1
                        assert stage.evaluate("el=>el.getAnimations({subtree:true}).length>=5")
                        stage.evaluate("el=>el.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=1000})")
                        assert stage.screenshot()!=still
                        if w==1366 and not dark:
                            for ms in (450,1250,2200,3000):
                                stage.evaluate("(el,ms)=>el.getAnimations({subtree:true}).forEach(a=>a.currentTime=ms)",ms)
                                stage.screenshot(path=str(evidence/f"{n}-{ms}.png"))
                            (evidence/f"{n}-still.png").write_bytes(still)
                        stage.evaluate("el=>el.getAnimations({subtree:true}).forEach(a=>{a.currentTime=1000;a.play()})")
                        expect(stage).to_have_attribute("data-state","still",timeout=10000)
                        assert stage.locator("svg").count()==0
                        assert stage.locator("img").evaluate("el=>[el.outerHTML,getComputedStyle(el).opacity,getComputedStyle(el).visibility]")==original
                        page.evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
                        after=stage.screenshot()
                        x=Image.open(io.BytesIO(still)).convert("RGB");y=Image.open(io.BytesIO(after)).convert("RGB")
                        assert x.size==y.size
                        diff=ImageChops.difference(x,y)
                        count=sum(1 for px in diff.getdata() if any(px))
                        results.append({"width":w,"dark":dark,"art":n,"different":count,"pixels":x.width*x.height})
                        if count:diff.save(evidence/f"{w}-{dark}-{n}-diff.png")
                        print(results[-1],flush=True)
                page.locator('[data-play="selected"]').evaluate("el=>el.click()")
                expect(stage).to_have_attribute("data-state","playing")
                page.emulate_media(reduced_motion="reduce")
                expect(stage).to_have_attribute("data-state","still")
                expect(page.locator('[data-play="selected"]')).to_be_disabled()
                # Reduced motion must not disable choosing a static plate.
                page.locator("#motion-choice").select_option("vestigio")
                expect(stage.locator("img")).to_have_attribute("src","vestigio.svg")
                assert not errors,errors
                page.close()
            page=browser.new_page(viewport={"width":1366,"height":900})
            page.goto(f"http://127.0.0.1:{server.server_port}/fpb-p22/")
            page.locator("#compare-all").click()
            expect(page.locator(".candidate .motion-stage[data-state=playing]")).to_have_count(3)
            assert page.evaluate("(()=>{const ids=[...document.querySelectorAll('svg [id]')].map(x=>x.id);return new Set(ids).size===ids.length})()")
            expect(page.locator(".candidate .motion-stage[data-state=still]")).to_have_count(3,timeout=10000)
            page.close()
            page=browser.new_page(java_script_enabled=False,viewport={"width":390,"height":900})
            page.goto(f"http://127.0.0.1:{server.server_port}/fpb-p22/")
            expect(page.locator(".motion-stage img")).to_have_count(4)
            expect(page.locator(".motion-controls")).to_be_hidden()
            assert page.locator("#large-stage img").evaluate("el=>el.complete&&el.naturalWidth>0")
            browser.close()
        assert len(results)==24
        assert not any(r["different"] for r in results),"Pixel equality divergence: inspect"
    finally:
        (evidence/"results.json").write_text(json.dumps(results,indent=2))
        server.shutdown();server.server_close();thread.join()
print("P2.2: three matrices, 24 combinations, exact rest, reduced motion, comparison, no-JS OK")
