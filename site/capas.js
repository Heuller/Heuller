(()=>{
const stack=document.querySelector('.ap-stack'), art=stack.querySelector('.case-visual'),shot=stack.querySelector('.ap-shot'),swap=document.querySelector('.ap-swap'),dlg=document.querySelector('.ap-dialog'),reduce=matchMedia('(prefers-reduced-motion: reduce)');
const zoom=document.querySelector('.ap-zoom');
function center(){
 const y=(shot.offsetTop+shot.offsetHeight/2-art.offsetTop-art.offsetHeight/2);
 stack.style.setProperty('--center',Math.round(y)+'px');
}
new ResizeObserver(center).observe(stack);
center();
if(!reduce.matches){
 stack.classList.add('entering');
 shot.addEventListener('animationend',()=>stack.classList.remove('entering'),{once:true});
}
function turn(){
 const entry=shot.getAnimations().find(a=>a.animationName==='ap-arrive');
 if(entry){const pose=getComputedStyle(shot).clipPath;shot.style.clipPath=pose;stack.classList.remove('entering');void shot.offsetWidth;shot.style.removeProperty('clip-path')}
 const front=stack.classList.toggle('reversed');
 swap.textContent=front?'Ver tela':'Ver gravura';
 art.setAttribute('aria-label',front?'Trazer a tela para a frente':'Trazer a gravura para a frente');
 zoom.setAttribute('aria-label',front?'Ampliar gravura':'Ampliar tela');
 const target=front?art:shot, image=dlg.querySelector('img');
 image.src=target.querySelector('img').src;
 image.alt=front?document.querySelector('.plate-link').textContent.trim():shot.querySelector('img').alt;
 dlg.setAttribute('aria-label',front?'Gravura ampliada':'Tela ampliada');
 dlg.querySelector('strong').textContent=front?image.alt:document.querySelector('h1').textContent.replace(/\.$/,'');
}
art.onclick=swap.onclick=turn;
shot.onclick=document.querySelector('.ap-zoom').onclick=()=>{dlg.showModal();dlg.scrollTop=0};
dlg.querySelector('button').onclick=()=>dlg.close();
dlg.onclick=e=>{if(e.target===dlg&&e.clientX!==0&&!dlg.firstElementChild.contains(e.target)){const r=dlg.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dlg.close()}};
function move(x,y){
 for(const [k,v] of Object.entries({dx:-x*4+'px',dy:-y*4+'px',ry:x*4+'deg',rx:-y*4+'deg'}))stack.style.setProperty('--'+k,v)
}
stack.onpointermove=e=>{if(reduce.matches||e.pointerType!=='mouse')return;const r=stack.getBoundingClientRect();move((e.clientX-r.left)*2/r.width-1,(e.clientY-r.top)*2/r.height-1)};
stack.onpointerleave=()=>move(0,0);reduce.addEventListener('change',()=>move(0,0));
})();
document.addEventListener('DOMContentLoaded',()=>{const f=document.querySelector('.opening-case'),m=f.querySelector('.mount'),l=f.querySelector('.lead'),q=matchMedia('(max-width:760px)');function arrange(){if(q.matches)l.before(m);else f.append(m)}arrange();q.addEventListener('change',arrange)});
