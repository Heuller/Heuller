"""Export the static portfolio to a clean directory, without private media."""

from pathlib import Path
from shutil import copyfile
from sys import argv

site = Path(__file__).resolve().parents[1] / "site"
output = Path(argv[1])
if output.exists() and any(output.iterdir()):
    raise SystemExit("Use uma pasta de saída vazia.")
paths = [
    "index.html",
    "servicos.html",
    "sobre.html",
    "braghin.html",
    "jackeline.html",
    "gabi.html",
    "style.css",
    "inside.css",
    "ui.js",
    "exposicao.js",
    "flor.js",
    "flor.svg",
    "marca.svg",
    "gabi.svg",
    "braghin.svg",
    "jackeline.svg",
    "fonts/dm-sans.woff2",
    "fonts/OFL",
]
for path in paths:
    target = output / path
    target.parent.mkdir(exist_ok=True, parents=True)
    copyfile(site / path, target)
print(f"R14 • {len(paths)} arquivos • {output}")
