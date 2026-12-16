/* FPB P4: local, didactic interactions. No data collection or inference. */
(()=>{"use strict";
const q=(s,r=document)=>r.querySelector(s),all=(s,r=document)=>[...r.querySelectorAll(s)];
const lens=q("#lentes-interativas");
if(lens){
 const buttons=all("[data-lens]",lens),panels=all("[data-lens-panel]",lens);
 const related={memoria:["cultura","saberes"],territorio:["trabalho","poder"],cultura:["memoria","poder"],poder:["trabalho","territorio"],trabalho:["poder","saberes"],saberes:["memoria","trabalho"]};
 function choose(key){const p=panels.find(x=>x.dataset.lensPanel===key);if(!p)return;buttons.forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.lens===key)));panels.forEach(x=>x.hidden=x!==p);all("[data-node]",lens).forEach(n=>{const active=n.dataset.node===key,rel=related[key].includes(n.dataset.node);n.setAttribute("fill",active?"#d7a63e":rel?"#335c41":"#773c38");n.setAttribute("stroke-width",active?"3":"1.5");});all("[data-ray]",lens).forEach(n=>n.setAttribute("stroke-opacity",n.dataset.ray===key||related[key].includes(n.dataset.ray)?"1":".25"));q("#lens-status").textContent="Lente selecionada: "+p.querySelector(".fpb-index").textContent+"."}
 q(".fpb-lens-buttons",lens).hidden=false;all(".fpb-related",lens).forEach(x=>x.hidden=false);buttons.forEach(b=>b.addEventListener("click",()=>choose(b.dataset.lens)));all("[data-lens-link]",lens).forEach(b=>b.addEventListener("click",()=>{choose(b.dataset.lensLink);buttons.find(x=>x.dataset.lens===b.dataset.lensLink)?.focus()}));choose("memoria");
}
const source=q("#fonte-narrativa"),sourceSelect=q("#fpb-source-select");function chooseSource(key){if(!source||!sourceSelect||!all("option",sourceSelect).some(o=>o.value===key))return;sourceSelect.value=key;all("[data-source]",source).forEach(p=>{p.hidden=p.dataset.source!==key;q("details",p).open=false});q("#source-status").textContent="Fonte selecionada: "+sourceSelect.selectedOptions[0].textContent+"."}
if(source&&sourceSelect){q(".fpb-source-controls",source).hidden=false;sourceSelect.addEventListener("change",()=>chooseSource(sourceSelect.value));q("#fpb-source-reset").addEventListener("click",()=>chooseSource("receita"));chooseSource("receita")}
const archive=q("#arquivo-temas");
if(archive){const input=q("#fpb-query"),lf=q("#fpb-lens-filter"),sf=q("#fpb-source-filter"),cards=all(".fpb-topic",archive),count=q("#fpb-archive-count"),empty=q("#fpb-empty");
 const norm=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLocaleLowerCase("pt-BR").trim();
 function filter(){const terms=norm(input.value).split(/\s+/).filter(Boolean);let n=0;for(const card of cards){const hay=norm(card.textContent+" "+card.dataset.topic+" "+card.dataset.related);const ok=(!lf.value||card.dataset.lens===lf.value)&&(!sf.value||card.dataset.source===sf.value)&&terms.every(t=>hay.includes(t));card.hidden=!ok;if(ok)n++}count.textContent=n+" de "+cards.length+" fichas didáticas";empty.hidden=n!==0}
 q(".fpb-archive-controls",archive).hidden=false;input.addEventListener("input",filter);lf.addEventListener("change",filter);sf.addEventListener("change",filter);q("#fpb-archive-reset").addEventListener("click",()=>{input.value=lf.value=sf.value="";filter();input.focus()});all("[data-topic-source]",archive).forEach(b=>{b.hidden=false;b.addEventListener("click",()=>{chooseSource(b.dataset.topicSource);source.scrollIntoView({block:"start",behavior:"instant"});sourceSelect.focus({preventScroll:true})})});filter();
}
})();