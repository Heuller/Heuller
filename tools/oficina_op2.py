from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright,expect
import json
root=Path(__file__).resolve().parents[1]
out=root/"op2-evidence";out.mkdir(exist_ok=True)
routes={"a":"oficina-arquivo.html","b":"oficina-crivo.html","c":"oficina-mesa.html"}
srv=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(root/"site")))
Thread(target=srv.serve_forever,daemon=True).start()
url=f"http://127.0.0.1:{srv.server_port}/"
rows=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,route in routes.items():
        for width in (320,390,768,1366):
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
                assert page.locator(".op-section").first.get_attribute("aria-labelledby")=={"a":"evidencia","b":"metodo","c":"autoria"}[k]
                assert page.locator("meta[name=robots]").get_attribute("content")=="noindex,nofollow"
                assert page.evaluate("document.documentElement.scrollWidth<=document.documentElement.clientWidth+1")
                assert page.evaluate("Math.abs(visualViewport.width-document.documentElement.clientWidth)<=1")
                assert page.locator("[id]").evaluate_all("els=>new Set(els.map(e=>e.id)).size===els.length")
                expect(page.locator(".op-art-svg")).to_be_visible()
                expect(page.locator(".op-replay")).to_be_hidden()
                assert not errors and not bad,(route,errors,bad)
                rows.append({"route":route,"width":width,"dark":dark,"height":page.evaluate("document.documentElement.scrollHeight")})
                if width in (390,1366):
                    page.screenshot(path=str(out/f"{k}-{width}-{dark}-fold.png"))
                    page.screenshot(path=str(out/f"{k}-{width}-{dark}-full.png"),full_page=True)
                page.locator(".op-action").click()
                expect(page.locator("#evidencia")).to_be_in_viewport()
                page.close()
        page=b.new_page(viewport={"width":390,"height":844},reduced_motion="no-preference")
        page.goto(url+route)
        page.locator(".op-art").scroll_into_view_if_needed()
        page.locator(".op-replay").click()
        page.wait_for_function("document.querySelector('.op-art').getAnimations({subtree:true}).some(a=>a.playState==='running')")
        page.emulate_media(reduced_motion="reduce")
        expect(page.locator(".op-replay")).to_be_hidden()
        page.wait_for_function("document.querySelector('.op-art').getAnimations({subtree:true}).length===0")
        page.close()
        page=b.new_page(viewport={"width":320,"height":844},java_script_enabled=False)
        page.goto(url+route)
        expect(page.locator(".op-role")).to_be_visible()
        expect(page.locator(".op-art-svg")).to_be_visible()
        page.close()
    b.close()
srv.shutdown()
(out/"geometry.json").write_text(json.dumps(rows,indent=2))
print("OP2 focal checks passed: three compositions, mobile/desktop, both themes, motion and no JS")
