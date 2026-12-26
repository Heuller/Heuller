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

p=page(390,844,'light',False)
p.goto(base)
p.wait_for_timeout(1200)
p.add_script_tag(path='node_modules/axe-core/axe.min.js')
r['diag']=p.evaluate("""async()=>{
let nodes=[...document.querySelectorAll('a[data-motion=espectro],a[data-motion=mesa-investigacao]')];
let svg=nodes.map(a=>a.querySelector('svg'));
let out=[];
for(let i=0;i<9;i++){
 for(let [j,a] of nodes.entries()){
 let s=svg[j];let label=j?'Ver projeto Oficina do Paladar Brasileiro':'Ver projeto Prisma'
 if(i==1)a.setAttribute('aria-label',label+' '+s.textContent.trim().replace(/\\s+/g,' '))
 if(i==2)a.setAttribute('aria-label',label+' '+s.innerHTML.replace(/<[^>]*>/g,' ').trim().replace(/\\s+/g,' '))
 if(i==3){s.setAttribute('role','img');a.setAttribute('aria-label',label)}
 if(i==4){let span=document.createElement('span');span.style.cssText='position:absolute;clip-path:inset(50%);width:1px;height:1px;overflow:hidden;white-space:nowrap';span.textContent=label;a.append(span);a.removeAttribute('aria-label')}
 if(i==5){s.removeAttribute('aria-hidden');s.setAttribute('aria-label',label)}
 if(i==7){a.setAttribute('aria-label',label+' '+a.innerText.trim().replace(/\\s+/g,' '))}
 if(i==8){s.setAttribute("aria-hidden","true");s.querySelectorAll('text').forEach(e=>e.after(document.createTextNode(' ')));a.setAttribute('aria-label',label+' '+[...s.querySelectorAll('text')].map(t=>t.textContent).join(' '))}
 if(i==6){s.querySelectorAll('title,desc').forEach(x=>x.remove());a.setAttribute('aria-label',label+' '+s.textContent.trim().replace(/\\s+/g,' '))}
 }
 let res=await axe.run(document,{runOnly:['label-content-name-mismatch']});
 out.push([i,res.violations.map(x=>x.nodes.length),nodes.map(a=>[a.getAttribute('aria-label'),a.innerText.slice(0,220)])])
}
return out
}""")
print('diag',[(n,errors) for n,errors,_ in r['diag']]);save()
b.close()
pw.stop()
