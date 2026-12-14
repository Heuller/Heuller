from pathlib import Path
import base64, hashlib, sys, json
root = Path(__file__).resolve().parents[1]
site = root / "site"
out = Path(sys.argv[1])
out.mkdir(parents=True,exist_ok=True)
html = (site / "index.html").read_text(encoding="utf-8")
css = (site / "case.css").read_text(encoding="utf-8")
service_css = (site / "services.css").read_text(encoding="utf-8")
about_css = (site / "about.css").read_text(encoding="utf-8")
html = html.replace('<link rel="stylesheet" href="style.css">','<style>'+ (site / "style.css").read_text(encoding="utf-8")+'</style>').replace('<script src="flor.js"></script>','<script>'+ (site / "flor.js").read_text(encoding="utf-8")+'</script>')
for line in (root / "ASSETS.sha256").read_text().splitlines():
    if not line.strip(): continue
    expected,name = line.split()
    raw = (site / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == expected, name
    mime = "font/woff2" if name.endswith(".woff2") else "image/webp"
    data = "data:"+mime+";base64,"+base64.b64encode(raw).decode()
    html = html.replace(name,data)
    if name.endswith(".woff2"):
        css = css.replace(name,data)
        service_css = service_css.replace(name,data)
        about_css = about_css.replace(name,data)
    else: (out/name).write_bytes(raw)
for a in json.loads((root/"CAPTURES.json").read_text()):
    raw = (site/a["name"]).read_bytes()
    assert hashlib.sha1(raw).hexdigest() == a["sha1"] and len(raw)==a["bytes"], a["name"]
    (out/a["name"]).write_bytes(raw)
(out/"index.html").write_text(html,encoding="utf-8")
(out/"case.css").write_text(css,encoding="utf-8")
(out/"services.css").write_text(service_css,encoding="utf-8")
(out/"about.css").write_text(about_css,encoding="utf-8")
for doc in json.loads((root/"DOCUMENTS.json").read_text()):
    raw = (site/doc["name"]).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == doc["sha256"] and len(raw)==doc["bytes"], doc["name"]
    (out/doc["name"]).write_bytes(raw)
for name in ("gabi.html","braghin.html","jackeline.html","servicos.html","sobre.html"):
    (out/name).write_bytes((site/name).read_bytes())
print("R12 built; keep output private until rights confirmed")
