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
for test in [qa_contact]:
 p=page()
 run(test.__name__,lambda:test.test(p,base))
 p.close()

def checkmore():
 p=page(390,844,'light',False)
 p.goto(base)
 p.wait_for_timeout(680)
 inst=p.locator('.instrument')
 c=inst.bounding_box()
 x=c['x']+c['width']*.7
 y=c['y']+c['height']*.45
 p.mouse.move(x,y)
 p.mouse.down()
 p.mouse.move(x-75,y+100,steps=6)
 p.mouse.up()
 angles=[]
 for i in range(4):
  p.wait_for_timeout(130)
  angles.append(inst.get_attribute('aria-valuenow'))
 r['drag']=angles
 save()
 for i in range(9):
  el=p.locator('.project').nth(i)
  el.scroll_into_view_if_needed()
  p.wait_for_timeout(180)
  r['motion '+str(i)]=el.evaluate("e=>[e.querySelector('.cover').dataset.motion,e.getAnimations({subtree:true}).length, e.querySelectorAll('svg').length]")
 p.close()
 for w in (360,390,1440):
  p=page(w,900 if w==1440 else 844)
  for f in ['servicos','contato','index','sobre']:
   p.goto(base+f+'.html')
   p.wait_for_timeout(150)
   if f=='servicos':
    p.locator('details').evaluate_all('els=>els.forEach(e=>e.open=true)')
   if f=='contato':
    p.goto(base+'contato.html?area=arquitetura')
    p.locator('#area').select_option('ia')
    r['back']=p.locator('footer a').first.evaluate('e=>[e.href,e.innerText]')
   shot(p,'extra'+str(w)+f)
   p.add_script_tag(path='node_modules/axe-core/axe.min.js')
   r['axe'+str(w)+f]=p.evaluate("""async()=> (await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}})).violations.map(x=>[x.id,x.nodes.length,x.nodes.slice(0,3).map(y=>[y.target,y.failureSummary])])""")
   save()
  p.close()
 return 'OK'
run('extra',checkmore)
b.close()
pw.stop()
