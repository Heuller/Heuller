"""Final regression, static link audit, responsive layout, accessibility and performance evidence."""
from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from functools import partial
from threading import Thread
from urllib.parse import urlsplit,unquote
from playwright.sync_api import sync_playwright,expect
import subprocess,sys,json,re,gzip,os,io
from PIL import Image, ImageChops
root=Path(__file__).resolve().parents[1]
evidence=root/"p6-evidence";evidence.mkdir(exist_ok=True)
assert (root/"site/prisma.svg").read_bytes()==(root/"experimentos/prisma-p11/hibrido.svg").read_bytes()
with TemporaryDirectory() as temp:
    out=Path(temp)/"export"
    subprocess.run([sys.executable,str(root/"tools/portable.py"),str(out)],check=True)
    assert not list(out.glob("prisma-p*"))
    paths=sorted(p.name for p in out.glob("*.html"))
    assert paths==["braghin.html","contato.html","gabi.html","gravuras.html","index.html","jackeline.html","prisma.html","servicos.html","sobre.html"],paths
    assets=[p for p in out.rglob("*") if p.is_file()]
    sizes={str(p.relative_to(out)):{"raw":p.stat().st_size,"gzip":len(gzip.compress(p.read_bytes(),mtime=0))} for p in assets}
    assert sum(sizes[x]["gzip"] for x in ("prisma-lab.js","prisma-motion.js","prisma-scene.js"))<16000
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(out)))
    worker=Thread(target=server.serve_forever,daemon=True);worker.start()
    base=f"http://127.0.0.1:{server.server_port}/"
    issues=[];metrics=[];links=set();ids={};failures=[]
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch()
            for name in paths:
                for dark in (False,True):
                    page=browser.new_page(viewport={"width":390,"height":844},reduced_motion="reduce")
                    page.add_init_script("localStorage.setItem('theme','"+("dark" if dark else "light")+"')")
                    page.set_default_timeout(8000)
                    errors=[];http_errors=[]
                    page.on("pageerror",lambda e:errors.append(str(e)))
                    page.on("response",lambda r:http_errors.append((r.status,urlsplit(r.url).path)) if r.status>=400 else None)
                    page.goto(base+name,wait_until="load")
                    page.evaluate("document.fonts.ready")
                    assert page.locator("meta[name=robots]").get_attribute("content")=="noindex,nofollow"
                    assert page.locator("h1").count()==1
                    assert page.locator("html").get_attribute("lang")=="pt-BR"
                    assert page.locator("html.dark").count()==int(dark)
                    current_ids=page.locator("[id]").evaluate_all("ns=>ns.map(n=>n.id)")
                    if not dark:
                        ids[name]=set(current_ids)
                        links.update((name,x) for x in page.locator("a[href]").evaluate_all("els=>els.map(e=>e.getAttribute('href'))"))
                    duplicates=sorted({x for x in current_ids if current_ids.count(x)>1})
                    if duplicates:failures.append((name,"duplicate ids",duplicates))
                    for width in (320,390,768,1024,1366,1920):
                        page.set_viewport_size({"width":width,"height":844})
                        page.evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
                        actual=page.evaluate("document.documentElement.scrollWidth")
                        if actual>width:failures.append((name,dark,width,"overflow",actual))
                    page.set_viewport_size({"width":390,"height":844})
                    if os.getenv("AXE_JS"):
                        page.add_script_tag(path=os.environ["AXE_JS"])
                        for width in (390,1366):
                            page.set_viewport_size({"width":width,"height":844})
                            # Run WCAG checks on actual page, including loaded controls.
                            report=page.evaluate("""async()=> (await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}})).violations.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary}))}))""")
                            for v in report:issues.append({"page":name,"dark":dark,"width":width,**v})
                    if name=="prisma.html":
                        page.evaluate("Promise.race([Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode()})).then(()=>true),new Promise((_,reject)=>setTimeout(()=>reject(new Error('image decode timeout')),10000))])")
                        page.locator(".prisma-opening").screenshot(path=str(evidence/f"prisma-{dark}.png"))
                        for selector in (".prisma-authorship",".prisma-specimen","#laboratorio","#atlas-interativo","#decisao-interativa","#convite"):
                            page.locator(selector).screenshot(path=str(evidence/f"{selector[1:]}-{dark}.png"))
                    metrics.append({"page":name,"dark":dark,**page.evaluate("""()=>{let n=performance.getEntriesByType('navigation')[0];return {dcl_ms:Math.round(n.domContentLoadedEventEnd),load_ms:Math.round(n.loadEventEnd),resources:performance.getEntriesByType('resource').length,decoded_bytes:performance.getEntriesByType('resource').reduce((s,e)=>s+e.decodedBodySize,0)}}""")})
                    if errors or http_errors:failures.append((name,dark,errors,http_errors))
                    page.close()
                print("Checked",name,flush=True)
            for name,href in sorted(links):
                u=urlsplit(href)
                if u.scheme or u.netloc:continue
                dest=unquote(u.path) or name
                frag=unquote(u.fragment)
                if dest not in ids or (frag and frag not in ids[dest]):failures.append((name,"broken link",href))
            # No page CSS, overlays, duplicate IDs or responsive changes in this pixel harness.
            p=browser.new_page(viewport={"width":800,"height":600},device_scale_factor=1,reduced_motion="no-preference")
            source=(root/"site/prisma.svg").read_text()
            p.set_content("<!doctype html><html><body style='margin:0;background:#064c38'><div id='qa-stage' style='width:800px;height:600px'>"+source+"</div></body></html>")
            p.add_script_tag(path=str(root/"site/prisma-motion.js"))
            p.evaluate("""()=>{const svg=document.querySelector('#qa-stage svg');svg.style.cssText='display:block;width:800px;height:600px';window.qaEffects=[];window.qaPlay=()=>{window.qaEffects.forEach(a=>a.cancel());window.qaEffects=[];window.espectroGyro(svg,(n,f,d,delay,easing)=>{const a=n.animate(f,{duration:d,delay,easing,fill:'backwards'});a.onfinish=()=>a.cancel();window.qaEffects.push(a);});};}""")
            stage=p.locator("#qa-stage")
            snapshot="el=>[...el.querySelectorAll('*')].map(n=>{let s=getComputedStyle(n);return [s.transform,s.opacity,s.strokeDasharray,s.strokeDashoffset,s.transformOrigin,s.transformBox]})"
            def settle():
                p.evaluate("document.fonts.ready.then(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))))")
            settle()
            still=stage.screenshot(path=str(evidence/"gyro-before.png"))
            static=stage.evaluate(snapshot)
            def compare(name):
                settle()
                actual=stage.screenshot(path=str(evidence/("gyro-"+name+".png")))
                x=Image.open(io.BytesIO(still)).convert("RGB")
                y=Image.open(io.BytesIO(actual)).convert("RGB")
                diff=ImageChops.difference(x,y)
                count=sum(1 for px in diff.getdata() if any(px))
                if count:diff.save(evidence/("gyro-diff-"+name+".png"))
                print("Gyro",name,"different pixels:",count,"of",x.width*x.height,flush=True)
                if count or stage.evaluate(snapshot)!=static:failures.append(("gyro",name,"pixel or computed state divergence",count))
            p.evaluate("qaPlay()")
            p.wait_for_function("document.querySelector('#qa-stage').getAnimations({subtree:true}).length>20")
            p.wait_for_function("!document.querySelector('#qa-stage').getAnimations({subtree:true}).length")
            compare("natural-end")
            p.evaluate("qaPlay()")
            p.wait_for_function("document.querySelector('#qa-stage').getAnimations({subtree:true}).length>20")
            p.evaluate("qaEffects.forEach(a=>a.cancel())")
            compare("cancelled")
            p.close()
            p=browser.new_page(viewport={"width":900,"height":760},reduced_motion="no-preference")
            p.goto(base+"prisma.html")
            expect(p.locator("#espectro-replay")).to_be_visible()
            p.locator("#espectro-replay").click()
            p.wait_for_function("document.querySelector('#espectro-stage svg').getAnimations({subtree:true}).length>20")
            p.emulate_media(reduced_motion="reduce")
            expect(p.locator("#espectro-replay")).to_be_hidden()
            assert p.locator("#espectro-stage svg").evaluate("el=>el.getAnimations({subtree:true}).length")==0
            p.close()
            p=browser.new_page(java_script_enabled=False,viewport={"width":320,"height":844})
            for name in paths:
                p.goto(base+name)
                assert p.locator("h1").is_visible()
                assert p.evaluate("document.documentElement.scrollWidth<=innerWidth"),(name,"no JS")
            browser.close()
        print("P6:",len(paths),"pages,",len(links),"internal/external anchors,",len(paths)*2*6,"layout combinations",flush=True)
        print("P6 axe violations:",json.dumps(issues,ensure_ascii=False),flush=True)
        print("P6 local metrics:",json.dumps(metrics,ensure_ascii=False),flush=True)
        print("P6 scripts gzip:",{x:sizes[x]["gzip"] for x in ("prisma-lab.js","prisma-motion.js","prisma-scene.js")},flush=True)
        print("P6 functional failures:",failures,flush=True)
        assert not failures,failures
        assert not issues,issues
    finally:
        (evidence/"audit.json").write_text(json.dumps({"sizes":sizes,"metrics":metrics,"axe":issues,"failures":failures},ensure_ascii=False,indent=2))
        server.shutdown();server.server_close();worker.join()
