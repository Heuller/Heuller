from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen
import re,hashlib,shutil,json
A=Path('qa-temp/A')
B=A.with_name('B')
def assemble(item):
 f,sha=item
 p=A/f
 p.parent.mkdir(parents=True,exist_ok=True)
 q=Path('site')/f
 data=q.read_bytes() if q.exists() else b''
 if f in ('gabi.html','braghin.html','jackeline.html'):
  data=re.sub(b'<template id="registro"\\s*>|</template>',b'',data)
 if f=='contato.html' or hashlib.sha1(data).hexdigest()!=sha:
  if f!='contato.html' and f.endswith('.html'):raise Exception(f)
  for i in range(3):
   try:
    remote=urlopen('https://heuller.vercel.app/'+f,timeout=12).read()
    if f=='contato.html':
     block=remote.split(b'<div class="channels">')[1].split(b'<a href="#roteiro"')[0].strip()
     data=data.replace(b'<!-- canais -->',b'<div class="channels">'+block)
    else:data=remote
    break
   except Exception:
    if i==2:raise
 assert hashlib.sha1(data).hexdigest()==sha, f
 p.write_bytes(data)
with ThreadPoolExecutor(10) as pool:list(pool.map(assemble,json.loads(Path('qa-ac6/map.json').read_text()).items()))
print("verified 80",flush=True)
shutil.copytree(A,B,dirs_exist_ok=True)
order='gabi braghin jackeline prisma fpb oficina atlas atelie humanidades'.split()
alt=[0,1,3,2,7,4,5,6,8]
s=(A/'index.html').read_text()
cards=re.findall(r'<article class="project".*?</article>',s,re.S)
assert len(cards)==9
def no(s,n):return re.sub(r'(<p class="folio">\s*<span>)\d+',lambda m:m[1]+f'{n:02}',s)
s=s[:s.index(cards[0])]+'\n'.join(no(cards[k],i+1) for i,k in enumerate(alt))+s[s.index(cards[-1])+len(cards[-1]):]
(B/'index.html').write_text(s)
def get(k):return (A/(order[k]+'.html')).read_text()
def nxt(s):return re.search(r'<a class="av-next .*?</a>',s,re.S)[0]
for i,k in enumerate(alt):
 dest=alt[(i+1)%9]
 link=nxt(get((dest-1)%9))
 link=re.sub(r'\d\d / 09',f'{(i+1)%9+1:02} / 09',link)
 old=get(k)
 if 'id="' in nxt(old).split('>')[0]:
  link=re.sub(' id="[^"]+"','',link).replace(' href=', ' '+re.search('id="[^"]+"',nxt(old))[0]+' href=',1)
 s=old.replace(nxt(old),link)
 s=re.sub(r'(?<=\>)0'+str(k+1)+r'(?=\s*/\s*(?:Projeto|PROJETO|Biblioteconomia))',f'{i+1:02}',s,count=1)
 (B/(order[k]+'.html')).write_text(s)
