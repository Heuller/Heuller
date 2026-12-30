"""Generate Vercel headers from a reviewed static export."""
import argparse
import base64
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path


class Inline(HTMLParser):
    def __init__(self):
        super().__init__()
        self.kind = None
        self.hashes = {"style": set(), "script": set()}

    def handle_starttag(self, tag, attrs):
        if tag in self.hashes and "src" not in dict(attrs):
            self.kind = tag

    def handle_data(self, data):
        if self.kind and data.strip():
            digest = hashlib.sha256(data.encode()).digest()
            self.hashes[self.kind].add("'sha256-" + base64.b64encode(digest).decode() + "'")

    def handle_endtag(self, tag):
        if tag == self.kind:
            self.kind = None


def build(folder, monitor):
    parser = Inline()
    for page in sorted(folder.glob("*.html")):
        parser.feed(page.read_text(encoding="utf-8"))
        parser.close()
        parser.reset()
    if not all(parser.hashes.values()):
        raise ValueError("Exportação incompleta")
    policy = "; ".join([
        "default-src 'none'", "base-uri 'none'", "object-src 'none'",
        "frame-ancestors 'none'", "form-action 'none'", "frame-src 'none'",
        "script-src 'self' " + " ".join(sorted(parser.hashes["script"])),
        "script-src-attr 'none'",
        "style-src 'self' " + " ".join(sorted(parser.hashes["style"])),
        "style-src-attr 'unsafe-inline'",
        "img-src 'self' data:", "font-src 'self'", "connect-src 'self'",
    ])
    headers = {
        "Content-Security-Policy" + ("-Report-Only" if monitor else ""): policy,
        "X-Content-Type-Options": "nosniff",
        "X-Frame-Options": "DENY",
        "Referrer-Policy": "strict-origin-when-cross-origin",
        "Permissions-Policy": "camera=(), microphone=(), geolocation=(), payment=(), usb=()",
    }
    return {"git": {"deploymentEnabled": False}, "headers": [
        {"source": "/(.*)", "headers": [{"key": k, "value": v} for k, v in headers.items()]}
    ]}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("folder", type=Path)
    cli.add_argument("--report-only", action="store_true")
    args = cli.parse_args()
    print(json.dumps(build(args.folder, args.report_only), indent=2))
