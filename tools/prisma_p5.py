"""P5: connected journeys, 11 plates, print, same matrix, no data submission."""
from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright, expect
import subprocess,sys,re
root=Path(__file__).resolve().parents[1]
assert (root/"site/prisma.svg").read_bytes()==(root/"experimentos/prisma-p11/hibrido.svg").read_bytes()
with TemporaryDirectory() as temp:
    out=Path(temp)/"export"
    subprocess.run([sys.executable,str(root/"tools/portable.py"),str(out)],check=True)
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(out)))
    worker=Thread(target=server.serve_forever,daemon=True);worker.start()
    base=f"http://127.0.0.1:{server.server_port}/"
    evidence=root/"p5-evidence";evidence.mkdir(exist_ok=True)
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch()
            for width in (320,390,768,1366):
                page=browser.new_page(viewport={"width":width,"height":844},reduced_motion="reduce")
                errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
                page.goto(base+"prisma.html")
                expect(page.locator("main section")).to_have_count(11)
                for dark in (False,True):
                    if dark: page.locator(".theme").click()
                    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"),(width,dark,"prisma")
                    page.locator(".mount .plate-link").click()
                    expect(page.locator(".print:visible")).to_have_attribute("id","espectro")
                    expect(page.locator("#espectro .byline")).to_contain_text("11 / 11")
                    expect(page.locator(".proofs a")).to_have_count(11)
                    page.evaluate("Promise.all([...document.images].map(i=>i.decode()))")
                    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"),(width,dark,"album")
                    expect(page.locator("#espectro .ink-sample")).to_be_visible()
                    assert page.locator("#espectro .ink-sample").evaluate("el=>getComputedStyle(el).getPropertyValue('--ink-1').trim()")=="#064c38"
                    page.locator(".loupe").click()
                    expect(page.locator(".lens")).to_be_visible()
                    expect(page.locator("#espectro .impression")).to_be_focused()
                    page.keyboard.press("ArrowRight")
                    page.keyboard.press("Escape")
                    expect(page.locator(".lens")).to_have_count(0)
                    page.locator(".turn button").last.click()
                    expect(page.locator(".print:visible")).to_have_attribute("id","floracao")
                    page.locator(".turn button").first.click()
                    expect(page.locator(".print:visible")).to_have_attribute("id","espectro")
                    if width in (390,1366):
                        page.screenshot(path=str(evidence/f"album-{width}-{dark}.png"))
                    page.locator("#espectro .button").click()
                    expect(page.locator(".case-footer .album-link")).to_have_attribute("href","gravuras.html#espectro")
                    page.locator("#convite a[href='servicos.html#arquitetura']").click()
                    expect(page.locator("#arquitetura")).to_have_attribute("open","")
                    page.locator("#arquitetura a[href='prisma.html#autoria']").click()
                    expect(page.locator("#autoria")).to_be_in_viewport()
                    page.locator("#convite a[href='servicos.html#ia']").click()
                    expect(page.locator("#ia")).to_have_attribute("open","")
                    page.locator("#ia a[href='prisma.html#metodo']").click()
                    expect(page.locator("#metodo")).to_be_in_viewport()
                    page.locator("#convite .button").click()
                    expect(page.locator("#area")).to_have_value("arquitetura")
                    page.goto(base+"prisma.html")
                    if width in (390,1366):
                        page.locator("#convite").screenshot(path=str(evidence/f"invite-{width}-{dark}.png"))
                for slug,next_slug in (("gabi","braghin"),("braghin","jackeline"),("jackeline","prisma"),("prisma","gabi")):
                    page.goto(base+slug+".html")
                    expect(page.locator(".next-work")).to_have_attribute("href",next_slug+".html")
                    page.locator(".next-work").click()
                    assert page.url.endswith(next_slug+".html")
                page.goto(base+"index.html?modo=indice#obra3")
                expect(page.locator(".project")).to_have_count(4)
                expect(page.locator(".projects.list")).to_be_visible()
                page.locator("#obra3 .study").click()
                page.wait_for_url("**/prisma.html?via=indice")
                page.locator(".case-footer a").first.click()
                expect(page.locator(".projects.list")).to_be_visible()
                expect(page.locator("#obra3 .study")).to_be_focused()
                assert not errors,errors
                page.close()
            page=browser.new_page(viewport={"width":1366,"height":844},reduced_motion="reduce")
            page.goto(base+"gravuras.html#espectro")
            page.evaluate("Promise.all([...document.images].map(i=>i.decode()))")
            page.emulate_media(media="print")
            expect(page.locator(".print:visible")).to_have_count(11)
            pdf=page.pdf(prefer_css_page_size=True,print_background=True)
            # Chromium emits one /Type /Page entry per printed page.
            assert len(re.findall(rb"/Type\s*/Page\b",pdf))==11
            (evidence/"album-print.pdf").write_bytes(pdf)
            page.close()
            page=browser.new_page(java_script_enabled=False,viewport={"width":390,"height":844})
            page.goto(base+"gravuras.html#espectro")
            expect(page.locator(".print:visible")).to_have_count(11)
            expect(page.locator("#espectro .button")).to_have_attribute("href","prisma.html")
            page.goto(base+"prisma.html")
            expect(page.locator(".case-footer .album-link")).to_have_attribute("href","gravuras.html#espectro")
            browser.close()
        print("P5: 4 viewports x 2 themes, 11 plates, loupe, routes, service/contact preselection, cyclic navigation, index return, 11 printed pages, no-JS OK",flush=True)
    finally:
        server.shutdown();server.server_close();worker.join()
