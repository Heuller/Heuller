"""Check the public portfolio against SEG2 without persisting contact data."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import re
import subprocess
import sys

manifest = {s[42:]: s[:40] for s in Path("SEG2.sha1").read_text().splitlines()}
if len(manifest) != 104:
    sys.exit("Inventário inesperado")
with TemporaryDirectory() as folder:
    root = Path(folder)
    media = root / "media"
    for name, uid in manifest.items():
        if not name.endswith((".woff2", ".webp", ".jpg")) and name != "contato.html":
            continue
        if not re.fullmatch(r"[a-z0-9./-]+", name) or ".." in name or name.startswith("/"):
            sys.exit("Caminho inválido")
        data = subprocess.check_output(["curl", "-fsS", "--max-time", "25", "--retry", "2",
                                        "https://heuller.vercel.app/" + name])
        if hashlib.sha1(data).hexdigest() != uid:
            sys.exit("Versão diferente de SEG2 em " + name)
        if name == "contato.html":
            cfg = root / "local.json"
            cfg.write_text(json.dumps({
                "whatsapp": re.search(rb"wa.me/([0-9]+)", data)[1].decode(),
                "instagram": re.search(rb"instagram.com/([a-zA-Z0-9._]+)", data)[1].decode()
            }))
            continue
        target = (Path("site") if name.endswith(".woff2") else media) / name
        if target.exists():
            if target.read_bytes() != data:
                sys.exit("Arquivo local diferente de SEG2 em " + name)
        else:
            target.parent.mkdir(exist_ok=True, parents=True)
            target.write_bytes(data)
    print("SEG4 26 binários confirmados", flush=True)
    out = root / "out"
    subprocess.run([sys.executable, "tools/portable.py", out, "--public-site",
                    "--private-media", media, "--contact", cfg], check=True)
    cfg.unlink()
    subprocess.run([sys.executable, "tools/check_seg2.py", out], check=True)
    subprocess.run([sys.executable, "tools/check_media.py", out], check=True)
