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
