from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright,expect
import json
root=Path(__file__).resolve().parents[1]
out=root/"op21-evidence";out.mkdir(exist_ok=True)
routes={"c":"oficina-mesa.html","d":"oficina-palimpsesto.html","e":"oficina-cartografia.html","f":"oficina-entrelinhas.html"}
server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(root/"site")))
Thread(target=server.serve_forever,daemon=True).start()
url=f"http://127.0.0.1:{server.server_port}/"
rows=[]
with sync_playwright() as p:
    for engine in (p.chromium,p.webkit):
        b=engine.launch()
        for k,route in routes.items():
            for width in ((320,390,1366) if engine.name=="chromium" else (390,)):
                for dark in (False,True):
                    page=b.new_page(viewport={"width":width,"height":900},reduced_motion="reduce",is_mobile=width<=390,has_touch=width<=390)
                    page.add_init_script("localStorage.setItem('theme','"+("dark" if dark else "light")+"')")
                    errors=[];bad=[]
                    page.on("pageerror",lambda e:errors.append(str(e)))
                    page.on("response",lambda r:bad.append(r.url) if r.status>=400 else None)
                    assert page.goto(url+route).ok
                    page.evaluate("document.fonts.ready")
                    assert page.locator("h1").count()==1
                    assert page.locator("main").get_attribute("data-composition")==k
                    assert page.locator("meta[name=robots]").get_attribute("content")=="noindex,nofollow"
                    assert page.evaluate("document.documentElement.scrollWidth<=document.documentElement.clientWidth+1")
                    assert page.evaluate("Math.abs(visualViewport.width-document.documentElement.clientWidth)<=1")
                    assert page.locator("[id]").evaluate_all("els=>new Set(els.map(e=>e.id)).size===els.length")
                    expect(page.locator(".op-replay")).to_be_hidden()
                    assert page.locator(".op-six a").count()==6
                    assert not errors and not bad,(route,errors,bad)
                    rows.append({"engine":engine.name,"route":route,"width":width,"dark":dark,"height":page.evaluate("document.documentElement.scrollHeight")})
                    if width==390 or (width==1366 and engine.name=="chromium"):
                        page.screenshot(path=str(out/f"{engine.name}-{k}-{width}-{dark}-fold.png"))
                        page.screenshot(path=str(out/f"{engine.name}-{k}-{width}-{dark}-full.png"),full_page=True)
                    page.locator(".op-action").click()
                    expect(page.locator("#evidencia")).to_be_in_viewport()
                    page.close()
            page=b.new_page(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,reduced_motion="no-preference")
            page.goto(url+route)
            svg=page.locator(".op-art-svg")
            svg.scroll_into_view_if_needed()
            page.wait_for_function("document.querySelector('.op-art-svg').dataset.motion==='playing'")
            page.wait_for_function("document.querySelector('.op-art-svg').dataset.motion==='rest'")
            base=svg.locator(".op-card-motion").evaluate_all("els=>els.map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})")
            page.locator(".op-replay").click()
            page.wait_for_function("document.querySelector('.op-art-svg').dataset.motion==='playing'")
            # freeze actual WAAPI animation at three deterministic positions to verify geometry, then resume.
            for t in (100,650,1250):
                svg.evaluate("(e,t)=>e.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=t})",t)
                assert svg.evaluate("""e=>{const b=e.getBoundingClientRect();return [...e.querySelectorAll('.op-card-motion')].every(c=>{const r=c.getBoundingClientRect();return r.left>=b.left-1&&r.right<=b.right+1&&r.top>=b.top-1&&r.bottom<=b.bottom+1})}"""),(k,t)
                svg.screenshot(path=str(out/f"{engine.name}-{k}-motion-{t}.png"),animations="allow")
            svg.evaluate("e=>e.getAnimations({subtree:true}).forEach(a=>a.play())")
            page.wait_for_function("document.querySelector('.op-art-svg').dataset.motion==='rest'")
            final=svg.locator(".op-card-motion").evaluate_all("els=>els.map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})")
            # Compare internal positions relative to SVG (scroll may have shifted).
            assert all(abs(a[2]-b[2])<1 and abs(a[3]-b[3])<1 for a,b in zip(base,final)),(k,base,final)
            svg.screenshot(path=str(out/f"{engine.name}-{k}-rest.png"))
            page.locator(".op-replay").click()
            page.emulate_media(reduced_motion="reduce")
            expect(page.locator(".op-replay")).to_be_hidden()
            page.wait_for_function("document.querySelector('.op-art-svg').getAnimations({subtree:true}).length===0")
            page.close()
            page=b.new_page(viewport={"width":320,"height":844},java_script_enabled=False)
            page.goto(url+route)
            expect(page.locator(".op-art-svg")).to_be_visible()
            expect(page.locator(".op-role")).to_be_visible()
            page.close()
        b.close()
server.shutdown()
(out/"geometry.json").write_text(json.dumps(rows,indent=2))
print("OP2.1 focal passed: C/D/E/F, geometry across motion, replay, reduced motion, no JS")
