"""Exercise the exported contact page locally, intercepting clipboard and WhatsApp."""

import os
import shutil
import sys
from urllib.parse import urlsplit, parse_qs
from playwright.sync_api import sync_playwright, expect

base = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8070/"
url = base + "contato.html"
assert urlsplit(base).hostname in ("127.0.0.1", "localhost")


def audit(p):
    if os.getenv("AXE_JS"):
        if not p.evaluate("typeof axe !== 'undefined'"):
            p.add_script_tag(path=os.environ["AXE_JS"])
        issues = p.evaluate(
            """async()=> (await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}})).violations.map(v=>[v.id,v.nodes.map(n=>n.target)])"""
        )
        assert not issues, issues


def run(browser, width):
    mobile = width < 760
    errors = []
    params = dict(
        viewport=dict(width=width, height=844), is_mobile=mobile, has_touch=mobile
    )
    # Verificar os destinos com movimento reduzido. O teste muda a preferência
    # apenas no documento de Contato, fora de uma transição entre páginas.
    p = browser.new_page(**params, reduced_motion="reduce")
    p.set_default_timeout(4000)
    p.on("pageerror", lambda e: errors.append(str(e)))
    p.route(
        "**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort()
    )
    p.add_init_script(
        """Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{if(window.deny)throw Error();window.copied=t}}});
    window.open=(...args)=>window.lastOpen=args;"""
    )
    at = p.locator
    for name in ("index", "gabi", "braghin", "jackeline", "servicos", "sobre"):
        p.goto(base + name + ".html")
        for selector in ("#menu", "main"):
            assert at(selector + ' a[href="contato.html"]').count()
    p.goto(base + "gabi.html")
    at('.commission a[href="servicos.html#sites"]').click()
    expect(at("#sites")).to_have_attribute("open", "")
    choices = at('.scope a[href^="contato.html?"]').evaluate_all(
        'els=>els.map(e=>e.getAttribute("href"))'
    )
    assert len(set(choices)) == 6
    at('#sites a[href^="contato"]').click()
    expect(at("#area")).to_have_value("sites")
    if mobile:
        at(".toggle").tap()
        p.keyboard.press("Escape")
        expect(at(".toggle")).to_be_focused()
    at(".theme").click()
    expect(at(".again")).to_be_hidden()
    p.emulate_media(reduced_motion="no-preference")
    at(".again").click()
    p.emulate_media(reduced_motion="reduce")
    expect(at(".again")).to_be_hidden()
    assert not p.evaluate(
        'document.querySelector(".engraving").getAnimations({subtree:true}).length'
    )
    at("#copy-number").click()
    assert p.evaluate('window.copied===document.querySelector("#number").textContent')
    p.evaluate("window.deny=true")
    at("#copy-number").click()
    assert p.evaluate("getSelection().toString()===window.copied")
    at(".draft-link").click()
    submit = at("#brief button[type=submit]")
    submit.click()
    expect(at("#goal")).to_be_focused()
    expect(at("#goal")).to_have_attribute("aria-invalid", "true")
    audit(p)
    details = dict(
        goal="Portfólio de cerâmica & ilustração + 2 vídeos?",
        audience="Minha turma",
        materials="Fotos de teste",
        date="Março",
    )
    at("#brief summary").click()
    for name, value in details.items():
        at("#" + name).fill(value)
    submit.press("Enter")
    expect(at("#draft-title")).to_be_focused()
    msg = at("#message")
    first = msg.input_value()
    assert "sites e experiências" in first and all(v in first for v in details.values())
    audit(p)
    edit = first + "\nFeito à mão."
    msg.fill(edit)
    at("#copy").click()
    assert msg.evaluate("n=>n.selectionStart===0&&n.selectionEnd===n.value.length")
    p.evaluate("window.deny=false")
    at("#copy").click()
    assert p.evaluate("window.copied") == edit
    at("#open-chat").click()
    target, blank, features = p.evaluate("window.lastOpen")
    assert target.split("?")[0] == at("#whatsapp").get_attribute("href")
    assert (
        parse_qs(urlsplit(target).query) == {"text": [edit]}
        and blank == "_blank"
        and "noreferrer" in features
    )
    assert at("#profile").get_attribute("href") == at("#instagram").get_attribute(
        "href"
    )
    at("#back").click()
    submit.click()
    expect(msg).to_have_value(edit)
    at("#back").click()
    at("#area").select_option("editorial")
    submit.click()
    second = msg.input_value()
    assert "sistemas editoriais" in second and all(
        v in second for v in details.values()
    )
    at("#restore").click()
    expect(msg).to_have_value(edit)
    at("#restore").click()
    expect(msg).to_have_value(second)
    msg.fill("  ")
    p.evaluate("window.lastOpen=null")
    at("#open-chat").click()
    expect(msg).to_be_focused()
    assert not p.evaluate("window.lastOpen")
    at("#back").click()
    submit.click()
    expect(msg).to_have_value(second)
    msg.fill("a" * 1800)
    expect(at("#review-hint")).to_contain_text("sem o rascunho")
    at("#open-chat").click()
    assert "?" not in p.evaluate("window.lastOpen[0]")
    assert not p.evaluate(
        'Object.keys(localStorage).filter(k=>k!=="theme").length || sessionStorage.length'
    )
    assert p.url == url + "?area=sites#roteiro"
    for path in choices:
        p.goto(base + path)
        expect(at("#area")).to_have_value(path.split("=")[-1])
    p.goto(url + "?area=inexistente")
    expect(at("#area")).to_have_value("")
    assert not errors, errors
    p.close()
    p = browser.new_page(**params, java_script_enabled=False)
    p.goto(url)
    for key in ("whatsapp", "instagram"):
        expect(p.locator("#" + key)).to_be_visible()
    assert p.evaluate(
        """document.querySelector('#whatsapp').href==='https://wa.me/'+document.querySelector('#number').textContent.replace(/[^0-9]/g,'') && document.querySelector('#instagram').href==='https://www.instagram.com/'+document.querySelector('#instagram span').textContent.slice(1)+'/'"""
    )
    expect(p.locator("#roteiro")).to_be_hidden()
    p.close()
    print(
        width,
        "OK · navigation, direct links, repeat, recovery, intercepted handoff, no JS",
    )


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    for width in [390, 1280]:
        run(browser, width)
    browser.close()
