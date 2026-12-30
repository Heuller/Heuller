"""Inspect metadata containers without logging their contents."""
from collections import Counter
from pathlib import Path
import re
import sys


def inspect(path):
    data = path.read_bytes()
    if path.suffix == ".svg":
        # Comentário técnico já revisado na gravura do maracujá.
        data = data.replace(b"<!-- Foliage. Each blade starts at its petiole. -->", b"")
        if re.search(rb'<(?:\w+:)?metadata\b|(?:exif|xmp|rdf|sodipodi|inkscape):|file://|/Users/|/home/|<!--|<image\b', data, re.I):
            yield "SVG-metadata"
    elif path.suffix == ".webp":
        if data[:4] != b"RIFF" or data[8:12] != b"WEBP" or len(data) != 8 + int.from_bytes(data[4:8], "little"):
            raise ValueError
        i = 12
        while i < len(data):
            kind = data[i:i+4]
            if kind not in (b"VP8 ", b"VP8L", b"VP8X", b"ALPH", b"ICCP"):
                yield {b"EXIF": "EXIF", b"XMP ": "XMP"}.get(kind, "WebP-other")
            length = int.from_bytes(data[i+4:i+8], "little")
            i += 8 + length + length % 2
        if i != len(data):
            raise ValueError
    else:
        if data[:2] != b"\xff\xd8" or not data.endswith(b"\xff\xd9"):
            raise ValueError
        i = 2
        while i < len(data):
            if data[i] != 255:
                raise ValueError
            while data[i] == 255:
                i += 1
            code = data[i]
            i += 1
            if code == 217:
                if i != len(data):
                    yield "JPEG-trailer"
                return
            if 208 <= code <= 215:
                continue
            length = int.from_bytes(data[i:i+2], "big")
            if length < 2 or i + length > len(data):
                raise ValueError
            body = data[i+2:i+length]
            if code == 254:
                yield "JPEG-comment"
            if 224 <= code <= 239:
                if code == 224 and body.startswith(b"JFIF\0") and len(body) == 14:
                    pass
                elif code == 226 and body.startswith(b"ICC_PROFILE\0"):
                    pass
                elif code == 238 and body.startswith(b"Adobe") and len(body) == 12:
                    pass
                elif code == 225 and body.startswith(b"Exif\0\0"):
                    yield "EXIF"
                elif code == 225 and b"xap" in body[:40]:
                    yield "XMP"
                else:
                    yield "APP" + str(code - 224)
            i += length
            if code == 218:
                marker = re.search(rb"\xff[^\x00\xd0-\xd7]", data[i:])
                if not marker:
                    raise ValueError
                i += marker.start()
        raise ValueError


if __name__ == "__main__":
    root = Path(sys.argv[1])
    counts = Counter()
    warnings = 0
    for path in sorted(root.rglob("*")):
        if path.suffix not in (".svg", ".webp", ".jpg"):
            continue
        counts[path.suffix] += 1
        try:
            tags = set(inspect(path))
        except (ValueError, IndexError):
            tags = {"format"}
        if tags:
            print("SEG4 revisar", path.relative_to(root), sorted(tags))
            warnings += 1
    print("SEG4 imagens", dict(counts), "com avisos", warnings)
    sys.exit(int(bool(warnings) or counts != {".svg": 19, ".jpg": 19, ".webp": 3}))
