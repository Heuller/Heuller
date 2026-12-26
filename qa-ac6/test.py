import prepare,threading,http.server,os,json,traceback
from pathlib import Path
from playwright.sync_api import sync_playwright
import qa_contact,qa_labs,qa_studies
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',8070),H)
threading.Thread(target=server.serve_forever,daemon=True).start()
base="http://127.0.0.1:8070/qa-temp/A/"
o=Path('evidencias')
r={'errors':[]}
def save():
 (o/'report.json').write_text(json.dumps(r,ensure_ascii=False,indent=2))
def shot(p,name):
 p.wait_for_timeout(240)
 p.screenshot(path=o/(name+'.jpg'),quality=89)
def page(w=390,h=844,theme='light',reduce=True,js=True):
 p=b.new_page(viewport=dict(width=w,height=h),color_scheme=theme,reduced_motion='reduce' if reduce else 'no-preference',java_script_enabled=js,has_touch=w<800,is_mobile=w<800)
 p.on('pageerror',lambda e:r['errors'].append([p.url,str(e)[:200]]))
 p.set_default_timeout(3500)
 return p
def run(name,fn):
 try:r[name]=fn()
 except Exception:r[name]=traceback.format_exc()[-900:]
 print(name,str(r[name])[:260],flush=True)
 save()
pw=sync_playwright().start()
b=pw.chromium.launch(channel='chrome',args=['--no-sandbox'])
r['browser']=b.version
for test in [qa_contact,qa_labs,qa_studies]:
 p=page()
 run(test.__name__,lambda:test.test(p,base))
 p.close()

def visit(p,url):
 response=p.goto(url, wait_until='load')
 assert response.ok
 p.evaluate('document.fonts.ready')
def size(p):
 return p.evaluate("""()=>[document.documentElement.scrollWidth-innerWidth,[...document.querySelectorAll('h1,h2,h3,h4,p,summary,button,a.button')].filter(e=>{let a=e.getBoundingClientRect();return a.width>0&&(a.left<-2||a.right>innerWidth+2||e.scrollWidth>e.clientWidth+3&&e.clientWidth>0)}).map(e=>e.tagName+'.'+e.className+' '+e.textContent.trim().slice(0,26))]""")
def inspect(w,h,theme):
 p=page(w,h,theme,w!=390)
 data={}
 for f in sorted(prepare.A.glob('*.html')):
  visit(p,base+f.name)
  data[f.name]=size(p)
  if f.stem=='index':
   p.wait_for_timeout(450)
   shot(p,'inicio-%s-%s'%(w,theme))
  if f.stem=='servicos':
   p.locator('#principais').evaluate("e=>e.scrollIntoView({behavior:'instant'})")
   if w==390:shot(p,'lista-'+theme)
   for key in ['sites','direcao','arquitetura','ia','editorial','audiovisual']:
    p.locator('#'+key+' summary').press('Enter')
    p.locator('#'+key).evaluate("e=>e.scrollIntoView({behavior:'instant'})")
    data[key]=size(p)
    if w==390 and key in ['ia','arquitetura','editorial']:shot(p,key+theme)
    p.locator('#'+key+' summary').press('Enter')
  if w==390 and f.stem in ('sobre','atlas','contato','humanidades','prisma','gabi','oficina','atelie','fpb','jackeline','braghin'):
   shot(p,f.stem+theme)
  if w==390 and f.stem=='contato':
   p.locator('#area').select_option('editorial')
   p.locator('#roteiro').evaluate("e=>e.scrollIntoView({behavior:'instant'})")
   shot(p,'roteiro'+theme)
  if w==390 and f.stem=='atlas':
   p.locator('#antologia').evaluate("e=>e.scrollIntoView({behavior:'instant'})")
   shot(p,'antologia'+theme)
  if w==390:
   p.add_script_tag(path='node_modules/axe-core/axe.min.js')
   issues=p.evaluate("""async()=> (await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}})).violations.map(x=>[x.id,x.nodes.length,x.nodes.slice(0,3).map(y=>y.target)])""")
   if issues:data['axe '+f.name]=issues
 p.close()
 return data
def seq(v,t,js=True):
 root=base.replace('/A/',f'/{v}/')
 ids=list(range(9)) if v=='A' else prepare.alt
 p=page(390,844,t,False,js)
 visit(p,root)
 get=lambda: p.locator('.project .study').evaluate_all('els=>els.map(e=>e.href)')
 paths=get()
 assert [u.split('/')[-1] for u in paths]==[prepare.order[i]+'.html' for i in ids]
 if js:
  p.evaluate("document.querySelectorAll('.cover img').forEach(e=>e.loading='eager')")
  p.wait_for_timeout(500)
  p.locator('.projects').screenshot(path=o/(v+t+'Expo.jpg'),quality=84,timeout=7000)
  p.locator('.modes button').last.click()
  p.wait_for_timeout(400)
  p.locator('.projects').screenshot(path=o/(v+t+'Indice.jpg'),quality=90,timeout=7000)
  assert all('?via=indice' in u for u in get())
 counts=[]
 for mode in ([0,1] if js else [0]):
  for i,j in enumerate(ids):
   url=paths[i]+('?via=indice' if mode else '')
   visit(p,url)
   nxt=p.locator('a.av-next').evaluate('e=>e.href')
   back=p.locator('a[href*="index.html"][href*="#obra"]').last.evaluate('e=>e.href')
   assert nxt==paths[(i+1)%9]+('?via=indice' if mode else ''),(url,nxt)
   assert back.endswith(('?modo=indice' if mode else '')+'#obra'+str(j)),(url,back)
   visit(p,back)
   assert p.locator('#obra'+str(j)+' .study').evaluate('e=>e.href')==url
   counts.append(j)
 p.close()
 return len(counts)
def home():
 p=page()
 visit(p,base)
 p.keyboard.press('Tab')
 assert p.evaluate('document.activeElement.classList.contains("skip")')
 p.locator('.toggle').press('Enter')
 p.keyboard.press("Escape")
 assert p.locator('.toggle').get_attribute('aria-expanded')=='false'
 p.locator('.instrument').press('ArrowRight')
 p.wait_for_timeout(400)
 angle=p.locator('.instrument').get_attribute('aria-valuenow')
 p.locator('.theme').click()
 p.locator('.moth').press('Enter')
 p.locator('.fold').press('Enter')
 assert 'Abrir' in p.locator('.fold').inner_text()
 p.keyboard.press('Escape')
 tabs=p.locator('[role=tab]')
 assert tabs.count()==5
 for i in range(5):
  tabs.nth(i).click()
  assert tabs.nth(i).get_attribute('aria-selected')=='true'
 p.locator('.light-study').click()
 pencil=p.locator('.pencil').all_text_contents()
 p.close()
 return [angle,pencil]
run('home',home)
for theme in ('light','dark'):
 for v in ('A','B'):
  run(v+theme,lambda:seq(v,theme))
  run(v+theme+'noscript',lambda:seq(v,theme,False))
 for w,h in [(390,844),(360,800),(1440,900)]:
  run(str(w)+theme,lambda:inspect(w,h,theme))
b.close()
pw.stop()
