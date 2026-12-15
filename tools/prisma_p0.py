"""P0: real catalog and synthetic fourth/fifth projects in a temporary tree."""
from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copytree
import subprocess, sys
from project_registry import projects

root = Path(__file__).resolve().parents[1]
site = root / "site"
original = projects(site)
assert [x["route"] for x in original] == ["gabi.html", "braghin.html", "jackeline.html", "prisma.html"]
assert [x["motion"] for x in original] == ["gomo", "grao", "eco", "espectro"]
assert all(x["record"] for x in original[:3]) and not original[3]["record"]
with TemporaryDirectory() as tmp:
    temp = Path(tmp)
    copytree(site, temp / "site")
    copytree(root / "tools", temp / "tools")
    local = temp / "site"
    html = (local / "index.html").read_text()
    for n in (5, 6):
        slug = f"fixture-{n}"
        article = f'<article class="project" id="obra{n-1}"><a class="cover" href="{slug}.html" data-transition="{slug}" data-motion="static" data-assets="{slug}.css {slug}.js"><img src="{slug}.svg" alt=""></a><a class="study" href="{slug}.html">Fixture</a></article>'
        html = html.replace('<div class="projects">', '<div class="projects">' + article, 1)
        for ext in ("html", "svg", "css", "js"):
            (local / f"{slug}.{ext}").write_text("<svg xmlns='http://www.w3.org/2000/svg'/>" if ext == "svg" else "")
    (local / "index.html").write_text(html)
    entries = projects(local)
    assert len(entries) == 6
    assert all(not x["record"] for x in entries if x["route"].startswith("fixture"))
    out = temp / "export"
    subprocess.run([sys.executable, str(temp / "tools/portable.py"), str(out)], check=True)
    for n in (5, 6):
        for ext in ("html", "svg", "css", "js"):
            assert (out / f"fixture-{n}.{ext}").is_file()
    assert not (out / "torta-frutas.webp").exists()
    (local / "fixture-6.svg").unlink()
    try:
        projects(local)
    except ValueError:
        pass
    else:
        raise AssertionError("missing asset accepted")
print("P0: catalog, 6 entries, export, missing asset and private-media exclusion OK")
