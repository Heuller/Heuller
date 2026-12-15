"""Check the ten caption links and their matching inks on a local export."""

import shutil
import sys
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright, expect

base = sys.argv[1].rstrip("/") + "/"
assert urlsplit(base).hostname in ("127.0.0.1", "localhost")
inks = """el => getComputedStyle(el.querySelector(".ink-sample")).backgroundImage"""
with sync_playwright() as pw:
    engine = pw.webkit if "--webkit" in sys.argv else pw.chromium
    browser = engine.launch(
        executable_path=engine.executable_path if engine == pw.webkit else shutil.which("chromium")
    )
    for width in (390, 1280):
        mobile = width == 390
        p = browser.new_page(
            viewport=dict(width=width, height=844),
            reduced_motion="reduce", is_mobile=mobile, has_touch=mobile,
        )
        p.set_default_timeout(6500)
        errors, visited = [], set()
        p.on("pageerror", lambda error: errors.append(str(error)))
        if not mobile:
            p.add_init_script("localStorage.setItem('theme', 'dark')")
        for name in ("index", "servicos", "sobre", "contato", "gabi", "braghin", "jackeline"):
            p.goto(base + name + ".html")
            links = p.locator(".plate-link")
            for i in range(links.count()):
                link = links.nth(i)
                palette = link.evaluate(inks)
                number = link.inner_text().split()[1]
                target = link.get_attribute("href").split("#")[1]
                assert palette.startswith("linear-gradient") and target not in visited
                if mobile:
                    link.tap()
                else:
                    link.press("Enter")
                plate = p.locator(".print:visible")
                expect(plate).to_have_id(target)
                expect(plate.locator(".byline")).to_contain_text("Prancha " + number)
                assert palette == plate.evaluate(inks), target
                visited.add(target)
                p.go_back()
                expect(link).to_be_visible()
        assert not errors and len(visited) == 10, (errors, visited)
        print(engine.name, width, "10 captions and palettes OK", flush=True)
        p.close()
    browser.close()
