from pathlib import Path
import base64, hashlib, sys, json
root = Path(__file__).resolve().parents[1]
site = root / "site"
html = (site / "index.html").read_text(encoding="utf-8")
html = html.replace('<link rel="stylesheet" href="style.css">', '<style>' + (site / "style.css").read_text(encoding="utf-8") + '</style>')
html = html.replace('<script src="flor.js"></script>', '<script>' + (site / "flor.js").read_text(encoding="utf-8") + '</script>')
for line in (root / "ASSETS.sha256").read_text().splitlines():
    if not line.strip(): continue
    expected, name = line.split()
    raw = (site / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == expected, name
    mime = "font/woff2" if name.endswith(".woff2") else "image/webp"
    html = html.replace(name, "data:" + mime + ";base64," + base64.b64encode(raw).decode())
# Keep authentic interface screenshots as separate files with verified digests.
out = Path(sys.argv[1])
out.parent.mkdir(parents=True,exist_ok=True)
for a in json.loads((root / "CAPTURES.json").read_text()):
    raw = (site / a["name"]).read_bytes()
    assert hashlib.sha1(raw).hexdigest() == a["sha1"] and len(raw)==a["bytes"], a["name"]
    (out.parent / a["name"]).write_bytes(raw)
out.write_bytes(html.encode())
print(hashlib.sha256(html.encode()).hexdigest())
