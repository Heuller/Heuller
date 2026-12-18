"""EX5: integrated candidate audit, synthetic contact, no private media or external handoff."""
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
focal="--full" not in sys.argv
out=root/"ex5-evidence"
out.mkdir(exist_ok=True)
routes=["index.html","servicos.html","sobre.html","contato.html","gravuras.html","gabi.html","braghin.html","jackeline.html","prisma.html","fpb.html","prisma-laboratorio.html","fpb-laboratorio.html","oficina.html","atlas.html"]
base_sha="f23d0caa0290d5c38f02b0017a57a349f77483a2"
allowed=set()
changed=set(check_output(["git","diff","--name-only",base_sha,"HEAD","--","site/"],cwd=root,text=True).splitlines())
assert changed==allowed,(changed,allowed)
axe=Path(os.environ["EX5_NODE"])/"node_modules/axe-core/axe.min.js"
lh=Path(os.environ["EX5_NODE"])/"node_modules/.bin/lighthouse"
rows=[]; findings=[]; failures=[]; performance=[]; incomplete=[]; journeys=[]; release_markers=[]; manifest=[]
def save():
    for name, value in [("matrix",rows),("accessibility",findings),("manual-review",incomplete),("failures",failures),("performance-summary",performance),("journeys",journeys),("release-markers",release_markers),("portable-manifest",manifest)]:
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
    import hashlib
    manifest.extend({"path":p.relative_to(d).as_posix(),"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size} for p in sorted(d.rglob("*")) if p.is_file())
    assert sorted(p.name for p in d.glob("*.html"))==sorted(routes)
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(d)))
    Thread(target=server.serve_forever,daemon=True).start()
    url=f"http://127.0.0.1:{server.server_port}/"
    try:
        with sync_playwright() as pw:
            for engine in [pw.chromium,pw.webkit]:
                browser=engine.launch()
                for route in ([] if focal else routes):
                    for width in ([320,390,768,1024,1366] if engine.name=="chromium" else [390,1366]):
                        for dark in [False,True]:
                            page=browser.new_page(viewport={"width":width,"height":900},is_mobile=width<=430,has_touch=width<=430,reduced_motion="reduce")
                            safe(page,url); page.add_init_script("localStorage.setItem('theme','"+("dark" if dark else "light")+"')")
                            errors=[]; http=[]
                            page.on("pageerror",lambda e:errors.append(str(e)))
                            page.on("response",lambda r:http.append((r.status,r.url)) if r.status>=400 else None)
                            label=f"{engine.name}/{route}/{width}/{dark}"
                            try:
                                assert page.goto(url+route).ok
                                page.evaluate("document.fonts.ready")
                                dims=page.evaluate("""()=>({client:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth,viewport:visualViewport.width,inner:innerWidth, height:document.documentElement.scrollHeight, h1:document.querySelectorAll('h1').length, ids:[...document.querySelectorAll('[id]')].map(e=>e.id),broken:[...document.images].filter(i=>i.complete&&!i.naturalWidth&&i.getClientRects().length).map(i=>i.getAttribute('src'))})""")
                                rows.append({"engine":engine.name,"route":route,"width":width,"dark":dark,**{k:v for k,v in dims.items() if k!="ids"}})
                                assert dims["scroll"]<=dims["client"]+1 and abs(dims["viewport"]-dims["client"])<=1,dims
                                assert dims["h1"]==1 and len(dims["ids"])==len(set(dims["ids"])),label
                                assert not dims["broken"] and not errors and not http,(dims["broken"],errors,http)
                                assert page.locator('meta[name="robots"]').get_attribute("content")=="noindex,nofollow"
                                if width==390 and not dark and engine.name=="chromium":
                                    markers=page.locator('[data-publishable="false"],[data-slot="pending"]').count()
                                    if markers:release_markers.append({"route":route,"count":markers})
                                if route=="fpb.html":
                                    verify_contrast(page,'.re21-visual a[href="#evidencia"]','.re21-visual')
                                if route=="index.html":
                                    verify_contrast(page,'#sobre a.button[href="sobre.html"]','#sobre')
                                if route=="prisma-laboratorio.html":
                                    expect(page.locator(".pattern-options")).to_have_attribute("role","group")
                                if route=="fpb-laboratorio.html":
                                    expect(page.locator(".fpb-book")).to_have_attribute("role","group")
                                if width in (390,1366) and engine.name=="chromium":
                                    audit(page,route,width,dark,"initial")
                                    if route in ("index.html","contato.html","prisma.html","fpb.html","atlas.html","oficina.html","servicos.html","sobre.html"):
                                        page.screenshot(path=str(out/f"{route}-{width}-{dark}.png"),full_page=True)
                            except Exception as exc: record_error(label,exc)
                            finally: page.close()
                # All six projects, both modes, and links back to the exhibition.
                page=browser.new_page(viewport={"width":390,"height":844},is_mobile=True,has_touch=True,reduced_motion="reduce")
                safe(page,url)
                try:
                    page.goto(url+"index.html")
                    assert page.locator(".project").count()==7
                    for mode in ["Exposição","Índice"]:
                        page.get_by_role("button",name=mode,exact=True).click()
                        for i,route in enumerate(["gabi.html","braghin.html","jackeline.html","prisma.html","fpb.html","oficina.html","atlas.html"]):
                            page.locator(f"#obra{i} .study").focus()
                            page.keyboard.press("Enter")
                            from urllib.parse import urlsplit, parse_qs
                            expect(page).to_have_url(__import__("re").compile("/"+__import__("re").escape(route)+r"(?:\?via=indice)?(?:#.*)?$"))
                            actual=urlsplit(page.url)
                            assert actual.path=="/"+route,actual.path
                            assert parse_qs(actual.query).get("via",[])==(["indice"] if mode=="Índice" else []),actual.query
                            if route=="atlas.html":
                                expected="index.html"+("?modo=indice" if mode=="Índice" else "")+"#obra6"
                                target=page.locator("#portfolio-return").evaluate("a=>a.href")
                                assert target==url+expected,(target,url+expected)
                                page.locator("#portfolio-return").click()
                                page.wait_for_url(target)
                            else: page.go_back()
                            expect(page.locator(".project")).to_have_count(7)
                            assert page.locator(".projects").evaluate("e=>e.classList.contains('list')")==(mode=="Índice")
                            journeys.append({"engine":engine.name,"mode":mode,"route":route})
                    page.locator('#servicos a[href="servicos.html#arquitetura"]').click()
                    expect(page).to_have_url(__import__("re").compile("/servicos.html#arquitetura"))
                    page.go_back();page.locator('#convite a[href="contato.html"]').click()
                    expect(page).to_have_url(__import__("re").compile("/contato.html"))
                    journeys.append({"engine":engine.name,"mode":"index","route":"service-contact"})
                except Exception as exc:record_error(engine.name+"/projects",exc)
                finally:page.close()
                # Recheck motion alongside journeys.
                page=browser.new_page(viewport={"width":1366,"height":900},reduced_motion="no-preference")
                safe(page,url)
                try:
                    page.goto(url+"index.html")
                    page.locator("#obra5").evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})")
                    page.wait_for_function("()=>document.querySelector('#obra5').classList.contains('ex2-active')")
                    page.screenshot(path=str(out/f"{engine.name}-motion-active.png"))
                    page.emulate_media(reduced_motion="reduce")
                    page.wait_for_function("()=>!document.querySelector('#obra5').classList.contains('ex2-active')")
                    journeys.append({"engine":engine.name,"mode":"motion","route":"index.html"})
                except Exception as exc:record_error(engine.name+"/motion",exc)
                finally:page.close()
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
                    expect(page.locator("#mesa-investigacao")).to_be_visible()
                    expect(page.locator('.proofs a[href="#mesa-investigacao"]')).to_have_attribute("aria-current","true")
                    page.locator(".turn button").last.click()
                    expect(page.locator("#heranca")).to_be_visible()
                    expect(page.locator('.proofs a[href="#heranca"]')).to_have_attribute("aria-current","true")
                    page.locator(".turn button").last.click()
                    expect(page.locator("#floracao")).to_be_visible()
                    expect(page.locator('.proofs a[href="#floracao"]')).to_have_attribute("aria-current","true")
                    journeys.append({"engine":engine.name,"mode":"keyboard-contact-album","route":"index,contato,gravuras"})
                except Exception as exc: record_error(engine.name+"/journey",exc)
                finally: page.close()
                for route in routes:
                    page=browser.new_page(viewport={"width":320,"height":844},java_script_enabled=False,reduced_motion="reduce")
                    try:
                        safe(page,url); assert page.goto(url+route).ok
                        expect(page.locator("h1")).to_be_visible()
                        if route=="atlas.html":
                            nav=page.get_by_role("navigation",name="Neste estudo")
                            expect(nav).to_be_visible()
                            for href in ["#antologia","#metodo","#autoria"]:
                                expect(nav.locator(f'a[href="{href}"]')).to_be_visible()
                            expect(page.locator('#portfolio-return')).to_be_visible()
                            expect(page.locator('noscript li')).to_have_count(4)
                        else: expect(page.locator("#menu")).to_be_visible()
                        assert page.evaluate("document.documentElement.scrollWidth<=document.documentElement.clientWidth+1")
                        if route=="contato.html":
                            expect(page.locator("#whatsapp")).to_be_visible()
                            expect(page.locator("#instagram")).to_be_visible()
                            expect(page.locator("#roteiro")).to_be_hidden()
                    except Exception as exc: record_error(engine.name+"/no-js/"+route,exc)
                    finally: page.close()
                browser.close()
            chrome=pw.chromium.executable_path
        save()
        # Lighthouse only against the loopback static export, fresh sessions; no private media.
        for route in ([] if focal else ["index.html","atlas.html"]):
            for mode,count in [("mobile",3),("desktop",1)]:
                sample=[]
                for i in range(count):
                    target=out/f"lh-{route}-{mode}-{i+1}.json"
                    args=[str(lh),url+route,"--quiet","--only-categories=performance","--output=json",f"--output-path={target}","--chrome-flags=--headless --no-sandbox --disable-dev-shm-usage","--max-wait-for-load=45000"]
                    if mode=="desktop":args+=["--preset=desktop"]
                    try:
                        run(args,check=True,timeout=100,env={**os.environ,"CHROME_PATH":chrome})
                        report=json.loads(target.read_text())
                        if report.get("runtimeError"):raise RuntimeError(report["runtimeError"])
                        audits=report["audits"]
                        sample.append({"score":report["categories"]["performance"]["score"]*100,"lcp_ms":audits["largest-contentful-paint"]["numericValue"],"cls":audits["cumulative-layout-shift"]["numericValue"],"tbt_ms":audits["total-blocking-time"]["numericValue"]})
                    except Exception as exc:record_error(f"Lighthouse/{route}/{mode}/{i+1}",exc)
                if sample:performance.append({"route":route,"mode":mode,"samples":sample,"median":{k:median([x[k] for x in sample]) for k in sample[0]}})
                save()
    finally: server.shutdown()
save()
print("EX5 matrix rows",len(rows),"violations",len(findings),"manual review",len(incomplete),"failures",len(failures),"Lighthouse groups",len(performance))
assert not failures,failures
assert not findings,"Accessibility findings: review accessibility.json"
