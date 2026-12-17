from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright,expect
import json
root=Path(__file__).resolve().parents[1]
out=root/"op3-evidence";out.mkdir(exist_ok=True)
with TemporaryDirectory() as d:
    run(["python",str(root/"tools/portable.py"),d],check=True)
    assert (Path(d)/"oficina.html").exists()
    assert not (Path(d)/"oficina-mesa.html").exists()
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=d))
    Thread(target=server.serve_forever,daemon=True).start()
    url=f"http://127.0.0.1:{server.server_port}/"
    rows=[]
    with sync_playwright() as p:
        for engine in (p.chromium,p.webkit):
            b=engine.launch()
            for width in ((320,390,768,1366) if engine.name=="chromium" else (390,1366)):
                for dark in (False,True):
                    page=b.new_page(viewport={"width":width,"height":900},reduced_motion="reduce",is_mobile=width<=390,has_touch=width<=390)
                    page.add_init_script("localStorage.setItem('theme','"+("dark" if dark else "light")+"')")
                    errors=[];bad=[]
                    page.on("pageerror",lambda e:errors.append(str(e)))
                    page.on("response",lambda r:bad.append(r.url) if r.status>=400 else None)
                    for route in ("oficina.html","index.html?modo=indice","gravuras.html#mesa-investigacao","servicos.html#ia","sobre.html"):
                        assert page.goto(url+route).ok
                        page.evaluate("document.fonts.ready")
                        assert page.evaluate("document.documentElement.scrollWidth<=document.documentElement.clientWidth+1"),(engine.name,width,dark,route)
                        assert page.locator("h1").count()==1
                        assert "noindex" in page.locator('meta[name=robots]').get_attribute("content")
                        if route=="oficina.html":
                            assert page.locator("main").get_attribute("data-composition")=="c"
                            assert page.locator(".op-compare").count()==0
                            expect(page.locator(".op-replay")).to_be_hidden()
                            assert page.locator(".op-card-motion").count()==4
                            rows.append({"engine":engine.name,"width":width,"dark":dark,"height":page.evaluate("document.documentElement.scrollHeight")})
                            if width in (390,1366):
                                page.screenshot(path=str(out/f"{engine.name}-{width}-{dark}-fold.png"))
                                page.screenshot(path=str(out/f"{engine.name}-{width}-{dark}-full.png"),full_page=True)
                        elif route.startswith("index"):
                            assert page.locator(".projects .project").count()==6
                            expect(page.locator("#obra5 .study")).to_be_visible()
                            if width==390 and not dark:
                                page.locator("#obra5").screenshot(path=str(out/f"{engine.name}-home-card.png"))
                        elif route.startswith("gravuras"):
                            assert page.locator(".print").count()==13 and page.locator(".proofs a").count()==13
                            expect(page.locator("#mesa-investigacao")).to_be_visible()
                            if width==390 and not dark:
                                page.locator("#mesa-investigacao").screenshot(path=str(out/f"{engine.name}-album.png"))
                            page.locator(".turn button").last.click()
                            expect(page.locator("#floracao")).to_be_visible()
                        elif route.startswith("servicos"):
                            assert page.locator('#ia a[href="oficina.html#metodo"]').count()==1
                        else:
                            assert page.locator('a[href="oficina.html"]').count()>=1
                    assert not errors and not bad,(engine.name,width,dark,errors,bad)
                    page.close()
            page=b.new_page(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,reduced_motion="no-preference")
            page.goto(url+"oficina.html")
            svg=page.locator(".op-art-svg")
            svg.scroll_into_view_if_needed()
            page.wait_for_function("document.querySelector('.op-art-svg').dataset.motion==='playing'")
            page.wait_for_function("document.querySelector('.op-art-svg').dataset.motion==='rest'")
            geometry="""e=>{const r=e.getBoundingClientRect();return [...e.querySelectorAll('.op-card-motion')].map(c=>{const b=c.getBoundingClientRect();return [b.x-r.x,b.y-r.y,b.width,b.height]})}"""
            before=svg.evaluate(geometry)
            page.locator(".op-replay").click()
            page.wait_for_function("document.querySelector('.op-art-svg').dataset.motion==='playing'")
            svg.evaluate("e=>{window.__opTestAnimations=e.getAnimations({subtree:true});window.__opTestAnimations.forEach(a=>a.pause())}")
            for t in (100,650,1250):
                page.evaluate("t=>window.__opTestAnimations.forEach(a=>a.currentTime=t)",t)
                assert svg.evaluate("""e=>{const b=e.getBoundingClientRect();return [...e.querySelectorAll('.op-card-motion')].every(c=>{const r=c.getBoundingClientRect();return r.left>=b.left-1&&r.right<=b.right+1&&r.top>=b.top-1&&r.bottom<=b.bottom+1})}""")
                svg.screenshot(path=str(out/f"{engine.name}-motion-{t}.png"),animations="allow")
            page.evaluate("()=>window.__opTestAnimations.forEach(a=>a.finish())")
            page.wait_for_function("document.querySelector('.op-art-svg').dataset.motion==='rest'")
            page.locator(".op-replay").click()
            page.wait_for_function("document.querySelector('.op-art-svg').dataset.motion==='playing'")
            page.wait_for_function("document.querySelector('.op-art-svg').dataset.motion==='rest'")
            after=svg.evaluate(geometry)
            assert all(abs(x-y)<1 for a,z in zip(before,after) for x,y in zip(a,z)),(before,after)
            svg.screenshot(path=str(out/f"{engine.name}-motion-rest.png"))
            page.locator(".op-replay").click()
            page.locator(".op-replay").click()
            page.emulate_media(reduced_motion="reduce")
            expect(page.locator(".op-replay")).to_be_hidden()
            page.wait_for_function("document.querySelector('.op-art-svg').getAnimations({subtree:true}).length===0")
            page.close()
            page=b.new_page(viewport={"width":320,"height":844},java_script_enabled=False)
            page.goto(url+"oficina.html")
            expect(page.locator(".op-art-svg")).to_be_visible()
            expect(page.locator(".op-role")).to_be_visible()
            page.locator(".op-album-link").click()
            expect(page.locator("#mesa-investigacao")).to_be_visible()
            page.close()
            b.close()
    server.shutdown()
(out/"geometry.json").write_text(json.dumps(rows,indent=2))
print("OP3 focal: canonical Mesa, natural motion and frozen frames, home, album, services, about passed")
