"""Exercise internal navigation in either export. Pass --private-media for builds with the three authorized images."""

import argparse
import os
import shutil
from playwright.sync_api import sync_playwright

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("url", nargs="?", default="http://127.0.0.1:8070/")
parser.add_argument("--private-media", action="store_true")
args = parser.parse_args()
base = args.url.rstrip("/") + "/"


def audit(page):
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    if os.getenv("AXE_JS"):
        if not page.evaluate("Boolean(window.axe)"):
            page.add_script_tag(path=os.environ["AXE_JS"])
        errors = page.evaluate(
            """async () => (await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}})).violations.map(v=>[v.id,v.nodes.map(n=>n.target)])"""
        )
        assert not errors, (page.url, errors)


with sync_playwright() as api:
    browser = api.chromium.launch(executable_path=shutil.which("chromium"))
    for width in (390, 1280):
        touch = width == 390
        errors = []
        page = browser.new_page(
            viewport=dict(width=width, height=844), is_mobile=touch, has_touch=touch
        )
        page.set_default_timeout(4500)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on(
            "response",
            lambda r: errors.append((r.url, r.status)) if r.status >= 400 else None,
        )
        page.goto(base + "servicos.html")
        page.locator(".theme").click()
        for slug in ("servicos", "sobre"):
            page.goto(base + slug + ".html")
            assert page.locator("html.dark").count()
            page.locator(".again").click()
            assert page.locator(".engraving").evaluate(
                "e=>e.getAnimations({subtree:true}).length>0"
            )
            detail = ".steam path" if slug == "sobre" else ".top-plate ellipse"
            assert page.locator(detail).last.evaluate("e=>e.getAnimations().length > 0")
            page.locator(".prints").evaluate(
                'el=>el.scrollIntoView({block:"center", behavior:"instant"})'
            )
            page.wait_for_function(
                "document.querySelectorAll('.prints img').length === 3 && "
                "Array.from(document.querySelectorAll('.prints img')).every(e=>e.getAnimations().length)"
            )
            page.emulate_media(reduced_motion="reduce")
            page.wait_for_selector(".again", state="hidden")
            assert page.locator(".engraving").evaluate(
                "e=>!e.getAnimations({subtree:true}).length"
            )
            for summary in page.locator("summary").all():
                summary.focus()
                page.keyboard.press("Enter")
            assert not page.locator("details:not([open])").count()
            spacing = page.locator(".closing").evaluate(
                """el=>[el.firstElementChild.getBoundingClientRect().top-el.getBoundingClientRect().top,document.querySelector('footer').getBoundingClientRect().top-el.lastElementChild.getBoundingClientRect().bottom]"""
            )
            assert min(spacing) >= 60, spacing
            audit(page)
            page.emulate_media(reduced_motion="no-preference")
        page.emulate_media(reduced_motion="reduce")
        page.goto(base + "index.html")
        shortcuts = page.locator("#servicos .rows a").evaluate_all(
            "links=>links.map(a=>a.href)"
        )
        assert len(shortcuts) == 6
        for link in shortcuts:
            page.goto(link)
            page.wait_for_selector("details:target[open]")
            assert abs(page.locator("details:target").bounding_box()["y"]) < 80
        for key in ("gabi", "braghin", "jackeline"):
            page.emulate_media(reduced_motion="no-preference")
            page.goto(base + key + ".html")
            page.locator(".decisions .aside svg").scroll_into_view_if_needed()
            page.wait_for_function(
                "document.querySelector('.decisions svg').getAnimations({subtree:true}).length>0"
            )
            page.emulate_media(reduced_motion="reduce")
            page.wait_for_function("!document.getAnimations().length")
            audit(page)
            assert page.locator(".record").count() == int(args.private_media)
            if args.private_media:
                opener = page.locator(".record button")
                opener.focus()
                page.keyboard.press("Enter")
                page.wait_for_selector("dialog[open]")
                page.wait_for_function(
                    "document.querySelector('dialog img').naturalWidth>0"
                )
                if touch:
                    page.locator("dialog button").first.tap()
                    assert page.locator(".viewport").evaluate(
                        "e=>e.scrollWidth>e.clientWidth"
                    )
                audit(page)
                page.keyboard.press("Escape")
                page.wait_for_selector(".record button:focus")
            page.locator(".next-work").click()
            page.wait_for_url(
                base
                + {"gabi": "braghin", "braghin": "jackeline", "jackeline": "gabi"}[key]
                + ".html"
            )
        page.close()
        assert not errors, errors
        print(width, "px OK")
    fallback = browser.new_page(
        java_script_enabled=False, viewport=dict(width=320, height=670)
    )
    fallback.goto(base + "servicos.html")
    fallback.locator("summary").first.click()
    assert fallback.locator("#sites .detail").is_visible()
    fallback.goto(base + "gabi.html")
    assert fallback.locator(".record img").count() == int(args.private_media)
    assert not fallback.locator(".record button").is_visible()
    print("Sem JavaScript OK")
    browser.close()
