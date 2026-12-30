"""Run against a static export using the same headers as the preview."""
import json, sys, threading, os
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]).resolve()
config=json.loads(Path(sys.argv[2]).read_text())
from seg5_headers import build
if config != build(root, False):
    sys.exit("Revise os hashes dos blocos incorporados antes de publicar.")
headers=config["headers"][0]["headers"]
os.chdir(root)
class Handler(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
    def end_headers(self):
        for h in headers:
            key=h["key"]
            if key=="Content-Security-Policy" and mode=="observe":
                key+="-Report-Only"
            self.send_header(key,h["value"])
        super().end_headers()
server=ThreadingHTTPServer(("127.0.0.1",0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
origin=f"http://127.0.0.1:{server.server_port}/"
pages=sorted(p.name for p in root.glob("*.html") if not p.name.startswith("google"))
errors=set()
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv("CHROME"),args=["--no-sandbox"])
    for mode,width in [("observe",390),("enforce",390),("enforce",1440)]:
        p=browser.new_page(viewport={"width":width,"height":880})
        p.set_default_timeout(2600)
        p.on("pageerror",lambda e: errors.add((name,"js",str(e)[:90])))
        p.on("console",lambda m: errors.add((name,"policy",m.text[:90])) if "violates" in m.text or "Refused to" in m.text else None)
        p.on("response",lambda r: errors.add((name,"http",r.url.split("/")[-1])) if r.status>=400 else None)
        p.add_init_script("""window.v=[];document.addEventListener('securitypolicyviolation',e=>v.push([e.effectiveDirective,e.blockedURI,e.lineNumber]))""")
        tests=0
        for name in pages:
            try:
                p.goto(origin+name,wait_until="load")
                p.wait_for_timeout(140)
                for v in p.evaluate("window.v"):errors.add((name,*v))
                def click(css): p.locator(css).first.click()
                def pressed(css): return p.locator(css).first.get_attribute("aria-pressed")=="true"
                if name=="index.html":
                    pre=pressed(".theme")
                    click(".theme")
                    assert pressed(".theme")!=pre
                    p.reload()
                    assert pressed(".theme")!=pre
                    click(".theme")
                    tests+=1
                if name=="prisma-laboratorio.html":
                    click('[data-id="D02"]')
                    assert pressed('[data-id="D02"]')
                    tests+=1
                if name=="fpb-laboratorio.html":
                    click('[data-lens="territorio"]')
                    assert pressed('[data-lens="territorio"]')
                    tests+=1
                if name=="gravuras.html":
                    click(".loupe")
                    assert pressed(".loupe")
                    p.keyboard.press("Escape")
                    assert not pressed(".loupe")
                    tests+=1
                if name=="contato.html":
                    p.select_option("#area","sites")
                    assert "?text=" in p.get_attribute("#whatsapp","href")
                    p.fill("#goal","Teste local de portfólio")
                    click("#brief button[type=submit]")
                    assert "Teste local" in p.input_value("#message")
                    tests+=1
                if name in ("gabi.html","jackeline.html","braghin.html"):
                    click(".ap-zoom")
                    assert p.is_visible(".ap-dialog[open]")
                    p.keyboard.press("Escape")
                    tests+=1
                for v in p.evaluate("window.v"):errors.add((name,*v))
            except Exception as e:
                errors.add((name,width,type(e).__name__,str(e)[:90]))
        print(mode,width,len(pages),tests,flush=True)
        p.close()
    browser.close()
print(len(errors),sorted(errors,key=str)[:12])
if errors or len(pages)!=16: sys.exit(1)
mode="enforce"
regressions=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(args=["--no-sandbox"])
    original=headers
    for width,theme in [(390,"dark"),(1440,"light")]:
        diffs=[]
        for name in pages:
            shots=[]
            for headers in ([],original):
                p=browser.new_page(viewport={"width":width,"height":880},reduced_motion="reduce",color_scheme=theme)
                p.goto(origin+name)
                p.evaluate("document.fonts.ready")
                p.wait_for_timeout(240)
                shots.append(p.screenshot(animations="disabled"))
                p.close()
            if shots[0]!=shots[1]: diffs.append(name)
        regressions.extend(diffs)
        print(width,theme,"diferentes",diffs,flush=True)
    headers=original
    p=browser.new_page(viewport={"width":1440,"height":900})
    p.goto(origin+"index.html")
    canvas=p.locator("canvas").first
    canvas.wait_for(state="visible",timeout=3500)
    a=canvas.evaluate("c=>c.toDataURL()")
    p.wait_for_timeout(420)
    assert a!=canvas.evaluate("c=>c.toDataURL()"), "Flor estática"
    browser.close()
server.shutdown()
if regressions:
    sys.exit("Revisar comparações visuais")
print("SEG5 OK")
