// Índice remissivo · a folha, a palavra, a ficha e as remissões.
(()=>{
'use strict';
const img=document.querySelector('img[data-remissivo]'), play=document.querySelector('#hdplay');
if(!img||!play||!window.IntersectionObserver) return;
const frame=img.parentElement, gallery=document.querySelector('.projects');
const reduce=matchMedia('(prefers-reduced-motion: reduce)');
const length=10.8, ns='http://www.w3.org/2000/svg';
const set=(e,a,v)=>e.setAttribute(a,v);
function el(type,attrs,parent){
 const e=document.createElementNS(ns,type);
 for(const [name,value] of Object.entries(attrs))set(e,name,value);
 parent.append(e);return e;
}
const tr=(node,s)=>set(node,'transform',s), move=(x,y)=>'translate('+x+' '+y+') ',
 scale=s=>' scale('+s+') ', fade=(node,o)=>set(node,'opacity',o);
const clamp=x=>Math.min(1,Math.max(x,0)),pi=Math.PI,sin=Math.sin;
const ease=x=>x*x*(3-2*x);
function prepare(svg){
 const all=s=>[...svg.querySelectorAll(s)], one=s=>svg.querySelector(s);
 // Identificadores locais também quando a exposição reúne todas as gravuras.
 for(const id of ['n','p']){
  set(one('#'+id),'id','remissivo-'+id);
  for(const a of ['fill','filter'])for(const e of all('['+a+'="url(#'+id+')"]'))set(e,a,'url(#remissivo-'+id+')');
 }
 set(svg,'aria-hidden','true');set(svg,'class','hd-film');
 const orbit=one('.orbit'),rings=all('.orbit circle').slice(2),ribbon=one('.ribbon');
 const stars=all('.sparks path').map(e=>[e,e.getAttribute('transform')]);
 const cards=all('.card').map((e,i)=>{
  const group=e.parentNode, end=group.getAttribute('transform');
  const lines=e.querySelector('path');
  set(lines,'stroke-dasharray','1');set(lines,'pathLength',1);
  return {group,end,lines};
 });
 const threads=all('.threads path').map(e=>{
  set(e,'stroke-dasharray','1');
  const point=el('circle',{r:8,fill:'#ffdc64',stroke:'#342347','stroke-width':3},e.parentNode);
  return {e,point,len:e.getTotalLength()};
 });
 const leaves=Array.from({length:2},()=>{
  const g=el('g',{},svg);
  const shade=el('path',{fill:'#271536'},g);
  const page=el('path',{fill:'#fff4d5',stroke:'#352654','stroke-width':2},g);
  const ink=el('path',{stroke:'#734061','stroke-width':2.4,fill:'none'},g);
  return u=>{
   g.style.display=(u<=0||u>=1)?'none':'';
   if(u<=0||u>=1)return;
   // O dorso permanece fixo. As duas pontas avançam em tempos diferentes.
   const a=pi*u,b=pi*(u-.095*sin(a)),c=Math.cos(a),d=Math.cos(b);
   const x=400+307*c,y=377-244*sin(a),X=400+254*d,Y=498-209*sin(b);
   const k=400+109*c+62*sin(a),h=331-76*sin(a);
   const K=400+121*d+44*sin(b),H=442-88*sin(b);
   set(shade,'d','M400 421Q'+k+' 336 '+x+' 388L'+X+' 504Q'+K+' 451 400 510Z');
   fade(shade,.21*sin(a));
   set(page,'d','M400 421Q'+k+' '+h+' '+x+' '+y+' Q'+((x+X)/2+13*sin(a))+' '+((y+Y)/2)+' '+X+' '+Y+' Q'+K+' '+H+' 400 510Z');
   set(page,'fill','hsl(42 90% '+(92-11*sin(a))+'%)');
   let path='';
   for(let j=1;j<=8;j++){
    const v=j/9, blend=(p,q)=>p+(q-p)*v;
    path+='M'+(400+32*blend(c,d))+' '+(412+90*v-28*sin(a))+' Q'+blend(k,K)+' '+(blend(h,H)+19)+' '+(blend(x,X)-42*blend(c,d))+' '+(blend(y,Y)+5);
   }
   set(ink,'d',path);fade(ink,Math.min(1,Math.abs(c)*2));
  }
 });
 const mark=el('path',{d:'M456 448Q521 415 626 430',fill:'none',stroke:'#ffad27','stroke-width':14,'stroke-linecap':'round',pathLength:1,'stroke-dasharray':1},svg);
 const sheet=el('g',{},svg);
 el('rect',{x:-242,y:-136,width:504,height:294,fill:'#251638',opacity:.78},sheet);
 el('rect',{x:-252,y:-150,width:504,height:294,fill:'#fed465',stroke:'#392553','stroke-width':3},sheet);
 el('circle',{cx:-204,cy:-102,r:14,fill:'#352654'},sheet);
 el('path',{d:'M-152 -102H205M-206 92H206',stroke:'#352654','stroke-width':3},sheet);
 el('circle',{cx:0,cy:115,r:13,fill:'#352654'},sheet);
 const word=el('text',{x:0,y:24,'text-anchor':'middle',fill:'#352654','font-family':'Ins, Georgia, serif','font-style':'italic','font-size':116,textLength:367,lengthAdjust:'spacingAndGlyphs'},sheet);
 word.textContent='Indexação';
 const stroke=el('path',{d:'M-188 56Q-56 35 188 49',stroke:'#cb4326','stroke-width':9,'stroke-linecap':'round',fill:'none',pathLength:1,'stroke-dasharray':1},sheet);
 const spark=el('path',{d:stars[0][0].getAttribute('d'),fill:'#fff3c2'},svg);
 // A textura fica acima do papel, sem alterar as cores dos tipos.
 svg.append(one('[filter]'));
 return t=>{
  const f=(start,end)=>ease(clamp((t-start)/(end-start)));
  const beat=(a,b)=>sin(pi*f(a,b));
  const lift=f(2.52,4.22),settle=f(5.88,7.41);
  tr(orbit,move(407,288)+scale(.64+.36*f(0,3.95)+.16*beat(3.5,7.1)) +move(-407,-288));
  rings.forEach((r,i)=>set(r,'r',250+i*13+12*beat(6+i*.15,8.5+i*.15)));
  stars.forEach(([e,base],i)=>{
   const a=beat(1+i*.41,3.7+i*.41)+beat(6.7+i*.4,8.7+i*.4);
   tr(e,base+' rotate('+90*a+')'+scale(1+.51*a));
  });
  leaves[0](f(.08,1.34));leaves[1](f(.72,2.12));
  tr(ribbon,'rotate('+(6*beat(.2,1.4)-8*beat(1.15,2.6)+4*beat(2.45,3.7))+' 334 470)');
  fade(mark,f(1.83,2.08)*(1-f(2.85,3.63)));set(mark,'stroke-dashoffset',1-f(1.92,2.65));
  const x=541-141*lift-67*sin(pi*lift)+7*settle;
  const y=433-212*lift-79*settle-20*sin(pi*lift);
  const s=.045+.955*lift+.03*beat(3.85,4.7)-.655*settle;
  tr(sheet,move(x,y)+'rotate('+(-3-11*sin(pi*lift)+6*settle)+')'+scale(s));
  fade(sheet,f(2.51,2.84)*(1-f(7.18,7.5)));
  set(stroke,'stroke-dashoffset',1-f(4.36,5.21));
  const glint=beat(4.15,5.55);
  tr(spark,move(x+(-188+376*f(4.36,5.21))*s,y+48*s)+scale(glint*.97));
  cards.forEach(({group,end,lines},i)=>{
   const start=[6.46,5.95,7.49][i],p=f(start,start+1.37);
   const {e,point,len}=threads[i];
   set(e,'stroke-dashoffset',1-p);
   const pos=e.getPointAtLength(len*p);
   set(point,'cx',pos.x);set(point,'cy',pos.y);fade(point,Math.min(1,5*sin(pi*p)));
   const arrival=i===1?f(7.15,7.43):f(start+.77,start+1.93);
   fade(group,i===1?arrival:f(start+.77,start+1.05));if(i===1){tr(group,end);set(lines,'stroke-dashoffset',1-f(7.24,7.93));return;}
   const side=i-1;
   const bounce=sin(pi*arrival);
   tr(group,end+move(85,55)+move(-side*68*(1-arrival),97*(1-arrival)-23*bounce)+'rotate('+(side*(-22*(1-arrival)+10*bounce))+')'+scale(.25+.75*arrival+.16*bounce)+move(-85,-55));
   set(lines,'stroke-dashoffset',1-f(start+1.38,start+2.23));
  });
 };
}
let draw,film,visible=false,ready=false,elapsed=0,paused=reduce.matches,raf=0,prev=0;
const active=()=>visible&&!document.hidden&&!gallery?.classList.contains('list')&&
 (!gallery?.classList.contains('stacked')||frame.classList.contains('current'));
function label(){
 const name=elapsed>=length?'Rever':paused?(elapsed?'Continuar':'Reproduzir'):'Pausar';
 play.textContent=name;set(play,'aria-label',name+' animação do índice remissivo');
 play.dataset.action=name;
}
function paint(){
 const still=(!visible&&!elapsed)||elapsed>=length||(!elapsed&&paused)||gallery?.classList.contains('list');
 film.style.display=still?'none':'block';img.style.opacity=still?'':'0';
 if(!still)draw(elapsed);
}
function tick(now){
 if(now-prev>=1000/45){
  elapsed=Math.min(length,elapsed+Math.min(.09,(now-prev)/1000));prev=now;paint();
 }
 if(elapsed>=length){raf=0;label();return}
 raf=requestAnimationFrame(tick);
}
function sync(){
 if(!ready)return;
 cancelAnimationFrame(raf);raf=0;
 if(active()&&!paused&&elapsed<length){
  prev=performance.now();raf=requestAnimationFrame(tick);
 }
 paint();label();
}
async function setup(){
 const res=await fetch(img.src,{mode:"same-origin",redirect:"error"});
 if(!res.ok||!res.headers.get('content-type')?.startsWith('image/svg+xml'))return;
 const root=new DOMParser().parseFromString(await res.text(),'image/svg+xml').documentElement;
 if(root.localName!=='svg')return;
 film=document.importNode(root,true);film.style.display='none';
 frame.append(film);film.style.display='block';draw=prepare(film);
 play.onclick=()=>{
  if(elapsed>=length){elapsed=0;paused=false}
  else paused=!paused;
  if(!active()&&!paused)frame.scrollIntoView({block:'center',behavior:'instant'});
  sync();
 };
 ready=true;play.hidden=false;
 reduce.addEventListener('change',()=>{paused=reduce.matches;elapsed=0;sync()});
 new IntersectionObserver(([entry])=>{visible=entry.intersectionRatio>=.36;sync()},{threshold:[0,.36,.75]}).observe(frame);
 if(gallery)for(const node of [gallery,frame])new MutationObserver(sync).observe(node,{attributes:true,attributeFilter:['class']});
 document.addEventListener('visibilitychange',sync);
 sync();
}
setup().catch(()=>{film?.remove();img.style.opacity='';play.hidden=true});
})();