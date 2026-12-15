"""P1: verify original vector matrices and the isolated review notebook."""
from pathlib import Path
from xml.etree import ElementTree as ET
from tempfile import TemporaryDirectory
from shutil import copytree
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright, expect
import subprocess, sys

root = Path(__file__).resolve().parents[1]
proof = root / "experimentos/prisma-p1"
for name in ("a", "b", "c"):
    svg = ET.parse(proof / (name + ".svg")).getroot()
    assert svg.tag == "{http://www.w3.org/2000/svg}svg"
    assert svg.attrib["viewBox"] == "0 0 800 600"
    assert not any(el.tag.endswith("script") for el in svg.iter())
assert (proof / "c.svg").read_text().count('fill="#cd9c56"') == 2
with TemporaryDirectory() as tmp:
    path = Path(tmp)
    subprocess.run([sys.executable, str(root / "tools/portable.py"), str(path / "site")], check=True)
    copytree(proof, path / "site/prisma-p1")
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(path / "site")))
    worker = Thread(target=server.serve_forever, daemon=True)
    worker.start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for width in (320, 390, 850, 1366):
                page = browser.new_page(viewport={"width": width, "height": 844}, reduced_motion="reduce", color_scheme="light")
                errors = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                page.on("response", lambda r: errors.append(r.url) if r.status >= 400 else None)
                page.goto(f"http://127.0.0.1:{server.server_port}/prisma-p1/index.html")
                expect(page.locator(".alternative")).to_have_count(3)
                expect(page.locator(".collection figure")).to_have_count(4)
                for theme in ("light", "dark"):
                    if theme == "dark":
                        page.locator("#theme").click()
                    for name in ("a", "b", "c"):
                        page.locator("#choice").select_option(name)
                        for img in page.locator(".candidate").all():
                            expect(img).to_have_attribute("src", name + ".svg")
                        assert page.evaluate("Promise.all([...document.images].map(i=>i.decode())).then(()=>true)")
                        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width, theme, name)
                assert not errors, errors
                page.close()
            browser.close()
        print("P1: XML, 24 combinations of candidate/theme/viewport, image loads, no overflow.")
    finally:
        server.shutdown()
        server.server_close()
        worker.join()
