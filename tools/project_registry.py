"""Read project metadata from the static home; no runtime JSON dependency."""
from html.parser import HTMLParser
from pathlib import Path
import re

class Catalog(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []
        self.item = None
        self.cover = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = a.get("class", "").split()
        if tag == "article" and "project" in classes:
            self.item = {"id": a.get("id"), "route": None, "cover": None,
                         "assets": [], "record": False, "motion": "", "transition": ""}
            self.items.append(self.item)
        if not self.item:
            return
        if tag == "a" and "cover" in classes:
            self.cover = True
            self.item.update(route=a.get("href"), assets=a.get("data-assets", "").split(),
                             record=a.get("data-record") == "true",
                             motion=a.get("data-motion", ""), transition=a.get("data-transition", ""))
        elif tag == "img" and self.cover:
            self.item["cover"] = a.get("src")

    def handle_endtag(self, tag):
        if tag == "a":
            self.cover = False
        if tag == "article":
            self.item = None

def projects(site):
    parser = Catalog()
    parser.feed((site / "index.html").read_text())
    ids, routes, names = set(), set(), set()
    for item in parser.items:
        for key, seen in [("id", ids), ("route", routes), ("transition", names)]:
            value = item[key]
            if not value or value in seen:
                raise ValueError(f"Projeto sem {key} único: {item}")
            seen.add(value)
        if not re.fullmatch(r"[a-z][a-z0-9-]*\.html", item["route"]):
            raise ValueError(f"Rota inválida: {item}")
        if not re.fullmatch(r"[a-z][a-z0-9-]*", item["transition"]):
            raise ValueError(f"Transição inválida: {item}")
        if not item["cover"] or not item["cover"].endswith(".svg"):
            raise ValueError(f"Gravura inválida: {item}")
        for name in [item["route"], item["cover"], *item["assets"]]:
            p = Path(name)
            if p.is_absolute() or ".." in p.parts or not (site / p).is_file():
                raise ValueError(f"Ativo ausente/inválido: {name}")
            if not (site / p).resolve().is_relative_to(site.resolve()):
                raise ValueError(f"Ativo fora do site: {name}")
    if not parser.items:
        raise ValueError("Nenhum projeto encontrado")
    return parser.items
