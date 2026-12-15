"""P4: real interactions, qualitative decisions, export, responsive/no-JS."""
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
    assert (out/"prisma-lab.js").is_file()
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(out)))
    worker=Thread(target=server.serve_forever,daemon=True);worker.start()
    base=f"http://127.0.0.1:{server.server_port}/"
    evidence=root/"p4-evidence";evidence.mkdir(exist_ok=True)
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch()
            for width in (320,390,768,1366):
                page=browser.new_page(viewport={"width":width,"height":844},reduced_motion="reduce")
                errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
                page.goto(base+"prisma.html")
                expect(page.locator("#lab-controls")).to_be_visible()
                expect(page.locator("#atlas-controls")).to_be_visible()
                expect(page.locator("#decision-controls")).to_be_visible()
                expect(page.locator("main section")).to_have_count(10)
                for dark in (False,True):
                    if dark: page.locator(".theme").click()
                    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"),(width,dark)
                    initial=page.locator("#lab-hex").inner_text()
                    assert re.fullmatch("#[0-9A-F]{6}",initial)
                    page.locator("#lab-h").evaluate("el=>{el.value=30;el.dispatchEvent(new Event('input'))}")
                    assert page.locator("#lab-hex").inner_text()!=initial
                    page.locator("#lab-c").evaluate("el=>{el.value=.32;el.dispatchEvent(new Event('input'))}")
                    expect(page.locator("#lab-gamut")).to_contain_text("ajuste à gama")
                    page.locator("#lab-c").evaluate("el=>{el.value=0;el.dispatchEvent(new Event('input'))}")
                    neutral=page.locator("#lab-hex").inner_text()
                    assert neutral[1:3]==neutral[3:5]==neutral[5:7]
                    page.locator("#lab-context").select_option("warm")
                    assert page.locator(".lab-sample").evaluate_all("els=>getComputedStyle(els[0]).backgroundColor===getComputedStyle(els[1]).backgroundColor")
                    assert page.locator("#lab-hex").inner_text()==neutral
                    page.locator("#lab-reset").click()
                    expect(page.locator("#lab-hex")).to_have_text(initial)
                    expect(page.locator(".atlas-record:visible")).to_have_count(24)
                    page.locator("#atlas-family").select_option("verdes")
                    expect(page.locator(".atlas-record:visible")).to_have_count(4)
                    page.locator("#atlas-search").fill("salvia")
                    expect(page.locator(".atlas-record:visible")).to_have_count(1)
                    expect(page.locator("#atlas-detail-name")).to_have_text("Sálvia")
                    page.locator("#atlas-search").fill("zzzz")
                    expect(page.locator(".atlas-record:visible")).to_have_count(0)
                    expect(page.locator("#atlas-detail-name")).to_have_text("Nenhum resultado")
                    page.locator("#atlas-clear").click()
                    expect(page.locator(".atlas-record:visible")).to_have_count(24)
                    page.locator("#atlas-search").fill("D09")
                    expect(page.locator("#atlas-detail-name")).to_have_text("Floresta")
                    page.locator("#atlas-clear").click()
                    page.locator('[data-id="D24"]').click()
                    expect(page.locator("#atlas-detail-hex")).to_have_text("#EEEDDB")
                    # All nine choices have an explicit, nonempty rationale.
                    results=set()
                    for intent in ("discreto","coordenado","impacto"):
                        page.locator(f'input[value="{intent}"]').check()
                        for pattern in ("botanica","listras","blocos"):
                            page.locator(f'[data-pattern="{pattern}"]').click()
                            results.add(page.locator("#decision-summary").inner_text())
                            assert page.locator("#decision-action").inner_text()
                    assert len(results)==9
                    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"),(width,dark,"after interactions")
                    if width in (390,1366):
                        for id in ("laboratorio","atlas-interativo","decisao-interativa"):
                            page.locator("#"+id).screenshot(path=str(evidence/f"{width}-{dark}-{id}.png"))
                assert not errors,errors
                page.close()
            page=browser.new_page(java_script_enabled=False,viewport={"width":390,"height":844})
            page.goto(base+"prisma.html")
            for id in ("lab-controls","atlas-controls","decision-controls"):
                expect(page.locator("#"+id)).to_be_hidden()
            expect(page.locator(".atlas-record")).to_have_count(24)
            expect(page.locator(".decision-result")).to_be_visible()
            browser.close()
        print("P4: 4 viewports x 2 themes, gamut/neutral/context/reset, atlas search/filter/empty, 9 cases, no-JS OK",flush=True)
    finally:
        server.shutdown();server.server_close();worker.join()
