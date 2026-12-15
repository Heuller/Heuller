"""P2: exact matrix, timeline, cancellation, viewport, reduced motion and navigation."""
from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright, expect
import subprocess, sys, hashlib

root = Path(__file__).resolve().parents[1]
site = root / "site"
assert (site / "prisma.svg").read_bytes() == (root / "experimentos/prisma-p11/hibrido.svg").read_bytes()
print("Approved matrix identical:", hashlib.sha256((site / "prisma.svg").read_bytes()).hexdigest(), flush=True)
with TemporaryDirectory() as temp:
    out = Path(temp) / "export"
    subprocess.run([sys.executable, str(root / "tools/portable.py"), str(out)], check=True)
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(out)))
    worker = Thread(target=server.serve_forever, daemon=True)
    worker.start()
    base = f"http://127.0.0.1:{server.server_port}/"
    evidence = root / "p2-evidence"
    evidence.mkdir(exist_ok=True)
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for width in (390, 1366):
                page = browser.new_page(viewport={"width":width,"height":844}, reduced_motion="no-preference")
                page.set_default_timeout(8000)
                errors=[]
                page.on("pageerror", lambda e: errors.append(str(e)))
                page.goto(base+"prisma.html")
                expect(page.locator("#espectro-replay")).to_be_visible()
                stage=page.locator("#espectro-stage")
                expect(stage.locator(".wheel .segment")).to_have_count(48)
                page.evaluate("document.fonts.ready")
                stage.scroll_into_view_if_needed()
                still=stage.screenshot(animations="disabled")
                page.locator("#espectro-replay").press("Enter")
                page.wait_for_function("document.querySelector('#espectro-stage svg').getAnimations({subtree:true}).length>150")
                counts=stage.evaluate("el=>el.querySelector('svg').getAnimations({subtree:true}).length")
                duration=stage.evaluate("el=>Math.max(...el.querySelector('svg').getAnimations({subtree:true}).map(a=>a.effect.getComputedTiming().endTime))")
                assert duration==2980, duration
                # Deterministic samples: pause all effects before assigning their absolute times.
                stage.evaluate("el=>el.querySelector('svg').getAnimations({subtree:true}).forEach(a=>a.pause())")
                for t in (100,750,1500,2400,3000):
                    stage.evaluate("(el,t)=>el.querySelector('svg').getAnimations({subtree:true}).forEach(a=>a.currentTime=t)", t)
                    stage.screenshot(path=str(evidence/f"{width}-{t}.png"))
                # Explicit cancellation must give exactly the same static pixels.
                page.emulate_media(reduced_motion="reduce")
                expect(page.locator("#espectro-replay")).to_be_hidden()
                page.wait_for_function("!document.querySelector('#espectro-stage svg').getAnimations({subtree:true}).length")
                assert stage.screenshot(animations="disabled")==still, "reduced motion changed approved final state"
                page.emulate_media(reduced_motion="no-preference")
                expect(page.locator("#espectro-replay")).to_be_visible()
                page.locator("#espectro-replay").click()
                page.wait_for_function("document.querySelector('#espectro-stage svg').getAnimations({subtree:true}).length>150")
                page.wait_for_function("!document.querySelector('#espectro-stage svg').getAnimations({subtree:true}).length", timeout=8000)
                assert stage.screenshot(animations="disabled")==still, "final differs"
                assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                page.goto(base+"index.html#obra3")
                cover=page.locator('.cover[data-motion="espectro"]')
                page.locator("#obra3 .study").scroll_into_view_if_needed()
                if width>=900:
                    page.locator("#obra3 .study").focus()
                    expect(page.locator(".stack .current")).to_have_attribute("href","prisma.html")
                expect(cover.locator("svg .segment")).to_have_count(48)
                expect(page.locator(".project")).to_have_count(4)
                page.get_by_role("button",name="Índice",exact=True).click()
                expect(page.locator(".projects.list")).to_be_visible()
                assert cover.evaluate("el=>el.querySelector('svg').getAnimations({subtree:true}).length") == 0
                page.locator("#obra3 .study").click()
                page.wait_for_url("**/prisma.html?via=indice")
                assert page.locator(".case-footer a").first.evaluate("el=>new URL(el.href).search==='?modo=indice'")
                page.locator(".case-footer a").first.click()
                expect(page.locator(".projects.list")).to_be_visible()
                expect(page.locator("#obra3 .study")).to_be_focused()
                assert not errors, errors
                print(width,"P2 effects:", counts, "duration:",duration,"static equality, motion preference, index and return OK", flush=True)
                page.close()
            page=browser.new_page(java_script_enabled=False,viewport={"width":390,"height":844})
            page.goto(base+"prisma.html")
            expect(page.locator("#espectro-stage img")).to_be_visible()
            expect(page.locator("#espectro-replay")).to_be_hidden()
            assert page.locator("#espectro-stage img").evaluate("el=>el.complete&&el.naturalWidth>0")
            page.goto(base+"index.html")
            expect(page.locator("#obra3 .cover img")).to_have_count(1)
            page.close()
            page=browser.new_page(viewport={"width":390,"height":844})
            page.route("**/prisma.svg",lambda route: route.abort() if route.request.resource_type=="fetch" else route.continue_())
            page.goto(base+"prisma.html")
            expect(page.locator("#espectro-stage img")).to_be_visible()
            expect(page.locator("#espectro-replay")).to_be_hidden()
            assert page.locator("#espectro-stage img").evaluate("el=>el.complete&&el.naturalWidth>0")
            print("No-JS and failed SVG fetch fallbacks OK", flush=True)
            browser.close()
    finally:
        server.shutdown();server.server_close();worker.join()
