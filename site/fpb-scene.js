(()=>{
"use strict";
const reduced=matchMedia("(prefers-reduced-motion: reduce)");
function onView(element,run,cancel){
 if(!element||!window.IntersectionObserver||!Element.prototype.animate)return;
 let visible=false;
 function sync(){if(visible&&!document.hidden&&!reduced.matches)run();else cancel()}
 new IntersectionObserver(([entry])=>{
  const next=entry.isIntersecting&&entry.intersectionRatio>=.32;
  if(next!==visible){visible=next;sync()}
 },{threshold:[0,.32]}).observe(element);
 document.addEventListener("visibilitychange",sync);
 reduced.addEventListener("change",sync);
}
const stage=document.querySelector("#partilha-stage");
if(stage&&window.partilhaPlayer)onView(stage,()=>window.partilhaPlayer.play(stage),()=>window.partilhaPlayer.stop(stage));
const proof=document.querySelector(".fpb-method-proof");if(!proof)return;
const current=proof.querySelector("figure[data-figure=lacuna]");let effects=[],serial=0;
function stop(){serial++;effects.forEach(a=>a.cancel());effects=[];proof.dataset.state="still"}
function play(){stop();if(reduced.matches||document.hidden||!Element.prototype.animate)return;const token=serial;proof.dataset.state="playing";for(const group of current.querySelectorAll("[data-beat]")){const i=Number(group.dataset.beat),delay=90+i*320;let frames=[{opacity:0,translate:"0 18px"},{opacity:1,translate:"0 0"}];if(current.dataset.figure==="lacuna")frames=[{opacity:0,translate:(i%2?54:-54)+"px 0"},{opacity:1,translate:"0 0"}];effects.push(group.animate(frames,{duration:670,delay,easing:"cubic-bezier(.2,.72,.2,1)",fill:"both"}));for(const path of group.querySelectorAll("[data-draw]")){const len=path.getTotalLength();effects.push(path.animate([{strokeDasharray:len+" "+len,strokeDashoffset:len},{strokeDasharray:len+" "+len,strokeDashoffset:0}],{duration:620,delay:delay+120,fill:"both",easing:"ease-in-out"}))}}Promise.all(effects.map(a=>a.finished.catch(()=>null))).then(()=>{if(token===serial)stop()})}
onView(current,play,stop);
})();
