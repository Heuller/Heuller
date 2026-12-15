"""Export the static portfolio to a clean directory, excluding private media by default."""

from pathlib import Path
from shutil import copyfile
import argparse
import hashlib
import json
import re
from project_registry import projects

site = Path(__file__).resolve().parents[1] / "site"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("output", type=Path)
parser.add_argument(
    "--private-media",
    type=Path,
    help="Originais autorizados para o portfólio. Exportar fora do repositório.",
)
parser.add_argument(
    "--contact", type=Path, help="JSON com os canais autorizados, fora do repositório."
)
args = parser.parse_args()
output = args.output.resolve()
channels = ""
if args.contact:
    if output.is_relative_to(site.parent) or args.contact.resolve().is_relative_to(
        site.parent
    ):
        raise SystemExit("Mantenha a configuração e a exportação fora do repositório.")
    config = json.loads(args.contact.read_text())
    phone = config["whatsapp"]
    handle = config["instagram"]
    if not re.fullmatch(r"55[1-9][0-9]9[0-9]{8}", phone) or not re.fullmatch(
        r"[a-zA-Z0-9._]{1,30}", handle
    ):
        raise SystemExit("Confira os canais de contato.")
    number = f"+55 ({phone[2:4]}) {phone[4:9]}-{phone[9:]}"
    icon = '<svg class="icon" aria-hidden="true" viewBox="0 0 24 24"><path d="M4 20 20 4M5 4h15v15"/></svg>'
    channels = f"""<div class="channels">
    <div class="direct"><a id="whatsapp" href="https://wa.me/{phone}" target="_blank" rel="noopener noreferrer"><strong>WhatsApp {icon}</strong> <span id="number">{number}</span></a>
    <button id="copy-number" hidden>Copiar número</button></div>
    <p id="number-status" role="status"></p>
    <a id="instagram" href="https://www.instagram.com/{handle}/" target="_blank" rel="noopener noreferrer"><strong>Instagram {icon}</strong> <span>@{handle}</span></a>
    </div>"""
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
studies = projects(site)
paths = [
    "index.html",
    "gravuras.html",
    "gravuras.css",
    "gravuras.js",
    "camadas.svg",
    "intervalo.svg",
    "correio.svg",
    "envelope.svg",
    "corte.svg",
    "contato.html",
    "contato.css",
    "contato.js",
    "correio.js",
    "servicos.html",
    "oficina.css",
    "sobre.html",
    "pratica.css",
    "style.css",
    "tintas.css",
    "inside.css",
    "estudos.css",
    "fonts/anton/anton.woff2",
    "fonts/anton/OFL",
    "fonts/instrument/instrument.woff2",
    "fonts/instrument/italic.woff2",
    "fonts/instrument/OFL",
    "inside.js",
    "ui.js",
    "noite.css",
    "noite.js",
    "exposicao.js",
    "flor.js",
    "flor.svg",
    "voo.svg",
    "maracuja.svg",
    "marca.svg",
    "fonts/dm-sans.woff2",
    "fonts/OFL",
]
for study in studies:
    paths.extend([study["route"], study["cover"], *study["assets"]])
paths = list(dict.fromkeys(paths))
for path in paths:
    target = output / path
    target.parent.mkdir(exist_ok=True, parents=True)
    if path == "contato.html" and channels:
        template = (site / path).read_text()
        if template.count("<!-- canais -->") != 1:
            raise SystemExit("Verifique o espaço de contato no HTML.")
        target.write_text(template.replace("<!-- canais -->", channels))
    else:
        copyfile(site / path, target)
if args.private_media:
    for study in studies:
        if not study["record"]:
            continue
        page = study["route"]
        path = output / page
        source = path.read_text()
        marker = re.compile(r'<template id="registro"\s*>')
        if len(marker.findall(source)) != 1 or source.count("</template>") != 1:
            raise SystemExit(f"Registro ausente ou ambíguo em {page}.")
        path.write_text(marker.sub("", source).replace("</template>", ""))
    for name in [photo] + [item["name"] for item in captures]:
        copyfile(args.private_media / name, output / name)
        paths.append(name)
print(f"P0 • {len(paths)} arquivos • {output}")
