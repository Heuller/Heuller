"""Export the static portfolio to a clean directory, excluding private media by default."""

from pathlib import Path
from shutil import copyfile
import argparse
from html import escape
from html.parser import HTMLParser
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
parser.add_argument("--public-site", action="store_true",
                    help="Gerar a edição indexável, apenas para publicação aprovada.")
args = parser.parse_args()
if args.public_site and not (args.contact and args.private_media):
    parser.error("A publicação requer os canais e as mídias autorizadas.")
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
    "nucleo.css", "percurso.css", "narrativa.css", "narrativa.js",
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
covers = ("braghin", "gabi", "jackeline")
if args.public_site:
    social = json.loads(Path(__file__).with_name("social.json").read_text())
    for asset in ("capas.css", "capas.js"):
        copyfile(site / asset, output / asset)
        paths.append(asset)
    for stem in covers:
        target = output / (stem + ".html")
        fragment = (site / f"capa-{stem}.html.inc").read_text()
        page, count = re.subn(r'<figure class="mount">.*?</figure>',
                              lambda _: fragment, target.read_text(), flags=re.S)
        if count != 1:
            raise SystemExit(f"Confira a figura de {stem}.")
        target.write_text(page)
    manifest = {line[42:]: line[:40] for line in
                (site.parent / "SEG2.sha1").read_text().splitlines()}
    images = [f"capa-{stem}.jpg" for stem in covers]
    images.extend(f"social/{page.stem}-v1.jpg" for page in sorted(output.glob("*.html")))
    for asset in images:
        src = args.private_media / asset
        if hashlib.sha1(src.read_bytes()).hexdigest() != manifest[asset]:
            raise SystemExit(f"Imagem diferente da referência de produção: {asset}")
        (output / asset).parent.mkdir(parents=True, exist_ok=True)
        copyfile(src, output / asset)
        paths.append(asset)


class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = self.description = ""
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self.in_title = True
        if tag == "meta" and dict(attrs).get("name") == "description":
            self.description = dict(attrs)["content"]

    def handle_data(self, data):
        if self.in_title:
            self.title += data

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False


origin = "https://heuller.vercel.app/"
urls = []
for name in sorted(output.glob("*.html")):
    source = name.read_text()
    head = Head()
    head.feed(source.split("</head>", 1)[0])
    if not head.title or not head.description or source.count("noindex,nofollow") != 1:
        raise SystemExit(f"Revisar os metadados de {name.name}")
    url = origin if name.name == "index.html" else origin + name.name
    urls.append(url)
    if args.public_site:
        source = source.replace("noindex,nofollow", "index,follow")
    tags = [f'<link rel="canonical" href="{url}">']
    for key, value in {
        "url": url, "type": "website", "locale": "pt_BR",
        "site_name": "Heuller Richard", "title": head.title,
        "description": head.description,
    }.items():
        tags.append(f'<meta property="og:{key}" content="{escape(value)}">')
    if args.public_site:
        image = origin + f"social/{name.stem}-v1.jpg"
        alt = social[name.stem]
        for key, value in {"image": image, "image:type": "image/jpeg",
                           "image:width": "1200", "image:height": "630",
                           "image:alt": alt}.items():
            tags.append(f'<meta property="og:{key}" content="{escape(value)}">')
        for key, value in {"card": "summary_large_image", "title": head.title,
                           "description": head.description, "image": image,
                           "image:alt": alt}.items():
            tags.append(f'<meta name="twitter:{key}" content="{escape(value)}">')
    else:
        tags.append('<meta name="twitter:card" content="summary">')
    if name.name == "index.html":
        person = {"@context": "https://schema.org", "@type": "Person",
                  "name": "Heuller Richard", "url": origin, "jobTitle": "Bibliotecário"}
        tags.append(f'<script type="application/ld+json">{json.dumps(person)}</script>')
    if args.public_site and name.stem in covers:
        tags.append('<link rel="stylesheet" href="capas.css"><script defer src="capas.js"></script>')
    name.write_text(source.replace("</head>", "\n".join(tags) + ("</head>" if args.public_site and name.stem in covers else "\n</head>"), 1))

if args.public_site:
    from xml.etree import ElementTree as ET
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for url in urls:
        ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = url
    ET.ElementTree(sitemap).write(output / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    (output / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {origin}sitemap.xml\n")
    verification = "googlefe5983b0b6768882.html"
    (output / verification).write_text("google-site-verification: " + verification)
    paths.extend(["robots.txt", "sitemap.xml", verification])
print(f"P0 • {len(paths)} arquivos • {output}")
