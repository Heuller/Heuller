(() => {
"use strict";
const reduced=matchMedia("(prefers-reduced-motion: reduce)");
const stages=[...document.querySelectorAll(".motion-stage")],buttons=[...document.querySelectorAll("[data-play]")],compare=document.querySelector("#compare-all");
const status=document.querySelector("#motion-status");
if(!stages.length||!window.tramaMotions||!Element.prototype.animate||!window.DOMParser)return;
const sources=new Map();
const running=new Map();
let serial=0;
function report(t){status.textContent=t}
async function source(kind){
 if(!sources.has(kind))sources.set(kind,fetch(kind+".svg",{mode:"same-origin",redirect:"error"}).then(r=>{if(!r.ok)throw Error("SVG indisponível");return r.text()}).catch(e=>{sources.delete(kind);throw e}));
 return sources.get(kind);
}
function stop(stage){
  const state=running.get(stage);if(!state)return;
  running.delete(stage);
  for(const a of state.effects)a.cancel();
  state.overlay?.remove();
  stage.classList.remove("playing");
  stage.setAttribute("data-state","still");
}
function stopAll(){stages.forEach(stop)}
function clone(text,prefix){
  const svg=new DOMParser().parseFromString(text,"image/svg+xml").documentElement;
  if(svg.localName!=="svg"||svg.querySelector("parsererror,script"))throw Error("Matriz inválida");
  // Multiple copies can coexist; all references stay local to their instance.
  const ids=[...svg.querySelectorAll("[id]")].map(n=>n.id);
  for(const n of [svg,...svg.querySelectorAll("*")])for(const a of [...n.attributes]){
    let v=a.value;
    for(const id of ids){v=v.replaceAll("url(#"+id+")","url(#"+prefix+"-"+id+")");if(v==="#"+id)v="#"+prefix+"-"+id}
    if(a.name==="aria-labelledby"||a.name==="aria-describedby")v=v.split(/\s+/).map(x=>ids.includes(x)?prefix+"-"+x:x).join(" ");
    if(a.name==="id")v=prefix+"-"+v;
    if(v!==a.value)n.setAttribute(a.name,v);
  }
  const out=document.importNode(svg,true);out.dataset.prefix=prefix;out.setAttribute("aria-hidden","true");return out;
}
async function play(stage,kind){
  stop(stage);if(reduced.matches||document.hidden)return;
  const state={effects:[],overlay:null};running.set(stage,state);
  try{
    const raw=await source(kind);
    if(running.get(stage)!==state||reduced.matches||document.hidden)return;await stage.querySelector("img").decode();if(running.get(stage)!==state||reduced.matches||document.hidden)return;
    const overlay=clone(raw,"trama-"+(++serial));state.overlay=overlay;stage.append(overlay);
    const animate=(n,frames,duration,delay=0,easing="linear")=>{
      const a=n.animate(frames,{duration,delay,easing,fill:"both"});a.pause();a.currentTime=0;state.effects.push(a);
    };
    window.tramaMotions[kind](overlay,animate);
    if(!state.effects.length)throw Error("Coreografia vazia");
    stage.classList.add("playing");stage.setAttribute("data-state","playing");
    const clock=document.timeline.currentTime;
    for(const a of state.effects){a.play();a.startTime=clock;}
    await Promise.all(state.effects.map(a=>a.finished.catch(()=>null)));
    if(running.get(stage)===state){stop(stage);report("Movimento concluído. Matriz original restaurada.")}
  }catch(error){console.warn("Trama:",error);if(running.get(stage)===state){stop(stage);report("Não foi possível iniciar o movimento. A gravura estática permanece disponível.")}}
}
const main=document.querySelector("#large-stage"),select=document.querySelector("#motion-choice");
for(const b of buttons)b.addEventListener("click",()=>{
  const stage=document.getElementById(b.dataset.stage),kind=b.dataset.play==="selected"?select.value:b.dataset.play;
  if(!stage)return;
  stopAll();stage.scrollIntoView({block:"center",behavior:"instant"});
  report("Reproduzindo "+b.dataset.label+".");play(stage,kind);
});
select.addEventListener("change",()=>{stop(main);const name=select.selectedOptions[0].textContent,kind=select.value;document.querySelector("#large-label").textContent=name;for(const img of [main.querySelector("img"),document.querySelector("#collection-art"),document.querySelector("#scene-art")]){img.src=kind+".svg";img.alt=name+" — gravura simbólica original"}for(const id of ["collection-name","scene-name"])document.getElementById(id).textContent=name;});
compare.addEventListener("click",()=>{stopAll();document.querySelector("#comparison").scrollIntoView({block:"start",behavior:"instant"});report("Reproduzindo as três coreografias.");for(const stage of stages.filter(s=>s.dataset.kind))play(stage,stage.dataset.kind)});
document.querySelector("#stop-all").addEventListener("click",()=>{stopAll();report("Movimento interrompido. Matriz original restaurada.")});
function configure(){stopAll();for(const b of [...buttons,compare,document.querySelector("#stop-all"), ])b.disabled=reduced.matches;report(reduced.matches?"Movimento reduzido ativo. Gravuras estáticas.":"Escolha uma coreografia para reproduzir.")}
document.querySelector(".motion-controls").hidden=false;document.querySelector(".comparison-controls").hidden=false;
for(const b of buttons)b.hidden=false;
reduced.addEventListener("change",configure);document.addEventListener("visibilitychange",()=>{if(document.hidden)stopAll()});window.addEventListener("pagehide",stopAll);
if(window.IntersectionObserver){const observer=new IntersectionObserver(entries=>{for(const e of entries)if(!e.isIntersecting&&running.get(e.target)?.overlay)stop(e.target)},{threshold:0});stages.forEach(s=>observer.observe(s))}
configure();
})();