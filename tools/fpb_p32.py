from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright,expect
import subprocess,sys
root=Path(__file__).resolve().parents[1]
assert (root/"site/fpb.svg").read_bytes()==(root/"experimentos/fpb-p23/mesa.svg").read_bytes()
evidence=root/"fpb-p32-evidence";evidence.mkdir(exist_ok=True)
with TemporaryDirectory() as t:
    out=Path(t)/"site"
    subprocess.run([sys.executable,str(root/"tools/portable.py"),str(out)],check=True)
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(out)))
    worker=Thread(target=server.serve_forever,daemon=True);worker.start()
    base=f"http://127.0.0.1:{server.server_port}/"
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch()
            for w in (320,390,768,1366):
                page=browser.new_page(viewport={"width":w,"height":900},color_scheme="light",reduced_motion="no-preference")
                errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
                page.goto(base+"fpb.html")
                expect(page.locator(".fpb-opening")).to_have_attribute("data-layout","prancha")
                expect(page.locator(".fpb-chapter")).to_have_count(8)
                expect(page.locator(".fpb-method-plate")).to_have_count(1)
                expect(page.locator("figure[data-figure=lacuna]")).to_be_visible()
                expect(page.locator(".fpb-method-controls")).to_have_count(0)
                for dark in (False,True):
                    if dark:page.locator(".theme").click()
                    for n in ("oficio","rastro","repertorio"):
                        page.locator(f"button[data-author-choice={n}]").click()
                        expect(page.locator(f".fpb-author-option[data-author={n}]")).to_be_visible()
                        expect(page.locator(".fpb-author-option:visible")).to_have_count(1)
                        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"),(w,dark,n)
                        if w in (390,1366):page.locator(".fpb-authorship").screenshot(path=str(evidence/f"{n}-{w}-{dark}.png"))
                page.locator(".fpb-method-replay").click()
                expect(page.locator(".fpb-method-proof")).to_have_attribute("data-state","playing")
                expect(page.locator(".fpb-method-proof")).to_have_attribute("data-state","still",timeout=7000)
                page.locator(".fpb-method-replay").click()
                page.emulate_media(reduced_motion="reduce")
                expect(page.locator(".fpb-method-proof")).to_have_attribute("data-state","still")
                expect(page.locator(".fpb-method-replay")).to_be_hidden()
                page.locator("button[data-author-choice=rastro]").click()
                page.reload()
                expect(page.locator(".fpb-author-option[data-author=rastro]")).to_be_visible()
                assert not errors,errors
                page.close()
            page=browser.new_page(java_script_enabled=False,viewport={"width":320,"height":900})
            page.goto(base+"fpb.html")
            expect(page.locator(".fpb-opening")).to_have_attribute("data-layout","prancha")
            expect(page.locator("figure[data-figure=lacuna]")).to_be_visible()
            expect(page.locator(".fpb-author-controls")).to_be_hidden()
            expect(page.locator(".fpb-author-option[data-author=oficio]")).to_be_visible()
            browser.close()
    finally:server.shutdown();server.server_close();worker.join()
print("P3.2: C fixed, 24 combinations, selection reload, replay, reduced motion, no JS, original matrix")
