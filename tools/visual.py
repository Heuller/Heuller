"""Regression tests for exhibit navigation, the Gabi study and responsive layouts."""

import shutil
import sys
from playwright.sync_api import sync_playwright, expect

base = sys.argv[1].rstrip("/") + "/" if len(sys.argv) > 1 else "http://127.0.0.1:8070/"


def visits(browser, width):
    p = browser.new_page(
        viewport=dict(width=width, height=844),
        is_mobile=width < 760,
        has_touch=width < 760,
    )
    p.set_default_timeout(5000)
    errors = []
    p.on("pageerror", lambda e: errors.append(str(e)))
    item = p.locator("#obra1 .study")

    def returned(mode):
        expect(p.locator(".modes [aria-pressed=true]")).to_have_text(mode)
        expect(item).to_be_focused()
        expect(item).to_be_in_viewport()
        if width >= 900 and mode == "Exposição":
            expect(p.locator(".stack .current")).to_have_attribute(
                "href", "braghin.html"
            )

    for mode in ("Índice", "Exposição"):
        p.goto(base + "index.html#projetos")
        p.get_by_role("button", name=mode, exact=True).click()
        if width < 760:
            item.tap()
        else:
            item.press("Enter")
        p.wait_for_url("**/braghin.html*")
        p.go_back()
        returned(mode)
        item.click()
        p.locator("footer a").first.click()
        returned(mode)
        print(width, mode, "Voltar e rodapé OK", flush=True)
    p.goto(base + "gabi.html")
    p.locator(".case-links a").first.press("Enter")
    p.wait_for_url("**/gabi.html#contexto")
    p.keyboard.press("Tab")
    if p.locator(".record").count():
        expect(p.locator(".record button")).to_be_focused()
        p.keyboard.press("Enter")
        expect(p.locator("dialog")).to_be_visible()
        p.keyboard.press("Escape")
        expect(p.locator(".record button")).to_be_focused()
        p.keyboard.press("Tab")
    expect(p.locator(".lesson-link")).to_be_focused()
    p.keyboard.press("Enter")
    expect(p.locator("#tecnica")).to_be_in_viewport()
    assert not errors, errors
    p.close()


def layouts(browser):
    p = browser.new_page()
    p.goto(base)
    for width, height in [(899, 540), (900, 539), (900, 540), (901, 541), (844, 390)]:
        p.set_viewport_size(dict(width=width, height=height))
        expect(p.locator(".stack")).to_have_count(int(width >= 900 and height >= 540))
    p.emulate_media(reduced_motion="reduce")
    for name in (
        "index",
        "gabi",
        "jackeline",
        "braghin",
        "sobre",
        "servicos",
        "contato",
    ):
        p.goto(base + name + ".html")
        p.evaluate("document.fonts.ready")
        for width in (
            320,
            360,
            375,
            390,
            412,
            760,
            761,
            768,
            899,
            900,
            1024,
            1280,
            1440,
        ):
            p.set_viewport_size(dict(width=width, height=844))
            assert p.evaluate("document.documentElement.scrollWidth<=innerWidth"), (
                name,
                width,
            )
    p.close()
    print("7 páginas e limites da pilha OK")


with sync_playwright() as api:
    browser = api.chromium.launch(executable_path=shutil.which("chromium"))
    for width in (390, 1366):
        visits(browser, width)
    layouts(browser)
    browser.close()
