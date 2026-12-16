"""RE6: final candidate audit. Synthetic contact, no private media or external handoff."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run, check_output
from threading import Thread
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright, expect
from statistics import median
import os, json, sys, shutil

root=Path(__file__).resolve().parents[1]
out=root/"re6-targeted-evidence"
out.mkdir(exist_ok=True)
routes=["index.html","servicos.html","sobre.html","contato.html","gravuras.html","gabi.html","braghin.html","jackeline.html","prisma.html","fpb.html","prisma-laboratorio.html","fpb-laboratorio.html"]
base_sha="cc019bf1f2b49727c7c8c17c40a5141304d80700"
allowed={"site/fpb-re2.css","site/style.css","site/prisma-laboratorio.html","site/fpb-laboratorio.html"}
changed=set(check_output(["git","diff","--name-only",base_sha,"HEAD","--","site/"],cwd=root,text=True).splitlines())
assert changed==allowed,(changed,allowed)
axe=Path(os.environ["RE6_NODE"])/"node_modules/axe-core/axe.min.js"
lh=Path(os.environ["RE6_NODE"])/"node_modules/.bin/lighthouse"
rows=[]; findings=[]; failures=[]; performance=[]; incomplete=[]
def save():
    for name, value in [("matrix",rows),("accessibility",findings),("manual-review",incomplete),("failures",failures),("performance-summary",performance)]:
        (out/(name+".json")).write_text(json.dumps(value,ensure_ascii=False,indent=2))
def safe(page,url):
    page.route("**/*",lambda r:r.continue_() if r.request.url.startswith(url) and r.request.method in ("GET","HEAD") else r.abort())
def audit(page,route,width,theme,state):
    page.add_script_tag(path=str(axe))
    result=page.evaluate("""async()=>{const r=await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}});const pack=xs=>xs.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary}))}));return {violations:pack(r.violations),incomplete:pack(r.incomplete)}}""")
    for k,target in [("violations",findings),("incomplete",incomplete)]:
        for item in result[k]:
            target.append({"route":route,"width":width,"theme":theme,"state":state,**item})
    save()

def verify_contrast(page,selector,surface):
    # Solid, explicitly owned backgrounds; compare computed colors in each theme.
    colors=page.locator(selector).evaluate("""(el,sel)=>{const bg=document.querySelector(sel);return [getComputedStyle(el).color,getComputedStyle(bg).backgroundColor]}""",surface)
    import re
    def luminance(css):
        a=[int(x)/255 for x in re.findall(r"[0-9]+",css)[:3]]
        assert len(a)==3,css
        s=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in a]
        return .2126*s[0]+.7152*s[1]+.0722*s[2]
    lo,hi=sorted(map(luminance,colors))
    assert (hi+.05)/(lo+.05)>=4.5,(selector,surface,colors)

def record_error(stage,exc):
    failures.append({"stage":stage,"error":str(exc)});save()
with TemporaryDirectory() as temp:
    d=Path(temp)/"site"
    # Fixture is deliberately non-routable by policy: all non-loopback requests are blocked.
    config=Path(temp)/"contact.json"
    config.write_text(json.dumps({"whatsapp":"5511900000000","instagram":"qa_fixture_not_a_real_contact"}))
    run(["python",str(root/"tools/portable.py"),str(d),"--contact",str(config)],check=True)
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(d)))
    Thread(target=server.serve_forever,daemon=True).start()
    url=f"http://127.0.0.1:{server.server_port}/"
    try:
        with sync_playwright() as pw:
            for engine in [pw.chromium,pw.webkit]:
                browser=engine.launch()
                # Main navigation and contact flow; never use an actual account.
                page=browser.new_page(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,reduced_motion="reduce")
                safe(page,url)
                page.add_init_script("""window.open=(...args)=>{window.lastOpen=args};Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async t=>{window.copied=t}}})""")
                try:
                    page.goto(url+"index.html")
                    page.locator(".toggle").press("Enter")
                    expect(page.locator(".toggle")).to_have_attribute("aria-expanded","true")
                    page.keyboard.press("Tab")
                    expect(page.locator("#menu a").first).to_be_focused()
                    page.keyboard.press("Escape")
                    expect(page.locator(".toggle")).to_be_focused()
                    expect(page.locator(".toggle")).to_have_attribute("aria-expanded","false")
                    page.goto(url+"index.html?luz=noite")
                    page.locator("#sobre").scroll_into_view_if_needed()
                    expect(page.locator(".light-study")).to_be_visible(timeout=15000)
                    expect(page.locator("#sobre")).to_have_class(__import__("re").compile("night-scene"))
                    verify_contrast(page,'#sobre a.button[href="sobre.html"]','#sobre')
                    page.locator("#sobre").screenshot(path=str(out/f"{engine.name}-night.png"))
                    page.locator(".light-study").click()
                    expect(page.locator("#sobre")).not_to_have_class(__import__("re").compile("night-scene"))
                    verify_contrast(page,'#sobre a.button[href="sobre.html"]','#sobre')
                    page.locator("#sobre").screenshot(path=str(out/f"{engine.name}-day.png"))
                    page.goto(url+"contato.html?area=arquitetura")
                    expect(page.locator("#area")).to_have_value("arquitetura")
                    page.locator(".draft-link").click()
                    page.locator("#brief button[type=submit]").click()
                    expect(page.locator("#goal")).to_have_attribute("aria-invalid","true")
                    expect(page.locator("#goal")).to_be_focused()
                    if engine.name=="chromium": audit(page,"contato.html",390,False,"invalid")
                    page.locator("#goal").fill("Projeto fictício de teste de navegação.")
                    page.locator("#brief button[type=submit]").click()
                    expect(page.locator("#message")).to_have_value(__import__("re").compile("Projeto fictício"))
                    msg=page.locator("#message").input_value()
                    page.locator("#copy").click()
                    page.wait_for_function("window.copied!==undefined")
                    assert page.evaluate("window.copied")==msg
                    page.locator("#open-chat").click()
                    assert page.evaluate("window.lastOpen[0]").startswith("https://wa.me/5511900000000?text=")
                    if engine.name=="chromium": audit(page,"contato.html",390,False,"review")
                    page.goto(url+"gravuras.html#partilha")
                    expect(page.locator("#partilha")).to_be_visible()
                    page.locator(".loupe").click()
                    expect(page.locator(".lens")).to_be_visible()
                    page.keyboard.press("Escape")
                    expect(page.locator(".lens")).to_have_count(0)
                    page.locator(".turn button").last.click()
                    expect(page.locator("#floracao")).to_be_visible()
                except Exception as exc: record_error(engine.name+"/journey",exc)
                finally: page.close()
                browser.close()
            chrome=pw.chromium.executable_path
        save()
    finally: server.shutdown()
save()
print("RE6 targeted journeys: Chromium and WebKit; violations",len(findings),"manual review",len(incomplete),"failures",len(failures))
assert not failures,failures
assert not findings,"Accessibility findings: review accessibility.json"
