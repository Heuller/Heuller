"""Compare an exported directory with the 104 Vercel file identifiers."""
import argparse
import hashlib
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("directory", type=Path)
root = parser.parse_args().directory.resolve(strict=True)
manifest = Path(__file__).resolve().parents[1] / "SEG2.sha1"
expected = {line[42:]: line[:40] for line in manifest.read_text().splitlines()}
if len(expected) != 104:
    raise SystemExit("Manifesto SEG2 incompleto.")
actual = {}
for path in root.rglob("*"):
    if path.is_symlink():
        raise SystemExit("A exportação contém um link simbólico.")
    if path.is_file():
        actual[path.relative_to(root).as_posix()] = hashlib.sha1(path.read_bytes()).hexdigest()
errors = [name for name in sorted(actual.keys() | expected.keys())
          if actual.get(name) != expected.get(name)]
if errors:
    raise SystemExit("Ausente, adicional ou diferente:\n" + "\n".join(errors))
print("SEG2 • 104 arquivos correspondem à referência da Vercel.")
