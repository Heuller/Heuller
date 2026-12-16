from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright,expect
import subprocess,sys
root=Path(__file__).resolve().parents[1]
assert (root/"site/fpb.svg").read_bytes()==(root/"experimentos/fpb-p23/mesa.svg").read_bytes()
evidence=root/"fpb-p4-evidence";evidence.mkdir(exist_ok=True)
with TemporaryDirectory() as t:
    out=Path(t)/"site"
    subprocess.run([sys.executable,str(root/"tools/portable.py"),str(out)],check=True)
    assert (out/"fpb-lab.js").is_file()
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(out)))
    worker=Thread(target=server.serve_forever,daemon=True);worker.start()
    base=f"http://127.0.0.1:{server.server_port}/"
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch()
            for w in (320,390,768,1366):
                page=browser.new_page(viewport={"width":w,"height":900},color_scheme="light",reduced_motion="reduce")
                errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
                page.goto(base+"fpb.html")
                expect(page.locator(".fpb-chapter")).to_have_count(8)
                expect(page.locator(".fpb-author-option")).to_have_count(1)
                expect(page.locator("[data-author=oficio]")).to_be_visible()
                expect(page.locator("figure[data-figure=lacuna]")).to_be_visible()
                expect(page.locator(".fpb-opening")).to_have_attribute("data-layout","prancha")
                for dark in (False,True):
                    if dark:page.locator(".theme").click()
                    for n in ("memoria","territorio","cultura","poder","trabalho","saberes"):
                        page.locator(f"#lentes-interativas button[data-lens={n}]").click()
                        expect(page.locator(f"[data-lens-panel={n}]")).to_be_visible()
                        expect(page.locator(".fpb-lens-panel:visible")).to_have_count(1)
                    page.locator("[data-lens-panel=saberes] [data-lens-link=memoria]").click()
                    expect(page.locator("[data-lens-panel=memoria]")).to_be_visible()
                    expect(page.locator("#lentes-interativas button[data-lens=memoria]")).to_be_focused()
                    for n in ("receita","inventario","relato","estatistica"):
                        page.locator("#fpb-source-select").select_option(n)
                        expect(page.locator(f".fpb-source-panel[data-source={n}]")).to_be_visible()
                        expect(page.locator(".fpb-source-panel:visible")).to_have_count(1)
                        page.locator(f".fpb-source-panel[data-source={n}] summary").click()
                        expect(page.locator(f".fpb-source-panel[data-source={n}] details")).to_have_attribute("open","")
                    page.locator("#fpb-source-reset").click()
                    expect(page.locator("#fpb-source-select")).to_have_value("receita")
                    expect(page.locator(".fpb-topic:visible")).to_have_count(12)
                    page.locator("#fpb-lens-filter").select_option("poder")
                    expect(page.locator(".fpb-topic:visible")).to_have_count(2)
                    page.locator("#fpb-source-filter").select_option("estatistica")
                    expect(page.locator(".fpb-topic:visible")).to_have_count(1)
                    page.locator("#fpb-query").fill("inexistente")
                    expect(page.locator("#fpb-empty")).to_be_visible()
                    page.locator("#fpb-archive-reset").click()
                    expect(page.locator(".fpb-topic:visible")).to_have_count(12)
                    page.locator("#fpb-query").fill("farinha")
                    expect(page.locator(".fpb-topic:visible")).to_have_count(1)
                    page.locator("[data-topic=T02] summary").click()
                    page.locator("[data-topic=T02] [data-topic-source]").click()
                    expect(page.locator("#fpb-source-select")).to_have_value("inventario")
                    expect(page.locator("#fpb-source-select")).to_be_focused()
                    page.locator("#fpb-archive-reset").click()
                    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"),(w,dark)
                    if w in (390,1366):
                        for n in ("lentes-interativas","fonte-narrativa","arquivo-temas"):
                            page.locator("#"+n).screenshot(path=str(evidence/f"{n}-{w}-{dark}.png"))
                assert not errors,errors
                page.close()
            page=browser.new_page(java_script_enabled=False,viewport={"width":320,"height":900})
            page.goto(base+"fpb.html")
            expect(page.locator(".fpb-topic:visible")).to_have_count(12)
            expect(page.locator("[data-lens-panel=memoria]")).to_be_visible()
            expect(page.locator(".fpb-source-panel[data-source=receita]")).to_be_visible()
            expect(page.locator(".fpb-archive-controls")).to_be_hidden()
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
            browser.close()
    finally:server.shutdown();server.server_close();worker.join()
print("P4: authorship A, 3 instruments, 8 viewport/theme combinations, filter/empty/reset, related navigation, no JS, original matrix")
