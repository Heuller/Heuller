"""Check the illustrated paths, including cancellation of motion, on a local export."""

import shutil
import sys
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright, expect

base = sys.argv[1].rstrip("/") + "/" if len(sys.argv) > 1 else "http://127.0.0.1:8070/"
assert urlsplit(base).hostname in ("127.0.0.1", "localhost")


def moving(selector):
    page.wait_for_function(
        "s=>document.querySelector(s).getAnimations({subtree:true}).length > 0",
        arg=selector,
    )


def stop(selector):
    page.emulate_media(reduced_motion="reduce")
    page.wait_for_function(
        "s=>!document.querySelector(s).getAnimations({subtree:true}).length",
        arg=selector,
    )


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    for width in (390, 1366):
        errors = []
        page = browser.new_page(
            viewport={"width": width, "height": 844},
            is_mobile=width < 760,
            has_touch=width < 760,
        )
        page.set_default_timeout(5000)
        page.on("pageerror", lambda error: errors.append(str(error)))
        at = page.locator
        page.goto(base + "sobre.html")
        at(".orange").scroll_into_view_if_needed()
        moving(".orange")
        stop(".orange")
        at(".essay a").press("Enter")
        expect(at("#contexto")).to_be_in_viewport()
        page.goto(base + "servicos.html")
        expect(at(".sample:visible")).to_have_count(6)
        page.emulate_media(reduced_motion="no-preference")
        at("#sites summary").click()
        moving("#sites .tool")
        stop("#sites .tool")
        at("#direcao summary").press("Enter")
        expect(at(".directory details[open]")).to_have_count(2)
        at("#sites .button").press("Enter")
        expect(at("#area")).to_have_value("sites")
        at(".draft-link").click()
        page.emulate_media(reduced_motion="no-preference")
        at("#goal").fill("Quero uma página para mostrar minhas ilustrações.")
        at("#brief button").press("Enter")
        expect(at("#draft-title")).to_be_focused()
        moving(".envelope")
        stop(".envelope")
        assert "minhas ilustrações" in at("#message").input_value()
        at("#back").click()
        expect(at("#goal")).to_have_value("Quero uma página para mostrar minhas ilustrações.")
        assert not errors, errors
        print(width, "OK · leitura, áreas, revisão e movimento reduzido")
        page.close()
    browser.close()
