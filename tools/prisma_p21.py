"""P2.1: compare both real motion mechanisms; verify cancellation and static styles."""
from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright, expect
import subprocess, sys
root=Path(__file__).resolve().parents[1]
assert (root/"site/prisma.svg").read_bytes()==(root/"experimentos/prisma-p11/hibrido.svg").read_bytes()
with TemporaryDirectory() as temp:
    out=Path(temp)/"export"
    subprocess.run([sys.executable,str(root/"tools/portable.py"),str(out)],check=True)
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(out)))
    worker=Thread(target=server.serve_forever,daemon=True);worker.start()
    base=f"http://127.0.0.1:{server.server_port}/"
    evidence=root/"p21-evidence";evidence.mkdir(exist_ok=True)
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch()
            for width in (390,1366):
                page=browser.new_page(viewport={"width":width,"height":844},reduced_motion="no-preference")
                page.set_default_timeout(8000)
                errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
                page.goto(base+"prisma.html")
                expect(page.locator("#espectro-replay")).to_be_visible()
                stage=page.locator("#espectro-stage svg")
                expect(stage.locator(".wheel .segment")).to_have_count(48)
                page.evaluate("document.fonts.ready")
                snapshot="el=>[el.outerHTML,...[...el.querySelectorAll('*')].map(n=>{let s=getComputedStyle(n);return [s.transform,s.opacity,s.strokeDasharray,s.strokeDashoffset,s.transformOrigin,s.transformBox]})]"
                still=stage.evaluate(snapshot)
                for name,button,count,duration in (("gyro","#espectro-replay",20,3149),("radial","#espectro-radial",150,2980)):
                    page.locator(button).click()
                    page.wait_for_function("document.querySelector('#espectro-stage svg').getAnimations({subtree:true}).length > "+str(count))
                    total=stage.evaluate("el=>Math.max(...el.getAnimations({subtree:true}).map(a=>a.effect.getComputedTiming().endTime))")
                    assert total==duration,(name,total)
                    stage.evaluate("el=>el.getAnimations({subtree:true}).forEach(a=>a.pause())")
                    for t in (400,1200,2200,duration+50):
                        stage.evaluate("(el,t)=>el.getAnimations({subtree:true}).forEach(a=>a.currentTime=t)",t)
                        stage.screenshot(path=str(evidence/f"{width}-{name}-{t}.png"))
                    page.emulate_media(reduced_motion="reduce")
                    expect(page.locator(button)).to_be_hidden()
                    page.wait_for_function("!document.querySelector('#espectro-stage svg').getAnimations({subtree:true}).length")
                    assert stage.evaluate(snapshot)==still,(name,"computed styles or DOM differ")
                    page.emulate_media(reduced_motion="no-preference")
                    expect(page.locator(button)).to_be_visible()
                    page.locator(button).click()
                    page.wait_for_function("document.querySelector('#espectro-stage svg').getAnimations({subtree:true}).length > "+str(count))
                    page.wait_for_function("!document.querySelector('#espectro-stage svg').getAnimations({subtree:true}).length")
                    assert stage.evaluate(snapshot)==still,(name,"end state differs")
                assert not errors,errors
                print(width,"both timelines, cancellation and static styles OK",flush=True)
                page.close()
            page=browser.new_page(java_script_enabled=False,viewport={"width":390,"height":844})
            page.goto(base+"prisma.html")
            expect(page.locator("#espectro-stage img")).to_be_visible()
            expect(page.locator("#espectro-replay")).to_be_hidden()
            expect(page.locator("#espectro-radial")).to_be_hidden()
            browser.close()
    finally:
        server.shutdown();server.server_close();worker.join()
