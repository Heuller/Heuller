from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright, expect
import subprocess,sys
root=Path(__file__).resolve().parents[1]
with TemporaryDirectory() as temp:
    out=Path(temp)/"export"
    subprocess.run([sys.executable,str(root/"tools/portable.py"),str(out)],check=True)
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(out)))
    worker=Thread(target=server.serve_forever,daemon=True);worker.start()
    base=f"http://127.0.0.1:{server.server_port}/"
    evidence=root/"p31-evidence";evidence.mkdir(exist_ok=True)
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch()
            for width in (320,390,1366):
                page=browser.new_page(viewport={"width":width,"height":844},reduced_motion="reduce")
                errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
                page.goto(base+"prisma.html")
                fig=page.locator(".prisma-specimen");svg=fig.locator("svg")
                expect(fig.locator(".spec-call")).to_have_count(4)
                expect(fig.locator(".spec-legend > div")).to_have_count(4)
                expect(fig.locator(".spec-replay")).to_be_hidden()
                svg.scroll_into_view_if_needed()
                static=svg.evaluate("el=>el.outerHTML")
                assert svg.evaluate("el=>el.getAnimations({subtree:true}).length")==0
                assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                page.screenshot(path=str(evidence/f"{width}-static.png"))
                page.emulate_media(reduced_motion="no-preference")
                expect(fig.locator(".spec-replay")).to_be_visible()
                # Dispatch the replay while keeping the plate in the viewport.
                fig.locator(".spec-replay").evaluate("el=>el.click()")
                page.wait_for_function("document.querySelector('.specimen-art').getAnimations({subtree:true}).length>0")
                duration=svg.evaluate("el=>Math.max(...el.getAnimations({subtree:true}).map(a=>a.effect.getComputedTiming().endTime))")
                assert duration==2410,duration
                svg.evaluate("el=>el.getAnimations({subtree:true}).forEach(a=>a.pause())")
                for t in (400,1200,2100,2500):
                    svg.evaluate("(el,t)=>el.getAnimations({subtree:true}).forEach(a=>a.currentTime=t)",t)
                    svg.screenshot(path=str(evidence/f"{width}-{t}.png"))
                page.emulate_media(reduced_motion="reduce")
                expect(fig.locator(".spec-replay")).to_be_hidden()
                assert svg.evaluate("el=>el.getAnimations({subtree:true}).length")==0
                assert svg.evaluate("el=>el.outerHTML")==static
                assert svg.locator(".spec-sweep").evaluate("el=>getComputedStyle(el).opacity")=="0"
                assert not errors,errors
                page.close()
            page=browser.new_page(java_script_enabled=False,viewport={"width":390,"height":844})
            page.goto(base+"prisma.html")
            expect(page.locator(".specimen-art")).to_be_visible()
            expect(page.locator(".spec-replay")).to_be_hidden()
            browser.close()
        print("P3.1: 3 widths, four annotations, 2410 ms, frames, cancellation, static DOM and no-JS fallback OK")
    finally:
        server.shutdown();server.server_close();worker.join()
