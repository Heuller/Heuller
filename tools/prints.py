"""Regenerate the album copies from the four inline illustrations."""

from pathlib import Path

site = Path(__file__).resolve().parents[1] / "site"
for print_name, source_page, start in [
    ("camadas", "servicos", '<figure class="engraving">'),
    ("intervalo", "sobre", '<figure class="engraving">'),
    ("correio", "contato", '<figure class="engraving">'),
    ("corte", "sobre", '<section class="citrus"'),
]:
    page_html = (site / (source_page + ".html")).read_text()
    offset = page_html.index("<svg", page_html.index(start))
    drawing = page_html[offset : page_html.index("</svg>", offset) + 6]
    drawing = drawing.replace(
        "<svg ", '<svg xmlns="http://www.w3.org/2000/svg" color="#111628" ', 1
    ).replace("var(--blue)", "#274cff").replace("var(--paper)", "#eff3fc").replace("var(--ink)", "#111628")
    filename = print_name + ".svg"
    (site / filename).write_text(drawing)
