from playwright.sync_api import sync_playwright
from pathlib import Path
import sys, shutil, os

base = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8070/"
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=shutil.which("chromium"))
    errors = []

    def page(**params):
        p = b.new_page(**params)
        p.set_default_timeout(4500)
        p.on("pageerror", lambda e: errors.append(str(e)))
        p.on(
            "response",
            lambda r: errors.append((r.status, r.url)) if r.status >= 400 else None,
        )
        return p

    p = page(reduced_motion="reduce")
    pages = {}
    links = set()
    for f in sorted(Path("site").glob("*.html")):
        p.goto(base + f.name)
        pages[f.name] = p.locator("[id]").evaluate_all("ns=>ns.map(n=>n.id)")
        assert len(set(pages[f.name])) == len(pages[f.name])
        for link in p.locator("a").evaluate_all(
            'ns=>ns.map(n=>n.getAttribute("href"))'
        ):
            if not link.startswith("https:"):
                dest, _, frag = link.partition("#")
                links.add((dest.partition("?")[0] or f.name, frag))
        p.evaluate("document.fonts.ready")
        for w in [320, 360, 390, 430, 600, 760, 768, 1024, 1280, 1440, 1920]:
            p.set_viewport_size({"width": w, "height": 850})
            dims = p.evaluate(
                """()=>[document.documentElement.scrollWidth,document.querySelector('h1').offsetHeight/parseFloat(getComputedStyle(document.querySelector('h1')).lineHeight)]"""
            )
            if dims[0] > w or (f.name == "index.html" and dims[1] > 3.1):
                errors.append((f.name, w, dims))
            if os.getenv("AXE_JS") and w in (390, 1280):
                p.add_script_tag(path=os.environ["AXE_JS"])
                issues = p.evaluate(
                    """async()=> (await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}})).violations.map(v=>[v.id,v.nodes.map(n=>n.target)])"""
                )
                if issues:
                    errors.append(("axe", f.name, w, issues))
        print(f.name, "checked")
    for name, frag in links:
        assert name in pages and (not frag or frag in pages[name]), (name, frag)
    print(len(links), "link targets")
    p.set_viewport_size({"width": 390, "height": 844})
    p.goto(base + "index.html")
    assert p.locator(".replay").is_hidden()
    p.locator(".toggle").click()
    p.keyboard.press("Tab")
    assert p.locator("#menu a").first.evaluate("n=>document.activeElement==n")
    p.keyboard.press("Escape")
    assert p.locator("#menu").is_hidden()
    p.locator(".toggle").click()
    p.locator("#menu a").nth(1).click()
    assert p.url.endswith("#projetos")
    p.get_by_role("button", name="Índice", exact=True).click()
    assert p.locator(".projects.list").is_visible()
    p.get_by_role("button", name="Exposição", exact=True).click()
    p.locator("#obra2 .study").click()
    assert p.url.endswith("jackeline.html")
    p.locator(".theme").click()
    p.locator(".wordmark").first.click()
    assert p.locator("html.dark").count()
    p.get_by_role("tab", name="Organizar").click()
    assert "Que caminho" in p.get_by_role("tabpanel").inner_text()
    p = page(viewport={"width": 1440, "height": 960})
    p.goto(base + "index.html")
    p.wait_for_selector(".live canvas")
    sig = 'document.querySelector("canvas").toDataURL()'
    a = p.evaluate(sig)
    p.wait_for_timeout(3500)
    z = p.evaluate(sig)
    assert a != z
    p.locator(".replay").click()
    p.wait_for_timeout(200)
    assert p.evaluate(sig) != z
    p.locator(".instrument").press("Enter")
    p.mouse.move(1220, 380)
    p.wait_for_timeout(500)
    assert p.evaluate(sig) != z
    p.locator(".theme").click()
    p.wait_for_timeout(3500)
    p = page(java_script_enabled=False, viewport={"width": 320, "height": 740})
    p.goto(base + "index.html")
    assert (
        p.locator(".instrument img").evaluate("n=>n.naturalWidth>0")
        and p.locator("#menu").is_visible()
    )
    print("errors", errors)
    assert not errors
