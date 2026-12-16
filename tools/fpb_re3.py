from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from threading import Thread
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
out=root/"re3-evidence"
out.mkdir(exist_ok=True)

from io import BytesIO
from PIL import Image

def rgb(value):
    import re
    return tuple(map(int,re.findall(r"\\d+",value)[:3]))

def contrast(a,b):
    def lum(c):
        v=[x/255 for x in c]
        v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]
        return .2126*v[0]+.7152*v[1]+.0722*v[2]
    x,y=sorted((lum(a),lum(b)))
    return (y+.05)/(x+.05)

def check_opening(page, name):
    opening=page.locator(".re21-visual")
    paint=opening.evaluate("""el => ({bg:getComputedStyle(el).backgroundColor, pseudo:getComputedStyle(el,'::before').content, colors:[...el.querySelectorAll('h1,h1 em,h1 i,.re21-kicker,.re21-kicker span,.re21-visual-label,.re2-role,.fpb-subtitle,.fpb-deck,figcaption,.fpb-meta dt,.fpb-meta dd')].map(n=>[n.tagName,getComputedStyle(n).color])})""")
    assert paint["pseudo"]=="none", paint
    assert rgb(paint["bg"])==(65,41,42), paint
    for tag,color in paint["colors"]:
        assert contrast(rgb(color),(65,41,42))>=4.5,(name,tag,color)
    image=Image.open(BytesIO(opening.screenshot())).convert("RGB")
    # Sample painted pixels well inside the full-width section, away from text/art.
    for x,y in [(4,4),(image.width-5,4),(4,image.height-5)]:
        assert image.getpixel((x,y))==(65,41,42),(name,x,y,image.getpixel((x,y)))
    if name in ("390-False","390-True","no-js"):
        image.save(out/f"paint-{name}.png")

with TemporaryDirectory() as d:
    run(["python", str(root/"tools/portable.py"), d], check=True)
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=d))
    Thread(target=server.serve_forever,daemon=True).start()
    url=f"http://127.0.0.1:{server.server_port}/"
    with sync_playwright() as p:
        b=p.chromium.launch()
        for route,key in [("fpb.html","c")]:
            for width in [320,360,390,430,768,1366]:
                for dark in [False,True]:
                    page=b.new_page(viewport={"width":width,"height":900},reduced_motion="reduce")
                    if dark: page.add_init_script("localStorage.setItem('theme','dark')")
                    errors=[]
                    page.on("pageerror",lambda e:errors.append(str(e)))
                    page.goto(url+route)
                    page.evaluate("document.fonts.ready")
                    assert page.locator("main").get_attribute("data-composition")==key
                    assert page.locator(".re2-role").is_visible()
                    assert page.locator({"a":".re21-editorial","b":".re21-dossier","c":".re21-visual"}[key]).count()==1
                    if width==390:
                        assert page.locator(".re2-section").first.get_attribute("aria-labelledby")=={"a":"pergunta","b":"autoria","c":"evidencia"}[key]
                        assert page.locator(".fpb-mount").bounding_box()["y"] > page.locator(".re2-role").bounding_box()["y"]
                        page.screenshot(path=str(out/f"{key}-first-fold-{dark}.png"))
                    assert page.locator(".fpb-method-proof svg").count()==1
                    assert page.locator(".re2-compare").count()==0
                    assert page.locator("#evidencia").is_visible()
                    assert page.locator(".re2-section .fpb-index").all_text_contents()==["01 / Evidência de processo","02 / O desafio","03 / Construção","04 / Autoria e competências","05 / Situação e desdobramentos"]
                    assert page.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth+1"), (route,width,dark)
                    assert not errors, errors
                    check_opening(page, f"{width}-{dark}")
                    if width in [390,1366]: page.screenshot(path=str(out/f"{key}-{width}-{dark}.png"),full_page=True)
                    page.close()
            page=b.new_page(java_script_enabled=False)
            page.goto(url+route)
            assert page.locator(".re2-role").is_visible()
            check_opening(page, "no-js")
            page.locator("a[href='fpb-laboratorio.html#lentes-interativas']").click()
            assert page.locator("#lentes-interativas").is_visible()
            page.close()
        page=b.new_page(viewport={"width":390,"height":900})
        page.goto(url+"fpb-laboratorio.html")
        for s in ["#lentes-interativas","#fonte-narrativa","#arquivo-temas"]:
            assert page.locator(s).is_visible()
        page.locator("#lentes-interativas button[data-lens='trabalho']").click()
        assert page.locator("[data-lens-panel='trabalho']").is_visible()
        page.locator("[data-source-choice]").last.click()
        page.locator("#fpb-query").fill("zzzzzzzz")
        assert page.locator("#fpb-empty").is_visible()
        page.close()
        b.close()
    server.shutdown()
print("RE3.1: consolidated C, rendered paper and text contrast, lab smoke passed")
