from pathlib import Path
import base64, hashlib, sys
root = Path(__file__).resolve().parents[1]
site = root / "site"
html = (site / "index.html").read_text(encoding="utf-8")
html = html.replace('<link rel="stylesheet" href="style.css">', '<style>' + (site / "style.css").read_text(encoding="utf-8") + '</style>')
html = html.replace('<script src="flor.js"></script>', '<script>' + (site / "flor.js").read_text(encoding="utf-8") + '</script>')
for line in (root / "ASSETS.sha256").read_text().splitlines():
    expected, name = line.split()
    raw = (site / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == expected, name
    mime = "font/woff2" if name.endswith(".woff2") else "image/webp"
    html = html.replace(name, "data:" + mime + ";base64," + base64.b64encode(raw).decode())
expected = "1b6e12aa81157d3fe04e2815bbeff8c69e17bb414886ef16d878538d85b510a3"
assert hashlib.sha256(html.encode()).hexdigest() == expected
Path(sys.argv[1]).write_bytes(html.encode())
