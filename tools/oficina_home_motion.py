from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright, expect

root=Path(__file__).resolve().parents[1]
out=root/"op31-evidence";out.mkdir(exist_ok=True)
with TemporaryDirectory() as d:
    run(["python",str(root/"tools/portable.py"),d],check=True)
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=d))
    Thread(target=server.serve_forever,daemon=True).start()
    url=f"http://127.0.0.1:{server.server_port}/"
    selector='a.cover[data-motion="mesa-investigacao"]'
    with sync_playwright() as p:
        for engine in (p.chromium,p.webkit):
            b=engine.launch()
            for width in (390,1366):
                page=b.new_page(viewport={"width":width,"height":844 if width==390 else 900},is_mobile=width==390,has_touch=width==390,reduced_motion="no-preference")
                errors=[]
                page.on("pageerror",lambda e:errors.append(str(e)))
                page.goto(url+"index.html")
                page.evaluate("document.fonts.ready")
                cover=page.locator(selector)
                expect(cover.locator("svg .op-card-motion")).to_have_count(4)
                # First leave the projects, then approach the final project in exhibition mode.
                page.evaluate("window.scrollTo(0,0)")
                page.wait_for_timeout(150)
                page.locator("#obra5 .story").scroll_into_view_if_needed()
                if width==390: cover.scroll_into_view_if_needed()
                else: page.locator("#obra5").evaluate("el=>el.scrollIntoView({block:'center',behavior:'instant'})")
                page.wait_for_function("""s=>{let e=document.querySelector(s);return e.getAnimations({subtree:true}).filter(a=>a.playState==='running').length>=6}""",arg=selector)
                if width==1366: expect(cover).to_have_class(__import__("re").compile("current"))
                # Verify real computed movement, not just animation objects.
                assert cover.evaluate("""e=>e.querySelectorAll('.op-card-motion').length===4 && [...e.querySelectorAll('.op-card-motion')].some(c=>Number(getComputedStyle(c).opacity)<.95)""")
                cover.screenshot(path=str(out/f"{engine.name}-{width}-motion.png"),animations="allow")
                page.wait_for_function("s=>!document.querySelector(s).getAnimations({subtree:true}).some(a=>a.playState==='running'||a.playState==='pending')",arg=selector)
                assert cover.evaluate("""e=>[...e.querySelectorAll('.op-card-motion')].every(c=>Number(getComputedStyle(c).opacity)===1)""")
                cover.screenshot(path=str(out/f"{engine.name}-{width}-rest.png"))
                # Re-enter the viewport: a second natural play, without hovering or direct play() calls.
                page.evaluate("window.scrollTo(0,0)")
                page.wait_for_function("s=>!document.querySelector(s).classList.contains('playing')",arg=selector)
                page.locator("#obra5").evaluate("el=>el.scrollIntoView({block:'center',behavior:'instant'})")
                if width==390: cover.scroll_into_view_if_needed()
                page.wait_for_function("s=>document.querySelector(s).getAnimations({subtree:true}).filter(a=>a.playState==='running').length>=6",arg=selector)
                page.emulate_media(reduced_motion="reduce")
                page.wait_for_function("s=>document.querySelector(s).getAnimations({subtree:true}).length===0",arg=selector)
                assert not errors,errors
                page.goto(url+"index.html?modo=indice")
                expect(page.locator(".projects")).to_have_class(__import__("re").compile("list"))
                page.emulate_media(reduced_motion="no-preference")
                cover.scroll_into_view_if_needed()
                page.wait_for_timeout(300)
                assert cover.evaluate("e=>e.getAnimations({subtree:true}).length===0")
                assert not errors,errors
                page.close()
            page=b.new_page(viewport={"width":390,"height":844},java_script_enabled=False)
            page.goto(url+"index.html")
            expect(page.locator(selector+" img")).to_be_visible()
            page.close()
            b.close()
    server.shutdown()
print("OP3.1 home motion passed: Chromium/WebKit, mobile/desktop, natural entry, replay, reduced motion, index, no JS")
