from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright,expect
import xml.etree.ElementTree as ET
import shutil
root=Path(__file__).resolve().parents[1]
src=root/"experimentos/fpb-p1"
ns="{http://www.w3.org/2000/svg}"
for n in "abc":
    svg=ET.parse(src/(n+".svg")).getroot()
    assert svg.attrib["viewBox"]=="0 0 800 600"
    assert not list(svg.iter(ns+"script"))
    assert svg.find(ns+"desc") is not None
with TemporaryDirectory() as t:
    out=Path(t)
    shutil.copytree(src,out/"fpb-p1")
    for n in ["gabi","braghin","jackeline","prisma"]:shutil.copy(root/"site"/(n+".svg"),out)
    shutil.copytree(root/"site/fonts",out/"fonts")
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(out)))
    thread=Thread(target=server.serve_forever,daemon=True);thread.start()
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch()
            for w in (320,390,850,1366):
                page=browser.new_page(viewport={"width":w,"height":900},color_scheme="light")
                errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
                page.goto(f"http://127.0.0.1:{server.server_port}/fpb-p1/")
                for dark in (False,True):
                    if dark:page.locator("#theme").click()
                    for n in "abc":
                        page.locator(f'[data-choice="{n}"]').first.click()
                        expect(page.locator("#scene-art")).to_have_attribute("src",n+".svg")
                        expect(page.locator("#collection-art")).to_have_attribute("src",n+".svg")
                        assert page.evaluate("Promise.all([...document.images].map(i=>i.decode())).then(()=>true)")
                        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                assert not errors,errors
                page.close()
            browser.close()
    finally:server.shutdown();server.server_close();thread.join()
print("P1: 3 SVGs, 24 combinations, selection and layout OK")
