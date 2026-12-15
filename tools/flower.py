"""Smoke test for the interactive flower and its static alternative."""

from playwright.sync_api import sync_playwright
import shutil
import sys

base = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8070/"
with sync_playwright() as api:
    browser = api.chromium.launch(executable_path=shutil.which("chromium"))
    for width in (390, 1366):
        mobile = width == 390
        page = browser.new_page(
            viewport=dict(width=width, height=844),
            is_mobile=mobile,
            has_touch=mobile,
            device_scale_factor=3 if mobile else 1,
        )
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.set_default_timeout(6500)
        # Count paints without running a second animation loop.
        page.add_init_script("""{
         const paint = CanvasRenderingContext2D.prototype.clearRect;
         window.draws=0;
         CanvasRenderingContext2D.prototype.clearRect=function(...args){
           if(this.canvas.closest('.instrument'))window.draws++;
           return paint.apply(this,args);
         }
        }""")
        page.goto(base)
        flower = page.locator(".instrument")
        page.wait_for_selector(".instrument.live canvas")
        page.evaluate("""()=>{
         const canvas=document.querySelector('.instrument canvas');
         if(canvas.width>document.querySelector('.instrument').clientWidth*2) throw Error('pixel ratio');
         const expected=document.createElement('canvas');
         expected.width=expected.height=canvas.width;
         const ctx=expected.getContext('2d');
         ctx.scale(canvas.width/500,canvas.height/500);
         drawFlower(ctx,1);
         window.atRest=()=>canvas.toDataURL()===expected.toDataURL();
        }""")

        def still():
            page.wait_for_timeout(180)
            count = page.evaluate("draws")
            page.wait_for_timeout(200)
            assert count == page.evaluate("draws")

        page.wait_for_function("draws>2")
        page.evaluate("scrollTo(0,document.body.scrollHeight)")
        still()
        page.evaluate("scrollTo(0,0)")
        page.wait_for_function("atRest()", polling=150)
        still()
        if mobile:
            flower.tap()
        else:
            box = flower.bounding_box()
            page.mouse.move(
                box["x"] + box["width"] * 0.76, box["y"] + box["height"] * 0.5
            )
            page.wait_for_function("!atRest()")
            page.mouse.move(1, 1)
            page.wait_for_function("atRest()", polling=100)
            flower.press("Space")
        page.wait_for_function("!atRest()")
        page.emulate_media(reduced_motion="reduce")
        page.wait_for_function("atRest()")
        assert page.locator(".replay").is_hidden() and not flower.get_attribute("role")
        still()
        page.emulate_media(reduced_motion="no-preference")
        page.wait_for_selector(".replay")
        flower.press("Enter")
        page.wait_for_function("!atRest()")
        assert not errors, errors
        page.close()
        print(width, "OK")

    page = browser.new_page(viewport=dict(width=390, height=844))
    page.add_init_script("HTMLCanvasElement.prototype.getContext=()=>null")
    page.goto(base)
    assert page.locator(".instrument img").evaluate(
        "img=>img.complete && img.naturalWidth>0"
    )
    assert not page.locator(".instrument canvas").count()
    assert page.locator(".replay").is_hidden()
    print("Sem Canvas OK")
    browser.close()
