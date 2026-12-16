from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from threading import Thread
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlsplit, unquote
from io import BytesIO
from PIL import Image
from playwright.sync_api import sync_playwright, expect
import re
root=Path(__file__).resolve().parents[1]
out=root/"re43-evidence"
out.mkdir(exist_ok=True)
def rgb(s):
    return tuple(map(int,re.findall(r"[0-9]+",s)[:3]))
def luminance(c):
    v=[x/255 for x in c]
    v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]
    return .2126*v[0]+.7152*v[1]+.0722*v[2]
def contrast(a,b):
    x,y=sorted((luminance(a),luminance(b)))
    return (y+.05)/(x+.05)
with TemporaryDirectory() as d:
    run(["python", str(root/"tools/portable.py"), d], check=True)
    assert not (Path(d)/"prisma-estudio.html").exists()
    assert not (Path(d)/"prisma-arquivo.html").exists()
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=d))
    Thread(target=server.serve_forever,daemon=True).start()
    url=f"http://127.0.0.1:{server.server_port}/"
    with sync_playwright() as p:
        b=p.chromium.launch()
        for route in ["prisma.html","prisma-laboratorio.html","fpb.html"]:
            for width in [320,360,390,430,768,1366]:
                for dark in [False,True]:
                    page=b.new_page(viewport={"width":width,"height":900},reduced_motion="reduce")
                    page.add_init_script("localStorage.setItem('theme','"+("dark" if dark else "light")+"')")
                    errors=[]; http=[]
                    page.on("pageerror",lambda e:errors.append(str(e)))
                    page.on("response",lambda r:http.append((r.status,r.url)) if r.status>=400 else None)
                    assert page.goto(url+route).ok
                    page.evaluate("document.fonts.ready")
                    assert page.locator("h1").count()==1
                    assert page.evaluate("document.documentElement.scrollWidth<=document.documentElement.clientWidth+1"),(route,width,dark)
                    assert not errors and not http,(route,width,dark,errors,http)
                    assert page.locator("[id]").evaluate_all("els=>new Set(els.map(e=>e.id)).size===els.length")
                    if route=="prisma.html":
                        assert page.locator(".prisma-role").is_visible()
                        assert page.locator("#espectro-stage img").count()==1
                        assert page.locator(".prisma-specimen svg").count()==1
                        assert page.locator("#lab-controls,#atlas-controls,#decision-controls").count()==0
                        hero=page.locator(".prisma-opening")
                        colors=hero.evaluate("""el=>({bg:getComputedStyle(el).backgroundColor,pseudo:getComputedStyle(el,'::before').content,fg:[...el.querySelectorAll('h1,h1 i,.lead,.prisma-deck,.prisma-role,.r42-index,.plate-link,.case-meta dt,.case-meta dd')].map(n=>getComputedStyle(n).color)})""")
                        bg=rgb(colors["bg"])
                        expected={"prisma.html":(6,76,56)}
                        assert bg==expected[route] and colors["pseudo"]=="none",colors
                        assert page.locator("main").get_attribute("data-composition")=="b"
                        assert page.locator("main > section:first-child").get_attribute("id")=="abertura"
                        assert page.locator(".prisma-chapter").first.get_attribute("aria-labelledby")=="composicao"
                        assert page.locator(".r42-compare").count()==0
                        assert page.locator(".prisma-chapter p.prisma-index").all_text_contents()==["01 / Como a informação vira decisão","02 / O desafio","03 / O que construí","04 / Arquitetura e decisões","05 / Autoria e competências","06 / Estado e limites"]
                        for fg in colors["fg"]:
                            assert contrast(rgb(fg),bg)>=4.5,(route,dark,fg,bg)
                        im=Image.open(BytesIO(hero.screenshot())).convert("RGB")
                        for x,y in [(4,4),(im.width-5,4),(4,im.height-5)]:
                            assert im.getpixel((x,y))==bg,(route,dark,x,y,im.getpixel((x,y)),bg)
                        plate=page.locator("#prancha")
                        pbg=rgb(plate.evaluate("e=>getComputedStyle(e).backgroundColor"))
                        assert pbg==(16,56,45),pbg
                        for fg in plate.locator("h2,p,dt,dd,figcaption,a").evaluate_all("els=>els.map(e=>getComputedStyle(e).color)"):
                            assert contrast(rgb(fg),pbg)>=4.5,(route,dark,fg,pbg)
                    if route=="fpb.html":
                        hero=page.locator(".re21-visual")
                        assert hero.evaluate("e=>getComputedStyle(e,'::before').content")=="none"
                        im=Image.open(BytesIO(hero.screenshot())).convert("RGB")
                        assert im.getpixel((4,4))==(65,41,42)
                    if width in [390,1366]:
                        page.evaluate("window.scrollTo(0,0)")
                        page.screenshot(path=str(out/f"{route}-{width}-{dark}-fold.png"))
                        page.screenshot(path=str(out/f"{route}-{width}-{dark}-full.png"),full_page=True)
                    page.close()
        # Route and anchor integrity across the exported static site.
        page=b.new_page(reduced_motion="reduce")
        ids={}; links=[]
        for path in sorted(Path(d).glob("*.html")):
            assert page.goto(url+path.name).ok
            ids[path.name]=set(page.locator("[id]").evaluate_all("els=>els.map(e=>e.id)"))
            links.extend((path.name,h) for h in page.locator("a[href]").evaluate_all("els=>els.map(e=>e.getAttribute('href'))"))
        for src,href in links:
            u=urlsplit(href)
            if u.scheme or u.netloc: continue
            dest=unquote(u.path) or src
            if dest.endswith(".html"):
                assert dest in ids and (not u.fragment or unquote(u.fragment) in ids[dest]),(src,href)
        page.goto(url+"prisma-laboratorio.html")
        page.locator("#lab-h").fill("210")
        assert "210" in page.locator("#lab-h-value").inner_text()
        page.locator("#atlas-search").fill("D09")
        assert "1 de 24" in page.locator("#atlas-count").inner_text()
        page.locator("[data-pattern='blocos']").click()
        page.locator("input[name='demo-intent'][value='impacto']").check()
        assert "Impacto visual" in page.locator("#decision-title").inner_text()
        page.close()
        page=b.new_page(java_script_enabled=False,viewport={"width":320,"height":844})
        page.goto(url+"prisma.html")
        assert page.locator(".prisma-role").is_visible()
        page.locator("#laboratorio").click()
        assert page.locator("#atlas-interativo").is_visible()
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        page.close()
        page=b.new_page(viewport={"width":390,"height":900},reduced_motion="no-preference")
        page.goto(url+"prisma.html")
        page.locator("#espectro-replay").click(timeout=10000)
        page.wait_for_function("document.querySelector('#espectro-stage svg')?.getAnimations({subtree:true}).length>0")
        page.emulate_media(reduced_motion="reduce")
        expect(page.locator("#espectro-replay")).to_be_hidden()
        page.wait_for_function("document.querySelector('#espectro-stage svg').getAnimations({subtree:true}).length===0")
        page.close()
        # The preserved garment scan is a separate animation; validate it explicitly.
        for route in ["prisma.html","prisma-laboratorio.html"]:
            for width in [360,390,1366]:
                page=b.new_page(viewport={"width":width,"height":844},reduced_motion="no-preference")
                assert page.goto(url+route).ok
                page.evaluate("document.fonts.ready")
                svg=page.locator(".prisma-specimen .specimen-art")
                replay=page.locator(".prisma-specimen .spec-replay")
                expect(replay).to_be_visible()
                if route=="prisma.html":
                    page.locator("a[href='#prancha']").click()
                    assert page.evaluate("location.hash")== "#prancha"
                else:
                    svg.evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})")
                page.wait_for_function("""()=>document.querySelector('.spec-sweep').getAnimations().some(a=>a.playState==='running')""",timeout=5000)
                svg.screenshot(path=str(out/f"shirt-{route}-{width}-auto.png"))
                page.wait_for_function("""()=>!document.querySelector('.specimen-art').getAnimations({subtree:true}).some(a=>a.playState==='running'||a.pending)""",timeout=6000)
                svg.screenshot(path=str(out/f"shirt-{route}-{width}-rest.png"))
                replay.click()
                page.wait_for_function("""()=>document.querySelector('.spec-sweep').getAnimations().some(a=>a.playState==='running')""",timeout=5000)
                svg.screenshot(path=str(out/f"shirt-{route}-{width}-replay.png"))
                page.emulate_media(reduced_motion="reduce")
                expect(replay).to_be_hidden()
                page.wait_for_function("""()=>document.querySelector('.specimen-art').getAnimations({subtree:true}).length===0""")
                expect(svg).to_be_visible()
                page.close()
        b.close()
    server.shutdown()
print("RE4.3: responsive Prisma + FPB, rendered paint, anchors, lab, both animations passed")
