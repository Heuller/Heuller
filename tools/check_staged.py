"""Revisão local do índice do Git. Nunca imprime o conteúdo dos arquivos."""
import re
import subprocess
import sys

restricted = re.compile(
    rb"(?:^|/)(?:\.vercel/|(?:\.env(?:\..*)?|.*\.(?:env|key|pem|p12|pfx|jks)|"
    rb"\.(?:netrc|npmrc|pypirc)|id_rsa|id_ed25519|(?:credentials|secrets|contact|contato|service-account[^/]*)\.json)$)", re.I)
tokens = re.compile(
    rb"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----|gh[pousr]_[\w]{32,}|github_pat_[\w]{60,}|"
    rb"sk-(?:proj-)?[\w-]{25,}|AKIA[A-Z0-9]{16}|AIza[\w-]{35}|xox[baprs]-[\w-]{16,}|"
    rb"(?:vcp|vercel)_[\w]{20,}|sb_secret_[\w-]{15,}|eyJ[\w-]{10,}\.[\w-]{10,}\.[\w-]{10,}|"
    rb"(?i:bearer\s+[\w.-]{20,}|(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis|https?)://[^\s/:@]+:[^\s/@]{6,}@|"
    rb"\b(?:api[_-]?key|access[_-]?token|client[_-]?secret|password|senha|auth[_-]?token|vercel_token|github_token|secret_key|service_role_key)[\"']?\s*[:=]\s*[\"']?[\w./+=-]{10,})")


def git(*args):
    return subprocess.check_output(["git", *args], stderr=subprocess.DEVNULL)


def check():
    failures = 0
    names = git("diff", "--cached", "--no-renames", "--name-only", "--diff-filter=AMT", "-z")
    for path in filter(None, names.split(b"\0")):
        sample = path.split(b"/")[-1] in (b".env.example", b".env.sample")
        blocked = restricted.search(path) and not (sample and b".vercel" not in path.lower().split(b"/"))
        if blocked or tokens.search(git("show", b":" + path)):
            print("Revisão necessária em", ascii(path.decode(errors="replace")), file=sys.stderr)
            failures += 1
    return int(bool(failures))


if __name__ == "__main__":
    try:
        sys.exit(check())
    except subprocess.CalledProcessError:
        sys.exit("Não foi possível conferir o índice do Git.")
