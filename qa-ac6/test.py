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
for test in []:
 p=page()
 run(test.__name__,lambda:test.test(p,base))
 p.close()

def confirm(t):
 p=page(390,844,t,False)
 for v in ('A','B'):
  root=base.replace('/A/',f'/{v}/')
  p.goto(root)
  p.evaluate("document.querySelectorAll('.cover img').forEach(e=>e.loading='eager')")
  p.wait_for_timeout(800)
  p.add_script_tag(path='node_modules/axe-core/axe.min.js')
  for flag in ['expo','indice']:
   if flag=='indice':p.locator('.modes button').last.click()
   p.wait_for_timeout(250)
   r[t+v+flag+' accessible']=p.locator('a.cover[data-motion="espectro"],a.cover[data-motion="mesa-investigacao"]').evaluate_all("els=>els.map(e=>e.innerText)")
   r[t+v+flag]=p.evaluate("""async()=> (await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}})).violations.map(x=>[x.id,x.nodes.length,x.nodes.slice(0,3).map(y=>[y.target,y.failureSummary])])""")
   r[t+v+flag+' size']=p.evaluate('document.documentElement.scrollWidth-innerWidth')
   save()
  p.locator('.modes button').first.click()
  p.locator('.cover[data-motion="espectro"]').scroll_into_view_if_needed()
  p.wait_for_timeout(400)
  shot(p,t+v+'Prisma')
  p.locator('.cover[data-motion="mesa-investigacao"]').scroll_into_view_if_needed()
  p.wait_for_timeout(400)
  shot(p,t+v+'Oficina')
 p.close()
 return True
for t in ['light','dark']:run(t,lambda:confirm(t))
p=page(390,844,'light',False)
for f,sel in [('sobre','#pratica'),('servicos','#direcao'),('servicos','#sites'),('servicos','#audiovisual'),('servicos','#metodo'),('index','.questions'),('index','.invitation'),('fpb-laboratorio','#fpb-query')]:
 try:
  p.goto(base+f+'.html')
  element=p.locator(sel).first
  element.evaluate("e=>{if(e.tagName=='DETAILS')e.open=true;e.scrollIntoView({behavior:'instant'})}")
  p.wait_for_timeout(400)
  shot(p,'bloco'+sel[1:])
 except Exception as e:r[sel]=str(e)[:160]
save()
b.close()
pw.stop()
