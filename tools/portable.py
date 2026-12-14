"""Export the static portfolio to a clean directory, excluding private media by default."""

from pathlib import Path
from shutil import copyfile
import argparse
import hashlib
import json
import re

site = Path(__file__).resolve().parents[1] / "site"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("output", type=Path)
parser.add_argument(
    "--private-media",
    type=Path,
    help="Diretório dos originais, só para prévia protegida fora do repositório.",
)
args = parser.parse_args()
output = args.output.resolve()
if args.private_media:
    if output.is_relative_to(site.parent):
        raise SystemExit("Exporte materiais de arquivo fora do repositório.")
    captures = json.loads((site.parent / "CAPTURES.json").read_text())
    for item in captures:
        data = (args.private_media / item["name"]).read_bytes()
        if (
            len(data) != item["bytes"]
            or hashlib.sha1(data).hexdigest() != item["sha1"]
            or ("sha256" in item and hashlib.sha256(data).hexdigest() != item["sha256"])
        ):
            raise SystemExit(f"Captura não confere: {item['name']}")
    photo = "torta-frutas.webp"
    digest = hashlib.sha256((args.private_media / photo).read_bytes()).hexdigest()
    if (
        f"{digest}  {photo}"
        not in (site.parent / "ASSETS.sha256").read_text().splitlines()
    ):
        raise SystemExit("Fotografia não confere.")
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
    "inside.js",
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
if args.private_media:
    for page in ("gabi", "braghin", "jackeline"):
        path = output / (page + ".html")
        source = path.read_text()
        marker = re.compile(r'<template id="registro"\s*>')
        if len(marker.findall(source)) != 1 or source.count("</template>") != 1:
            raise SystemExit(f"Registro ausente ou ambíguo em {page}.")
        path.write_text(marker.sub("", source).replace("</template>", ""))
    for name in [photo] + [item["name"] for item in captures]:
        copyfile(args.private_media / name, output / name)
        paths.append(name)
print(f"R15 • {len(paths)} arquivos • {output}")
