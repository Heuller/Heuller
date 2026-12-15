from playwright.sync_api import sync_playwright
import shutil, sys

base = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8070/"
with sync_playwright() as api:
    browser = api.chromium.launch(executable_path=shutil.which("chromium"))
    for width in (1366, 390):
        p = browser.new_page(
            viewport=dict(width=width, height=840),
            is_mobile=width == 390,
            has_touch=width == 390,
        )
        errors = []
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.set_default_timeout(5000)
        p.goto(base)
        p.wait_for_selector(".cover svg", state="attached")
        assert p.locator(".stack").count() == int(width >= 900)

        def center(locator):
            locator.evaluate(
                'el=>el.scrollIntoView({behavior:"instant",block:"center"})'
            )

        for i, name in enumerate(["gabi", "braghin", "jackeline"]):
            cover = p.locator(f'.cover[href="{name}.html"]')
            center(p.locator(f"#obra{i}") if width >= 900 else cover)
            p.wait_for_function(
                """key=>document.querySelector('.cover[href="'+key+'.html"] svg').getAnimations({subtree:true}).length>0""",
                arg=name,
            )
            p.wait_for_timeout(260)
            first = cover.evaluate(
                'e=>e.querySelector("svg").getAnimations({subtree:true}).map(a=>a.currentTime)'
            )
            print(width, name, len(first), flush=True)
            assert len(first) > 1
            if width >= 900:
                assert cover.evaluate('el=>el.classList.contains("current")')
            p.wait_for_timeout(350)
            assert (
                cover.evaluate(
                    'e=>e.querySelector("svg").getAnimations({subtree:true})[0].currentTime'
                )
                > first[0]
            )
        p.wait_for_timeout(1650)
        assert not p.locator(".projects").evaluate(
            "e=>e.getAnimations({subtree:true}).length"
        )
        if width >= 900:
            center(p.locator("#obra0"))
            p.wait_for_selector('.stack .current[href="gabi.html"]')
            p.wait_for_timeout(850)
            assert p.locator(".stack .past").count() == 0
            p.locator("#obra1 .study").focus()
            p.wait_for_selector('.stack .current[href="braghin.html"]')
        center(p.locator("#servicos"))
        p.wait_for_timeout(1400)
        leaf = p.locator(".pages path").nth(16)
        before = leaf.get_attribute("d")
        p.locator("#servicos .rows a").first.focus()
        p.wait_for_timeout(300)
        assert leaf.get_attribute("d") != before
        p.get_by_role("tab").first.focus()
        p.keyboard.press("End")
        assert "primeira vez" in p.get_by_role("tabpanel").inner_text()
        p.keyboard.press("ArrowRight")
        assert "primeiro" in p.get_by_role("tabpanel").inner_text()
        p.emulate_media(reduced_motion="reduce")
        center(p.locator("#obra1"))
        p.wait_for_selector(".stack", state="detached")
        assert p.locator(".project > .cover").count() == 3
        assert not p.locator(".projects").evaluate(
            "e=>e.getAnimations({subtree:true}).length"
        )
        if width >= 900:
            p.emulate_media(reduced_motion="no-preference")
            p.wait_for_selector(".stack .cover.current")
            p.emulate_media(reduced_motion="reduce")
            p.wait_for_selector(".stack", state="detached")
            assert p.locator(".project > .cover").count() == 3
        assert not errors, errors
        p.close()
