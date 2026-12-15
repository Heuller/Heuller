"""Exercise the five states of the illustrated method on a local export."""

import shutil
import sys
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright

base = sys.argv[1].rstrip("/") + "/"
assert urlsplit(base).hostname in ("127.0.0.1", "localhost")
method = base + "index.html#metodo"
stages = ["semente", "rama", "flor", "fruto", "polpa"]

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    for width in (390, 1366):
        errors = []
        mobile = width < 760
        p = browser.new_page(
            viewport=dict(width=width, height=844), is_mobile=mobile, has_touch=mobile
        )
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.set_default_timeout(6500)
        p.goto(method)
        p.evaluate("document.fonts.ready")
        at = p.locator
        tabs = at(".steps button")
        current = at(".passiflora:visible")
        expect(current).to_have_attribute("id", stages[0])
        height = at("#metodo").bounding_box()["height"]
        for i, phase in enumerate(stages):
            if mobile:
                tabs.nth(i).tap()
            elif i == 0:
                tabs.first.focus()
            else:
                p.keyboard.press("ArrowRight")
            expect(current).to_have_attribute("id", phase)
            assert at(".vine").evaluate("e=>e.getAnimations({subtree:true}).length > 0")
            expect(tabs.nth(i)).to_have_attribute("aria-selected", "true")
            assert abs(at("#metodo").bounding_box()["height"] - height) < 2
        if mobile:
            box = at(".vine").bounding_box()
            p.touchscreen.tap(box["x"] + box["width"]/2, box["y"] + box["height"]/2)
        else:
            at(".advance").press("Enter")
        expect(current).to_have_attribute("id", stages[0])
        p.emulate_media(reduced_motion="reduce")
        p.wait_for_function('!document.querySelector(".vine").getAnimations({subtree:true}).length')
        tabs.last.click()
        expect(current).to_have_attribute("id", stages[-1])
        assert not at(".vine").evaluate("e=>e.getAnimations({subtree:true}).length")
        assert not errors, errors
        print(width, "cinco gravuras, retorno, altura estável e interrupção OK")
        p.close()
    p = browser.new_page(java_script_enabled=False)
    p.goto(method)
    expect(p.locator(".question:visible")).to_have_count(5)
    expect(p.locator(".advance")).to_be_hidden()
    expect(p.locator(".vine img")).to_be_visible()
    print("Sem JavaScript OK")
