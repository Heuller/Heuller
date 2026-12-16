from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from threading import Thread
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright, expect
import json
root=Path(__file__).resolve().parents[1]
out=root/"re5-evidence"
out.mkdir(exist_ok=True)
rows=[]
with TemporaryDirectory() as d:
    run(["python",str(root/"tools/portable.py"),d],check=True)
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=d))
    Thread(target=server.serve_forever,daemon=True).start()
    url=f"http://127.0.0.1:{server.server_port}/"
    with sync_playwright() as pw:
        b=pw.chromium.launch()
        for route in ["index.html","servicos.html","sobre.html","gravuras.html","contato.html","prisma.html","fpb.html"]:
            for width in [320,390,768,1366]:
                for dark in [False,True]:
                    page=b.new_page(viewport={"width":width,"height":900},reduced_motion="reduce")
                    page.add_init_script("localStorage.setItem('theme','"+("dark" if dark else "light")+"')")
                    errors=[]; http=[]
                    page.on("pageerror",lambda e:errors.append(str(e)))
                    page.on("response",lambda r:http.append((r.status,r.url)) if r.status>=400 else None)
                    assert page.goto(url+route).ok
                    page.evaluate("document.fonts.ready")
                    assert page.evaluate("document.documentElement.scrollWidth<=document.documentElement.clientWidth+1"),(route,width,dark)
                    if route=="gravuras.html":
                        assert page.locator(".print").count()==12
                        assert page.locator(".proofs a").count()==12
                        page.locator(".proofs a[href='#partilha']").click()
                        expect(page.locator("#partilha")).to_be_visible()
                        expect(page.locator("#partilha a[href='fpb.html']")).to_be_visible()
                        page.locator(".turn button").last.click()
                        expect(page.locator("#floracao")).to_be_visible()
                        page.locator(".turn button").first.click()
                        expect(page.locator("#partilha")).to_be_visible()
                    assert not errors and not http,(route,width,dark,errors,http)
                    rows.append({"route":route,"width":width,"dark":dark,"height":page.evaluate("document.documentElement.scrollHeight")})
                    if width in [390,1366]:
                        page.evaluate("window.scrollTo(0,0)")
                        page.screenshot(path=str(out/f"{route}-{width}-{dark}-full.png"),full_page=True)
                    page.close()
        page=b.new_page(viewport={"width":390,"height":900},reduced_motion="reduce")
        page.goto(url+"fpb.html")
        page.locator("a[href='gravuras.html#partilha']").click()
        expect(page.locator("#partilha")).to_be_visible()
        page.locator("#partilha a[href='fpb.html']").click()
        expect(page.locator("h1")).to_contain_text("Formação")
        page.close()
        page=b.new_page(java_script_enabled=False,viewport={"width":390,"height":900})
        page.goto(url+"gravuras.html#partilha")
        expect(page.locator("#partilha")).to_be_visible()
        page.close()
        b.close()
    server.shutdown()
(out/"geometry.json").write_text(json.dumps(rows,indent=2))
for route,limit in [("prisma.html",7978),("fpb.html",5540)]:
    row=next(x for x in rows if x["route"]==route and x["width"]==390 and not x["dark"])
    assert row["height"]<limit,(route,row)
print("RE5: navigation, twelve prints, no-JS and compact authorial cases passed")
