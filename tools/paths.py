"""Check the path from each case study to its service, contact and back."""

import shutil
import sys
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright

base = sys.argv[1].rstrip("/") + "/"
assert urlsplit(base).hostname in ("127.0.0.1", "localhost")
pairs = {"gabi": "sites", "braghin": "arquitetura", "jackeline": "direcao"}


def journey(browser, width):
    mobile = width < 760
    page = browser.new_page(
        viewport=dict(width=width, height=844), has_touch=mobile, is_mobile=mobile,
        reduced_motion="reduce",
    )
    page.set_default_timeout(6500)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
    at = page.locator

    def choose(selector):
        if mobile:
            at(selector).tap()
        else:
            at(selector).press("Enter")

    for case, area in pairs.items():
        case_url = base + case + ".html#convite"
        service_url = base + "servicos.html#" + area
        page.goto(case_url)
        page.evaluate("document.fonts.ready")
        if case == "braghin":
            at(".theme").evaluate("el => el.click()")
        assert at(".case-envelope").evaluate("""el => {
          const r = el.getBoundingClientRect();
          return document.elementFromPoint(r.x+r.width/2, r.y+r.height/2)
            ?.closest("a")?.matches(".commission .button");
        }""")
        choose(".commission .link")
        expect(page).to_have_url(service_url)
        expect(at("details[open]")).to_have_id(area)
        expect(at("#" + area + " summary")).to_be_in_viewport()
        if not mobile:
            expect(at("#" + area + " summary")).to_be_focused()
            page.keyboard.press("Tab")
            expect(at("#" + area + " .evidence a")).to_be_focused()
            page.keyboard.press("Tab")
            expect(at("#" + area + " .scope .button")).to_be_focused()
        choose("#" + area + " .scope .button")
        expect(page).to_have_url(base + "contato.html?area=" + area)
        expect(at("#area")).to_have_value(area)
        expect(at("#whatsapp")).to_be_visible()
        expect(at("#instagram")).to_be_visible()
        choose(f"footer a[href$='servicos.html#{area}']")
        expect(page).to_have_url(service_url)
        expect(at("details[open]")).to_have_id(area)
        choose("#" + area + " .evidence a")
        expect(page).to_have_url(base + case + ".html")
        choose(".commission .button")
        expect(page).to_have_url(base + "contato.html")
        expect(at("#area")).to_have_value("")
        assert not errors, errors
    print(browser.browser_type.name, width, "3 studies, service and direct contact OK", flush=True)
    page.close()


with sync_playwright() as pw:
    engine = pw.webkit if "--webkit" in sys.argv else pw.chromium
    browser = engine.launch(
        executable_path=engine.executable_path if engine == pw.webkit else shutil.which("chromium")
    )
    for width in (390, 768, 1366):
        journey(browser, width)
    browser.close()
