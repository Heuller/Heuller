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
                    if width in [390,1366]: page.screenshot(path=str(out/f"{key}-{width}-{dark}.png"),full_page=True)
                    page.close()
            page=b.new_page(java_script_enabled=False)
            page.goto(url+route)
            assert page.locator(".re2-role").is_visible()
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
print("RE3: consolidated C matrix and lab smoke passed")
