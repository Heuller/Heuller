/* P4.1 editorial interface; retain local data and accessible native disclosure. */
(()=>{"use strict";
const q=(s,r=document)=>r.querySelector(s),all=(s,r=document)=>[...r.querySelectorAll(s)];
const reduced=matchMedia("(prefers-reduced-motion: reduce)");
function reveal(el){if(!el||reduced.matches||!el.animate)return;el.getAnimations().forEach(a=>a.cancel());el.animate([{opacity:.5,transform:"translateY(4px)"},{opacity:1,transform:"none"}],{duration:220,easing:"cubic-bezier(.2,.7,.3,1)"})}
const lens=q("#lentes-interativas");
if(lens){
 const buttons=all("[data-lens]",lens),panels=all("[data-lens-panel]",lens);
 const related={memoria:["cultura","saberes"],territorio:["trabalho","poder"],cultura:["memoria","poder"],poder:["trabalho","territorio"],trabalho:["poder","saberes"],saberes:["memoria","trabalho"]};
 function choose(key,animate=false){const p=panels.find(x=>x.dataset.lensPanel===key);if(!p)return;buttons.forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.lens===key)));panels.forEach(x=>{x.hidden=x!==p;x.dataset.enhanced="true"});all("[data-node]",lens).forEach(n=>{const active=n.dataset.node===key,rel=related[key].includes(n.dataset.node);n.setAttribute("fill",active?"#d7a63e":rel?"#335c41":"#773c38");n.setAttribute("stroke-width",active?"2.8":"1.1")});all("[data-dial-glyph]",lens).forEach(n=>n.setAttribute("stroke",n.dataset.dialGlyph===key?"#41292a":"#f6e9cd"));all("[data-dial-number]",lens).forEach(n=>n.setAttribute("fill",n.dataset.dialNumber===key?"#41292a":"#f6e9cd"));all("[data-ray]",lens).forEach(n=>n.setAttribute("stroke-opacity",n.dataset.ray===key||related[key].includes(n.dataset.ray)?"1":".25"));q("#lens-status").textContent="Lente selecionada: "+p.querySelector(".fpb-index").textContent+".";if(animate)reveal(p)}
 q(".fpb-lens-buttons",lens).hidden=false;all(".fpb-related",lens).forEach(x=>x.hidden=false);buttons.forEach(b=>b.addEventListener("click",()=>choose(b.dataset.lens,true)));all("[data-lens-link]",lens).forEach(b=>b.addEventListener("click",()=>{choose(b.dataset.lensLink,true);buttons.find(x=>x.dataset.lens===b.dataset.lensLink)?.focus()}));choose("memoria");
}
const source=q("#fonte-narrativa"),sourceButtons=source?all("[data-source-choice]",source):[];
function chooseSource(key,animate=false){const button=sourceButtons.find(b=>b.dataset.sourceChoice===key);if(!source||!button)return;sourceButtons.forEach(b=>b.setAttribute("aria-pressed",String(b===button)));all("[data-source]",source).forEach(p=>{p.hidden=p.dataset.source!==key;q("details",p).open=false;if(!p.hidden&&animate)reveal(p)});q("#source-status").textContent="Fonte selecionada: "+button.textContent.trim()+".";return button}
if(source&&sourceButtons.length){q(".fpb-source-controls",source).hidden=false;sourceButtons.forEach(b=>b.addEventListener("click",()=>chooseSource(b.dataset.sourceChoice,true)));chooseSource("receita")}
const archive=q("#arquivo-temas");
const back=document.createElement("button");
back.type="button";
back.className="topic-return";
back.hidden=true;
if(source) q(".fpb-source-controls",source).after(back);
let origin;
back.onclick=()=>{
 if (!origin || origin.closest("[hidden]")) return;
 origin.focus({preventScroll:true});
 origin.scrollIntoView({block:"center",behavior:"instant"});
 back.hidden=true;
};
if(archive){const input=q("#fpb-query"),lf=q("#fpb-lens-filter"),sf=q("#fpb-source-filter"),cards=all(".fpb-topic",archive),count=q("#fpb-archive-count"),empty=q("#fpb-empty");
 const norm=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLocaleLowerCase("pt-BR").trim();
 function filter(){back.hidden=true;const terms=norm(input.value).split(/\s+/).filter(Boolean);let n=0;for(const card of cards){const hay=norm(card.textContent+" "+card.dataset.topic+" "+card.dataset.related);const ok=(!lf.value||card.dataset.lens===lf.value)&&(!sf.value||card.dataset.source===sf.value)&&terms.every(t=>hay.includes(t));card.hidden=!ok;if(!ok)q("details",card).open=false;if(ok)n++}count.textContent=(terms.length||lf.value||sf.value?n+" de ":"")+cards.length+" fichas didáticas";empty.hidden=n!==0}
 q(".fpb-archive-controls",archive).hidden=false;input.addEventListener("input",filter);lf.addEventListener("change",filter);sf.addEventListener("change",filter);q("#fpb-archive-reset").addEventListener("click",()=>{input.value=lf.value=sf.value="";cards.forEach(card=>q("details",card).open=false);filter();input.focus()});all("[data-topic-source]",archive).forEach(b=>{b.hidden=false;b.addEventListener("click",()=>{const dest=chooseSource(b.dataset.topicSource,true);if(dest){
 origin=b;
 back.textContent="↓ Voltar à ficha "+b.closest(".fpb-topic").dataset.topic;
 back.hidden=false;
 dest.focus({preventScroll:true});dest.scrollIntoView({block:"center",behavior:"instant"})}})});filter();
}
})();