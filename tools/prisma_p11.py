"""P1.1: XML, review interaction, layout and image loading."""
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
proof = root / "experimentos/prisma-p11"
for name, cls, count in (("hibrido", "segment", 48), ("cartaz", "sample", 36)):
    svg = ET.parse(proof / (name + ".svg")).getroot()
    assert svg.tag == "{http://www.w3.org/2000/svg}svg"
    assert svg.attrib["viewBox"] == "0 0 800 600"
    assert not any(el.tag.endswith("script") for el in svg.iter())
    assert sum(el.get("class") == cls for el in svg.iter()) == count
with TemporaryDirectory() as tmp:
    path = Path(tmp)
    subprocess.run([sys.executable, str(root / "tools/portable.py"), str(path / "site")], check=True)
    for dirname in ("prisma-p1", "prisma-p11"):
        copytree(root / "experimentos" / dirname, path / "site" / dirname)
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(path / "site")))
    worker = Thread(target=server.serve_forever, daemon=True)
    worker.start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            for width in (320, 390, 800, 1366):
                page = browser.new_page(viewport={"width": width, "height": 844}, reduced_motion="reduce", color_scheme="light")
                errors = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                page.on("response", lambda r: errors.append(r.url) if r.status >= 400 else None)
                page.goto(f"http://127.0.0.1:{server.server_port}/prisma-p11/index.html")
                expect(page.locator(".candidate")).to_have_count(2)
                expect(page.locator(".collection figure")).to_have_count(4)
                for theme in ("light", "dark"):
                    if theme == "dark":
                        page.locator("#theme").click()
                    for name in ("hibrido", "cartaz"):
                        page.locator(f'[data-choice="{name}"]').click()
                        expect(page.locator("#collection-art")).to_have_attribute("src", name + ".svg")
                        assert page.evaluate("Promise.all([...document.images].map(i=>i.decode())).then(()=>true)")
                        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width, theme, name)
                assert not errors, errors
                page.close()
            browser.close()
        print("P1.1: XML, segment counts, 16 combinations of viewport/theme/choice, all images, no overflow.")
    finally:
        server.shutdown()
        server.server_close()
        worker.join()
