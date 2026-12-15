"""Check a local export, including a tap midway through the paper plane's loop."""

import shutil
import sys
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright, expect

base = sys.argv[1].rstrip("/") + "/"
assert urlsplit(base).hostname in ("127.0.0.1", "localhost")
home = base + "index.html#convite"
contact = base + "contato.html"


def check_flight(p, mobile):
    p.goto(home)
    plane = p.locator(".plane")
    link = p.locator(".invitation a")
    moving = 'document.querySelector(".plane").getAnimations().length > 0'
    p.wait_for_function(moving)
    center = plane.bounding_box()["x"]
    p.wait_for_timeout(520)
    assert plane.bounding_box()["x"] > center
    if mobile:
        box = p.locator(".flight").bounding_box()
        p.touchscreen.tap(box["x"] + box["width"] * .8, box["y"] + box["height"] * .45)
    else:
        p.wait_for_function("!(" + moving + ")")
        expect(plane).to_be_visible()
        link.press("Enter")
    expect(p).to_have_url(contact)
    p.locator(".engraving").evaluate('e=>e.scrollIntoView({block:"center",behavior:"instant"})')
    p.wait_for_function(moving)
    assert p.locator(".postmark").evaluate("e=>e.getAnimations().length")
    p.wait_for_function('!document.querySelector(".postmark").getAnimations().length')
    expect(plane).to_be_visible()
    p.locator(".again").click()
    p.wait_for_function(moving)
    p.emulate_media(reduced_motion="reduce")
    expect(p.locator(".again")).to_be_hidden()
    assert not p.locator(".engraving").evaluate("e=>e.getAnimations({subtree:true}).length")
    p.go_back()
    expect(p).to_have_url(home)
    expect(plane).to_be_visible()
    expect(p.locator(".postal-route")).to_be_visible()
    assert not p.evaluate(moving)
    link.click()
    expect(p).to_have_url(contact)


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    for width in (390, 1366):
        mobile = width == 390
        p = browser.new_page(viewport=dict(width=width, height=844), is_mobile=mobile, has_touch=mobile)
        errors = []
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.set_default_timeout(5000)
        check_flight(p, mobile)
        assert not errors, errors
        p.close()
        print(width, "voo, partida, selo, repetição, movimento reduzido e volta OK")
    p = browser.new_page(java_script_enabled=False, reduced_motion="reduce")
    p.goto(home)
    expect(p.locator(".plane")).to_be_visible()
    p.locator(".invitation a").press("Enter")
    expect(p).to_have_url(contact)
    expect(p.locator(".plane")).to_be_visible()
    expect(p.locator(".again")).to_be_hidden()
    print("Sem JavaScript OK")
