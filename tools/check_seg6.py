"""Verificação isolada da exportação com Playwright. Não envia mensagens."""
import sys, json, threading, os
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright
headers=json.loads(Path("vercel.json").read_text())["headers"][0]["headers"]
os.chdir(sys.argv[1])
class Handler(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
    def end_headers(self):
        for h in headers: self.send_header(h["key"],h["value"])
        super().end_headers()
server=ThreadingHTTPServer(("127.0.0.1",0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
origin=f"http://127.0.0.1:{server.server_port}/"
pages=sorted(p.name for p in Path().glob("*.html") if not p.name.startswith("google"))
assert len(pages)==16
marker="RASCUNHO_SEG6"
with sync_playwright() as pw:
    browser=pw.chromium.launch(args=["--no-sandbox"])
    for width,theme in [(390,"dark"),(1440,"light")]:
        ctx=browser.new_context(viewport={"width":width,"height":860},color_scheme=theme,service_workers="block")
        issues=[]
        def route(r):
            req=r.request
            if req.url.startswith(origin) and req.method=="GET" and marker not in req.url:
                r.continue_()
            else:
                issues.append("rede")
                r.abort()
        ctx.route("**/*",route)
        p=ctx.new_page()
        p.set_default_timeout(4000)
        p.on("pageerror",lambda err:issues.append("js"))
        p.add_init_script("""window.calls=[]; window.open=(...args)=>calls.push(args);
        window.copies=[];Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>copies.push(t)}});
        window.violations=[];document.addEventListener('securitypolicyviolation',e=>violations.push(e.effectiveDirective))""")
        def clean():
            assert not p.evaluate("violations.length")
            assert not ctx.cookies()
            assert p.evaluate("Object.keys(localStorage).every(k=>k==='theme') && Object.keys(sessionStorage).every(k=>k==='light-study')")
            assert marker not in p.evaluate("JSON.stringify([localStorage,sessionStorage,location.href])")
            assert not p.evaluate("indexedDB.databases().then(a=>a.length)")
        for name in pages:
            p.goto(origin+name)
            p.wait_for_timeout(120)
            clean()
        p.goto(origin+"contato.html?area=exemplo")
        assert not p.input_value("#area")
        p.goto(origin+"contato.html?area=sites")
        assert p.input_value("#area")=="sites"
        p.fill("#goal",marker+" & ação")
        p.click("#brief button[type=submit]")
        assert not p.is_checked("#include-draft")
        assert not p.evaluate("calls.length+copies.length")
        p.click("#copy")
        assert marker in p.evaluate("copies[0]")
        p.click("#open-chat")
        url,tab,flags=p.evaluate("calls[0]")
        assert urlsplit(url).hostname=="wa.me" and not urlsplit(url).query and tab=="_blank" and flags=="noopener,noreferrer"
        p.check("#include-draft")
        p.click("#open-chat")
        assert parse_qs(urlsplit(p.evaluate("calls[1][0]")).query)["text"]==[p.input_value("#message").strip()]
        p.fill("#message",marker+" edição")
        assert not p.is_checked("#include-draft")
        p.fill("#message","a"*1751)
        assert not p.is_visible("#link-choice")
        p.click("#open-chat")
        assert p.evaluate("calls[2][0]")==url
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
        clean()
        p.reload()
        clean()
        assert not issues,issues
        print(width,theme,len(pages),"OK")
        ctx.close()
    browser.close()
server.shutdown()
