"""Check both editorial studies in the full or media-free export."""

import os
import shutil
import sys
from playwright.sync_api import sync_playwright, expect

base = sys.argv[1].rstrip("/") + "/" if len(sys.argv) > 1 else "http://127.0.0.1:8070/"


def audit(page):
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    if path := os.getenv("AXE_JS"):
        page.add_script_tag(path=path)
        problems = page.evaluate(
            """async()=> (await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}})).violations.map(v=>[v.id,v.nodes.map(n=>n.target)])"""
        )
        assert not problems, problems


def choose(page, mobile):
    by_service = page.get_by_role("radio", name="Pelo serviço")
    by_drink = page.get_by_role("radio", name="Pela bebida")
    expect(by_service).to_be_checked()
    expect(page.locator(".by-service")).to_be_visible()
    expect(page.locator(".by-drink")).to_be_hidden()

    def switch(to, key):
        if mobile:
            to.tap()
        else:
            page.keyboard.press(key)
        expect(to).to_be_checked()

    by_service.focus()
    switch(by_drink, "ArrowRight")
    expect(page.locator(".by-service")).to_be_hidden()
    expect(page.locator(".by-drink")).to_be_visible()
    switch(by_service, "ArrowLeft")
    switch(by_drink, "ArrowRight")
    expect(page.locator(".by-drink")).to_be_visible()


with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=shutil.which("chromium"))
    for w in (390, 1366):
        mobile = w == 390
        for javascript in (True, False):
            errors = []
            page = b.new_page(
                viewport=dict(width=w, height=844),
                is_mobile=mobile,
                has_touch=mobile,
                java_script_enabled=javascript,
            )
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.set_default_timeout(4500)
            if not javascript:
                page.route("**/*.woff2", lambda r: r.abort())
            for key, art, target, count in [
                ("braghin", ".drinks", "escolha", 3),
                ("jackeline", ".bridge", "pausas", 12),
            ]:
                page.emulate_media(
                    reduced_motion="no-preference" if javascript else "reduce"
                )
                page.goto(base + key + ".html")
                page.evaluate("document.fonts.ready")
                if javascript:
                    page.locator(art).evaluate(
                        'el=>el.scrollIntoView({block:"center",behavior:"instant"})'
                    )
                    page.wait_for_function(
                        "([s,n])=>document.querySelector(s).getAnimations({subtree:true}).length===n",
                        arg=[art, count],
                    )
                    page.emulate_media(reduced_motion="reduce")
                    page.wait_for_function("!document.getAnimations().length")
                    if not page.locator("html.dark").count():
                        page.locator(".theme").click()
                page.locator(".case-links a").first.press("Enter")
                page.wait_for_url("**/" + key + ".html#contexto")
                expect(page.locator("#contexto")).to_be_in_viewport()
                if key == "braghin":
                    choose(page, mobile)
                if javascript:
                    audit(page)
                assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
                page.locator(".decision-link").press("Enter")
                page.wait_for_url("**/" + key + ".html#" + target)
                expect(page.locator("#" + target)).to_be_in_viewport()
                assert not errors, errors
                print(
                    key,
                    w,
                    "JS" if javascript else "sem JS e sem fontes",
                    "OK",
                    flush=True,
                )
            page.close()
    b.close()
