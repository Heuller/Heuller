"""Check all entry points, the illustrated book, local light and reduced motion."""

from playwright.sync_api import sync_playwright, expect
import os
import shutil
import sys

base = sys.argv[1].rstrip("/") + "/" if len(sys.argv) > 1 else "http://127.0.0.1:8070/"


def audit(page):
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    if os.getenv("AXE_JS"):
        if not page.evaluate("!!window.axe"):
            page.add_script_tag(path=os.environ["AXE_JS"])
        issues = page.evaluate(
            """async()=> (await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}})).violations.map(v=>[v.id,v.nodes.map(n=>n.target)])"""
        )
        assert not issues, issues


def swipe(page):
    cdp = page.context.new_cdp_session(page)
    bounds = page.locator(".print:visible .impression > img").bounding_box()
    y = bounds["y"] + bounds["height"] / 2
    for event, x in [("touchStart", 250), ("touchMove", 130), ("touchEnd", None)]:
        cdp.send(
            "Input.dispatchTouchEvent",
            {"type": event, "touchPoints": [{"x": x, "y": y}] if x else []},
        )
    cdp.detach()


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    for width in (390, 1366):
        page = browser.new_page(
            viewport=dict(width=width, height=844),
            reduced_motion="reduce",
            is_mobile=width < 760,
            has_touch=width < 760,
        )
        page.set_default_timeout(4500)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        at = page.locator
        for slug in ["index", "sobre", "servicos", "contato", "gabi", "braghin", "jackeline", "prisma"]:
            page.goto(base + slug + ".html")
            link = at(".album-link")
            fragment = link.get_attribute("href").split("#")[1]
            link.press("Enter")
            expect(at(".print:visible")).to_have_attribute("id", fragment)
            expect(at(".turn")).to_be_in_viewport()
        page.goto(base + "gravuras.html#visita")
        page.evaluate("Promise.all(Array.from(document.images, image => image.decode()))")
        for _ in range(11):
            page.keyboard.press("ArrowRight")
            expect(at(".print:visible")).to_have_count(1)
            assert page.url.endswith(at(".proofs [aria-current]").get_attribute("href"))
            assert not at(".print:visible").evaluate("p=>p.getAnimations({subtree:true}).length")
        expect(at("#visita")).to_be_visible()
        if width == 390:
            swipe(page)
            expect(at("#maracuja")).to_be_visible()
            swipe(page)
            expect(at("#espectro")).to_be_visible()
            swipe(page)
            expect(at("#floracao")).to_be_visible()
        at('.proofs a[href="#maracuja"]').click()
        at(".loupe").click()
        expect(at("#maracuja .impression")).to_be_focused()
        lens = at(".lens")
        expect(lens).to_be_visible()
        start = lens.bounding_box()["x"]
        page.keyboard.press("ArrowRight")
        assert lens.bounding_box()["x"] > start
        if width == 390:
            swipe(page)
            expect(at("#maracuja")).to_be_visible()
        audit(page)
        page.keyboard.press("Escape")
        expect(at(".loupe")).to_be_focused()
        expect(lens).to_have_count(0)
        at(".loupe").click()
        at(".turn button").first.click()
        expect(lens).to_have_count(0)
        expect(at("#visita")).to_be_visible()
        at('.proofs a[href="#corte"]').click()
        expect(at("#corte")).to_be_visible()
        at(".turn button").last.click()
        expect(at("#visita")).to_be_visible()
        audit(page)
        at(".theme").click()
        audit(page)
        at("#visita .button").click()
        expect(at(".light-study")).to_have_text("Ver de dia")
        at(".light-study").click()
        expect(at("#sobre")).not_to_have_class("night-scene")
        expect(at(".theme")).to_have_attribute("aria-pressed", "true")
        expect(at(".fly")).to_be_hidden()
        page.emulate_media(reduced_motion="no-preference")
        at(".fly").click()
        assert at(".sky").evaluate("el=>el.getAnimations({subtree:true}).length>=5")
        page.emulate_media(reduced_motion="reduce")
        expect(at(".fly")).to_be_hidden()
        assert not at(".sky").evaluate("el=>el.getAnimations({subtree:true}).length")
        assert not errors, errors
        print(width, "OK · entradas, onze gravuras, luz e interrupção")
        page.close()
    page = browser.new_page(java_script_enabled=False)
    page.goto(base + "gravuras.html#visita")
    expect(page.locator(".print:visible")).to_have_count(11)
    expect(page.locator("#visita")).to_be_in_viewport()
    expect(page.locator(".turn")).to_be_hidden()
    print("Sem JS OK")
    browser.close()
