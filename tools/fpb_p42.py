from pathlib import Path
from tempfile import TemporaryDirectory
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from playwright.sync_api import sync_playwright,expect
import subprocess,sys,json,os
root=Path(__file__).resolve().parents[1]
assert (root/"site/fpb.svg").read_bytes()==(root/"experimentos/fpb-p23/mesa.svg").read_bytes()
evidence=root/"fpb-p42-evidence";evidence.mkdir(exist_ok=True)
axe=Path(os.environ.get("AXE_JS","node_modules/axe-core/axe.min.js"))
results=[]
with TemporaryDirectory() as t:
    out=Path(t)/"site"
    subprocess.run([sys.executable,str(root/"tools/portable.py"),str(out)],check=True)
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(out)))
    worker=Thread(target=server.serve_forever,daemon=True);worker.start()
    base=f"http://127.0.0.1:{server.server_port}/"
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch()
            for w in (320,360,390,430,768,1366):
                page=browser.new_page(viewport={"width":w,"height":900},color_scheme="light",reduced_motion="reduce",device_scale_factor=2 if w in (360,390) else 1)
                page.set_default_timeout(9000)
                errors=[];page.on("pageerror",lambda e:errors.append(str(e)))
                page.goto(base+"fpb.html")
                expect(page.locator(".fpb-chapter")).to_have_count(8)
                expect(page.locator("[data-author=oficio]")).to_be_visible()
                expect(page.locator("figure[data-figure=lacuna]")).to_be_visible()
                expect(page.locator(".fpb-opening")).to_have_attribute("data-layout","prancha")
                page.evaluate("document.fonts.ready")
                for dark in (False,True):
                    if dark:page.locator(".theme").click()
                    for n in ("memoria","territorio","cultura","poder","trabalho","saberes"):
                        page.locator(f"#lentes-interativas button[data-lens={n}]").click()
                        expect(page.locator(f"[data-lens-panel={n}]")).to_be_visible()
                        expect(page.locator(".fpb-lens-panel:visible")).to_have_count(1)
                        expect(page.locator(f"#lentes-interativas button[data-lens={n}]")).to_have_attribute("aria-pressed","true")
                    page.locator("[data-lens-panel=saberes] [data-lens-link=memoria]").click()
                    expect(page.locator("#lentes-interativas button[data-lens=memoria]")).to_be_focused()
                    page.locator("button[data-lens=poder]").click()
                    for n in ("receita","inventario","relato","estatistica"):
                        page.locator(f"button[data-source-choice={n}]").click()
                        expect(page.locator(f".fpb-source-panel[data-source={n}]")).to_be_visible()
                        expect(page.locator(".fpb-source-panel:visible")).to_have_count(1)
                        page.locator(f".fpb-source-panel[data-source={n}] summary").click()
                        expect(page.locator(f".fpb-source-panel[data-source={n}] details")).to_have_attribute("open","")
                    page.locator("button[data-source-choice=receita]").click()
                    page.locator("#fpb-archive-reset").click()
                    expect(page.locator(".fpb-topic:visible")).to_have_count(12)
                    page.locator("#fpb-lens-filter").select_option("poder")
                    expect(page.locator(".fpb-topic:visible")).to_have_count(2)
                    page.locator("#fpb-source-filter").select_option("estatistica")
                    expect(page.locator(".fpb-topic:visible")).to_have_count(1)
                    page.locator("#fpb-query").fill("inexistente")
                    expect(page.locator("#fpb-empty")).to_be_visible()
                    page.locator("#fpb-archive-reset").click()
                    expect(page.locator(".fpb-topic:visible")).to_have_count(12)
                    page.locator("#fpb-query").fill("farinha")
                    expect(page.locator(".fpb-topic:visible")).to_have_count(1)
                    page.locator("[data-topic=T02] summary").click()
                    expect(page.locator("[data-topic=T02] details")).to_have_attribute("open","")
                    expect(page.locator("[data-topic=T02] [data-topic-source]")).to_be_visible()
                    page.locator("[data-topic=T02] [data-topic-source]").click()
                    expect(page.locator("button[data-source-choice=inventario]")).to_have_attribute("aria-pressed","true")
                    expect(page.locator("button[data-source-choice=inventario]")).to_be_focused()
                    page.locator("#fpb-archive-reset").click()
                    page.locator("button[data-source-choice=receita]").click()
                    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"),(w,dark)
                    geometry=page.evaluate("""()=>{const failures=[];for(const el of document.querySelectorAll('.fpb-step-num')){if(!el.getClientRects().length)continue;const r=document.createRange();r.selectNodeContents(el);const rects=[...r.getClientRects()];if(rects.length!==1||rects[0].width>el.clientWidth+1)failures.push(['numeral',el.textContent,rects.length,el.clientWidth]);}for(const el of document.querySelectorAll('[data-fit-box]')){if(!el.getClientRects().length)continue;const [x,y,w,h]=el.dataset.fitBox.split(',').map(Number),b=el.getBBox();if(b.x<x-1||b.y<y-1||b.x+b.width>x+w+1||b.y+b.height>y+h+1)failures.push(['svg label',el.textContent,[b.x,b.y,b.width,b.height],[x,y,w,h]])}return failures}""")
                    assert not geometry,(w,dark,geometry)
                    small=page.evaluate("""()=>[...document.querySelectorAll('.fpb-instrument button')].filter(e=>e.getClientRects().length&&e.getBoundingClientRect().height<43.5).map(e=>[e.textContent,e.getBoundingClientRect().height])""")
                    assert not small,small
                    if w in (390,1366):
                        for n in ("lentes-interativas","fonte-narrativa","arquivo-temas"):
                            page.locator("#"+n).screenshot(path=str(evidence/f"{n}-{w}-{dark}.png"))
                        page.locator("[data-topic=T01] summary").click()
                        page.locator("[data-topic=T01]").screenshot(path=str(evidence/f"ficha-aberta-{w}-{dark}.png"))
                        page.locator("[data-topic=T01] summary").click()
                        for name in ("pergunta","disciplinas"):
                            page.locator("section[aria-labelledby="+name+"] .fpb-plate").screenshot(path=str(evidence/f"{name}-{w}-{dark}.png"))
                    if axe.is_file() and w in (390,1366):
                        page.add_script_tag(path=str(axe.resolve()))
                        findings=page.evaluate("""async()=>{let r=await axe.run({include:[['#lentes-interativas'],['#fonte-narrativa'],['#arquivo-temas']]},{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}});return r.violations.map(v=>({id:v.id,nodes:v.nodes.map(n=>n.target)}))}""")
                        results.append({"width":w,"dark":dark,"axe":findings})
                        print(results[-1],flush=True)
                        assert not findings,findings
                assert not errors,errors
                print(w,"light/dark full journeys OK",flush=True)
                page.close()
            page=browser.new_page(java_script_enabled=False,viewport={"width":320,"height":900})
            page.goto(base+"fpb.html")
            expect(page.locator(".fpb-topic:visible")).to_have_count(12)
            expect(page.locator("[data-lens-panel=memoria]")).to_be_visible()
            expect(page.locator(".fpb-source-panel[data-source=receita]")).to_be_visible()
            expect(page.locator(".fpb-archive-controls")).to_be_hidden()
            page.locator("[data-topic=T02] summary").click()
            expect(page.locator("[data-topic=T02] .fpb-topic-question")).to_be_visible()
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
            browser.close()
    finally:
        (evidence/"axe.json").write_text(json.dumps(results,indent=2))
        server.shutdown();server.server_close();worker.join()
print("P4.2: five widths, two themes, all states, 44px targets, archive links, no JS, scoped axe")
