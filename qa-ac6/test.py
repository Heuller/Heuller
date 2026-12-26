import urllib.request as u
from pathlib import Path
r=u.urlopen(Path("qa-ac6/url").read_text())
print(r.status,r.url,len(r.read()))
