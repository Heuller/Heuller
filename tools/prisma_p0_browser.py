"""Real browser checks on the simple export. Temporary fixtures never enter deployment."""
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import shutil, subprocess, sys
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
base_sha = "13416abb929bfec40fa4fa0f0f98a61fbbd34dd6"

@contextmanager
def serve(path):
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(path)))
    worker = Thread(target=server.serve_forever, daemon=True)
    worker.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}/"
    finally:
        server.shutdown()
        server.server_close()
        worker.join()

with TemporaryDirectory() as tmp:
    tmp = Path(tmp)
    before = tmp / "before"
    after = tmp / "after"
    archive = tmp / "base.tar"
    with archive.open("wb") as handle:
        subprocess.run(["git", "archive", base_sha, "site", "tools", "CAPTURES.json", "ASSETS.sha256"], cwd=root, stdout=handle, check=True)
    import tarfile
    with tarfile.open(archive) as tar:
        tar.extractall(tmp / "base", filter="data")
    subprocess.run([sys.executable, str(tmp / "base/tools/portable.py"), str(before)], check=True)
    subprocess.run([sys.executable, str(root / "tools/portable.py"), str(after)], check=True)
    with serve(before) as first, serve(after) as second, sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width in (390, 1366):
            for color in ("light", "dark"):
                pages = [browser.new_page(viewport={"width": width, "height": 844}, reduced_motion="reduce") for _ in range(2)]
                for page, url in zip(pages, (first, second)):
                    page.goto(url)
                    page.evaluate("(theme) => localStorage.setItem('theme', theme)", color)
                for slug in ("gabi", "braghin"):
                    images = []
                    for page, url in zip(pages, (first, second)):
                        page.set_default_timeout(8000)
                        page.goto(url + slug + ".html")
                        page.evaluate("document.fonts.ready")
                        page.evaluate("Promise.race([Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode().catch(()=>{})})),new Promise((_,reject)=>setTimeout(()=>reject(new Error('image decode timeout')),10000))])")
                        images.append(page.screenshot(full_page=True, animations="disabled"))
                    assert images[0] == images[1], (slug, width, color, "pixel difference")
                for page in pages:
                    page.close()
        print("8 pixel-identical comparisons of unchanged study pages (simple export)")

        # Inject real, structurally valid temporary fourth/fifth entries.
        html = (after / "index.html").read_text()
        marker = '\n          </div>\n        </div>\n      </section>\n      <section class="split wrap" '
        extra = ""
        for n in (5, 6):
            slug = f"fixture-{n}"
            extra += f'<article class="project" id="obra{n-1}"><a class="cover" tabindex="-1" href="{slug}.html" data-motion="static" data-transition="{slug}"><img src="{slug}.svg" width="800" height="600" alt=""></a><div class="story"><p class="folio"><span>0{n}</span> Teste</p><h3>Fixture {n}</h3><p class="story-text">Teste isolado</p><a class="study" href="{slug}.html" aria-label="Ver projeto Fixture {n}">Ver projeto <svg aria-hidden="true" class="icon" viewBox="0 0 24 24"><path d="M4 20 20 4M5 4h15v15"/></svg></a></div></article>'
            shutil.copyfile(after / "gabi.svg", after / f"{slug}.svg")
            (after / f"{slug}.html").write_text((after / "gabi.html").read_text().replace("view-transition-name: gabi", f"view-transition-name: {slug}"))
        assert marker in html
        (after / "index.html").write_text(html.replace(marker, extra + marker, 1))
        page = browser.new_page(viewport={"width": 1366, "height": 844})
        page.set_default_timeout(8000)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(second + "index.html#projetos")
        expect(page.locator(".stack .cover")).to_have_count(6)
        assert page.locator(".stack").evaluate("el=>getComputedStyle(el).gridRowEnd") in ("span 6","6 span")
        page.locator("#obra5 .study").focus()
        page.locator("#obra5 .study").scroll_into_view_if_needed()
        page.wait_for_function("document.querySelector('.stack .current')?.getAttribute('href') === 'fixture-6.html'")
        assert page.locator(".stack .current").evaluate("el=>el.querySelector(\"svg\")?.getAnimations({subtree:true}).length || 0") == 0
        page.get_by_role("button", name="Índice", exact=True).click()
        expect(page.locator(".projects.list .project")).to_have_count(6)
        page.locator("#obra5 .study").click()
        page.wait_for_url("**/fixture-6.html?via=indice")
        page.go_back()
        expect(page.locator(".projects.list")).to_be_visible()
        expect(page.locator("#obra5 .study")).to_be_focused()
        page.emulate_media(reduced_motion="reduce")
        page.get_by_role("button", name="Exposição", exact=True).click()
        expect(page.locator(".stack")).to_have_count(0)
        expect(page.locator(".project .cover")).to_have_count(6)
        assert not errors, errors
        print("6 entries, stack span, static fallback, index/return, reduced motion OK")
        browser.close()
