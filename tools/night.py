"""Check the night engraving, theme persistence and reduced motion on a local export."""

import os
import shutil
import sys
from urllib.parse import urlsplit

from playwright.sync_api import expect, sync_playwright

base = sys.argv[1].rstrip("/") + "/"
assert urlsplit(base).hostname in ("127.0.0.1", "localhost")
home = base + "index.html"
moving = "el => el.getAnimations({subtree:true}).length > 0"

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    for width in (320, 390, 1366):
        mobile = width < 760
        p = browser.new_page(
            viewport=dict(width=width, height=640 if width == 320 else 844),
            is_mobile=mobile, has_touch=mobile,
        )
        errors = []
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.set_default_timeout(6500)
        p.goto(home)
        moth = p.locator(".moth")
        sheet = p.locator(".nocturne")
        fold = p.locator(".fold")
        theme = p.locator(".theme")
        expect(moth).to_be_hidden()
        theme.click()
        expect(moth).to_be_visible()
        p.locator(".plate").evaluate("el => el.scrollIntoView({behavior:'instant'})")
        p.wait_for_function("() => document.querySelector('.moth .wing').getAnimations().length")
        # A cabeça fica acima do abdômen no SVG. Compare esse eixo na tela
        # com o deslocamento entre quadros, incluindo a curva antes do pouso.
        alignment = moth.evaluate("""el => {
            const flight = el.getAnimations()[0];
            flight.pause();
            const svg = el.querySelector("svg");
            let previous;
            const scores = [];
            for (let i = 0; i <= 60; i++) {
                flight.currentTime = flight.effect.getTiming().duration * i / 60;
                const {c,d,e,f} = svg.getScreenCTM();
                if (previous) {
                    const dx = e - previous.e, dy = f - previous.f;
                    const length = Math.hypot(dx,dy);
                    if (length > .2) {
                        const x = -c - previous.c, y = -d - previous.d;
                        scores.push((x*dx + y*dy) / (length * Math.hypot(x,y)));
                    }
                }
                previous = {c,d,e,f};
            }
            return scores;
        }""")
        assert len(alignment) > 40 and min(alignment) > .94, (width, min(alignment, default=0))
        p.evaluate("document.querySelector('.moth').getAnimations({subtree:true}).forEach(a=>a.finish())")
        if mobile:
            moth.tap()
        else:
            moth.focus()
            p.keyboard.press("Enter")
        expect(sheet).to_be_visible()
        expect(p.locator(".close-proof")).to_be_focused()
        assert sheet.evaluate("el => el.scrollWidth === el.clientWidth")
        assert p.locator(".proof-art").evaluate(moving)
        fold.click()
        expect(fold).to_have_text("Abrir as asas")
        p.wait_for_function("""() => document.querySelector('.proof-art .wing')
            .getBoundingClientRect().width < document.querySelector('.proof-art svg').clientWidth * .08""")
        fold.click()
        expect(fold).to_have_text("Fechar as asas")
        if os.getenv("AXE_JS"):
            p.add_script_tag(path=os.environ["AXE_JS"])
            issues = p.evaluate("async () => (await axe.run()).violations.map(x=>x.id)")
            assert not issues, issues
        p.keyboard.press("Escape")
        expect(moth).to_be_focused()
        p.emulate_media(reduced_motion="reduce")
        p.goto(home)
        expect(moth).to_be_visible()
        moth.click()
        fold.click()
        assert not sheet.evaluate(moving)
        text = p.add_style_tag(content="html{font-size:200% !important}")
        for size in (width, 768):
            p.set_viewport_size(dict(width=size, height=690))
            assert sheet.evaluate("el => el.scrollWidth === el.clientWidth"), size
        text.evaluate("el=>el.remove()")
        p.set_viewport_size(dict(width=width, height=844))
        p.mouse.click(2, 3)
        expect(sheet).to_be_hidden()
        moth.click()
        p.locator(".nocturne-copy a").click()
        expect(sheet).to_be_hidden()
        expect(p.locator("#sobre")).to_be_in_viewport()
        p.goto(home)
        theme.click()
        expect(moth).to_be_hidden()
        p.goto(home + "?luz=noite")
        expect(moth).to_be_visible()
        assert p.evaluate("localStorage.getItem('theme')") == "light"
        p.goto(base + "gabi.html")
        expect(theme).to_have_attribute("aria-pressed", "true")
        theme.click()
        p.goto(home)
        expect(moth).to_be_hidden()
        assert not errors, errors
        print(width, "night engraving OK")
        p.close()
    browser.close()
