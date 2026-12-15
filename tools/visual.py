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
    # Em uma navegação entre documentos, o fim do carregamento pode vir
    # antes de pagereveal. Aguarde também a animação, quando disponível.
    p.add_init_script(
        """if ("onpagereveal" in window) {
          window.revealed = false;
          addEventListener("pagereveal", async event => {
            window.sheets = null;
            if (event.viewTransition) {
              await event.viewTransition.ready;
              window.sheets = [...new Set(document.getAnimations()
                .map(a => a.effect.pseudoElement)
                .filter(name => name && /gabi|braghin|jackeline/.test(name)))];
              await event.viewTransition.finished;
            }
            window.revealed = true;
          });
        }"""
    )
    item = p.locator("#obra1 .study")

    def settled():
        # Concluir a transição atual antes da próxima navegação.
        p.wait_for_function("window.revealed !== false")
        p.evaluate("new Promise(resolve => requestAnimationFrame(() => resolve()))")
        p.wait_for_function("!document.activeViewTransition")

    def check_sheet():
        # Uma só capa deve ligar os dois documentos, inclusive na volta.
        names = p.evaluate("window.sheets")
        if names is not None:
            assert all("(braghin)" in name for name in names), names
            for layer in ("old", "new"):
                assert f"::view-transition-{layer}(braghin)" in names, names

    def returned(mode):
        settled()
        expect(p.locator(".modes [aria-pressed=true]")).to_have_text(mode)
        expect(item).to_be_focused()
        expect(item).to_be_in_viewport()
        if width >= 900 and mode == "Exposição":
            expect(p.locator(".stack .current")).to_have_attribute(
                "href", "braghin.html"
            )

    for mode in ("Índice", "Exposição"):
        p.goto(base + "index.html#projetos")
        settled()
        p.get_by_role("button", name=mode, exact=True).click()
        if width < 760:
            item.tap()
        else:
            item.press("Enter")
        p.wait_for_url("**/braghin.html*")
        settled()
        check_sheet()
        p.go_back()
        returned(mode)
        check_sheet()
        item.click()
        p.wait_for_url("**/braghin.html*")
        settled()
        p.locator("footer a").first.click()
        returned(mode)
        print(width, mode, "Voltar e rodapé OK", flush=True)
    p.goto(base + "gabi.html")
    settled()
    p.locator(".case-links a").first.press("Enter")
    p.wait_for_url("**/gabi.html#contexto")
    expect(p.locator("#contexto")).to_be_in_viewport()
    p.keyboard.press("Tab")
    if p.locator(".record").count():
        expect(p.locator(".record button")).to_be_focused()
        p.keyboard.press("Enter")
        expect(p.locator("dialog")).to_be_visible()
        p.keyboard.press("Escape")
        expect(p.locator(".record button")).to_be_focused()
        p.keyboard.press("Tab")
    expect(p.locator(".lesson-link")).to_be_focused()
    expect(p.locator(".lesson-link")).to_be_in_viewport()
    p.keyboard.press("Enter")
    p.wait_for_url("**/gabi.html#tecnica")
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
        "gravuras",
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
        for rules in (
            "html{font-size:200%}",
            "*{letter-spacing:.12em!important;word-spacing:.16em!important;line-height:1.5!important}p{margin-bottom:2em!important}",
        ):
            style = p.add_style_tag(content=rules)
            for width in (320, 390, 768, 1024, 1366):
                p.set_viewport_size(dict(width=width, height=844))
                assert p.evaluate(
                    "document.documentElement.scrollWidth<=document.documentElement.clientWidth"
                ), (name, width, rules)
            style.evaluate("node=>node.remove()")
    p.close()
    print("8 páginas e limites da pilha OK")


with sync_playwright() as api:
    browser = api.chromium.launch(
        executable_path=shutil.which("chromium"),
        ignore_default_args=["--hide-scrollbars"],
    )
    for width in (390, 1366):
        visits(browser, width)
    layouts(browser)
    browser.close()
