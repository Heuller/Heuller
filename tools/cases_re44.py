"""RE4.4: editorial delta and regressions, media-free export only."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run, check_output
from threading import Thread
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright, expect
import re, sys
root=Path(__file__).resolve().parents[1]
out=root/"re44-evidence"
out.mkdir(exist_ok=True)
base="582dda470722d64c00f543d2d30da2258e89eee3"
routes={"gabi.html":"gabi.svg","braghin.html":"braghin.svg","jackeline.html":"jackeline.svg"}
for route in routes:
    path="site/"+route
    before=check_output(["git","show",base+":"+path],cwd=root).decode()
    after=(root/path).read_text()
    for pattern in [r'<template id="registro"[\s\S]*?</template>',r'<svg\b[\s\S]*?</svg>',r'href="[^"]+"',r'src="[^"]+"']:
        assert re.findall(pattern,before)==re.findall(pattern,after),(route,pattern)
    assert "Concebi e desenvolvi" in after
with TemporaryDirectory() as d, TemporaryDirectory() as baseline:
    run(["python",str(root/"tools/portable.py"),d],check=True)
    run(["git","worktree","add","--detach",baseline,base],cwd=root,check=True)
    try:
        old=Path(baseline)/"export"
        run(["python",str(Path(baseline)/"tools/portable.py"),str(old)],check=True)
        servers=[]
        for directory in [str(old),d]:
            srv=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=directory))
            Thread(target=srv.serve_forever,daemon=True).start()
            servers.append(srv)
        urls=[f"http://127.0.0.1:{s.server_port}/" for s in servers]
        try:
            with sync_playwright() as pw:
                b=pw.chromium.launch()
                for variant,url in zip(["before","after"],urls):
                    for route in routes:
                        for width in ([390,1366] if variant=="before" else [320,360,390,430,768,1366]):
                            for dark in [False,True]:
                                page=b.new_page(viewport={"width":width,"height":900},is_mobile=width<=430,has_touch=width<=430,reduced_motion="reduce")
                                page.add_init_script("localStorage.setItem('theme','"+("dark" if dark else "light")+"')")
                                errors=[]; http=[]
                                page.on("pageerror",lambda e:errors.append(str(e)))
                                page.on("response",lambda r:http.append((r.status,r.url)) if r.status>=400 else None)
                                assert page.goto(url+route).ok
                                page.evaluate("document.fonts.ready")
                                assert page.locator("h1").count()==1
                                assert page.evaluate("document.documentElement.scrollWidth<=document.documentElement.clientWidth+1"),(route,width,dark)
                                assert page.evaluate("Math.abs(visualViewport.width-document.documentElement.clientWidth)<=1"),(route,width,dark)
                                assert page.locator(".case-visual img").get_attribute("src")==routes[route]
                                assert not errors and not http,(route,width,dark,errors,http)
                                if variant=="after":
                                    assert "Concebi e desenvolvi" in page.locator(".opening-case .lead").inner_text()
                                    assert page.locator(".release p").is_visible()
                                    page.locator(".case-links a[href='#contexto']").click()
                                    expect(page.locator("#contexto")).to_be_in_viewport()
                                    if route=="braghin.html":
                                        page.get_by_role("radio",name="Pela bebida").check()
                                        expect(page.locator(".by-drink")).to_be_visible()
                                        expect(page.locator(".by-service")).to_be_hidden()
                                    page.evaluate("window.scrollTo(0,0)")
                                if width in [390,1366]:
                                    page.screenshot(path=str(out/f"{variant}-{route}-{width}-{dark}-fold.png"))
                                    page.screenshot(path=str(out/f"{variant}-{route}-{width}-{dark}-full.png"),full_page=True)
                                page.close()
                for route in routes:
                    page=b.new_page(viewport={"width":390,"height":844},java_script_enabled=False,reduced_motion="reduce")
                    assert page.goto(urls[1]+route).ok
                    expect(page.locator(".opening-case .lead")).to_be_visible()
                    page.locator(".case-links a[href='#contexto']").press("Enter")
                    expect(page.locator("#contexto")).to_be_in_viewport()
                    page.close()
                b.close()
        finally:
            for srv in servers: srv.shutdown()
    finally:
        run(["git","worktree","remove","--force",baseline],cwd=root,check=True)
print("RE4.4: media-free before/after, three cases, static invariants, navigation passed")
