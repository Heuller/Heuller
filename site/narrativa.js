// Um gesto por decisão. A leitura e o estado dos controles independem do movimento.
(() => {
  'use strict';
  const all = (selector, root = document) => Array.from(root.querySelectorAll(selector));
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const active = new Map();
  const ease = 'cubic-bezier(.2,.76,.19,1)';
  function animate(node, frames, duration = 620, delay = 0) {
    if (!node?.animate || reduce.matches) return;
    active.get(node)?.cancel();
    const anim = node.animate(frames,{duration,delay,easing:ease,fill:'backwards'});
    active.set(node,anim);
    anim.onfinish = anim.oncancel = () => {
      if (active.get(node) === anim) active.delete(node);
    };
  }
  reduce.addEventListener?.('change',() => {
    if (reduce.matches) {
      active.forEach(anim => anim.cancel());
      // A troca de preferência pode ocorrer no meio de uma sequência de toques.
      for (const el of all('.am-scene,.am-map,.am-tail,.am-stamp')) {
        el.getAnimations?.({subtree:true}).forEach(anim => anim.cancel());
      }
      all('.am-read').forEach(el => el.classList.remove('am-read'));
    }
  });
  function trace(node,delay=0) {
    animate(node,[{strokeDasharray:'1',strokeDashoffset:'1'},{strokeDasharray:'1',strokeDashoffset:'0'}],790,delay);
  }
  function enter(element) {
    if (reduce.matches) return;
    if (element.matches('.route.wrap li')) {
      element.style.setProperty('--am-delay', (innerWidth>760 ? 165*all('li',element.parentNode).indexOf(element) : 0)+'ms');
    }
    element.classList.add('am-read');
    if (element.matches('.atlas-columns')) {
      all('.atlas-lamina',element).forEach((node,i) => {
        animate(node,[{translate:'0 13px',rotate:(i-3)*2+'deg'},{translate:'0 0',rotate:'0deg'}],720,80*i);
        all('div span',node).forEach((chip,j) => animate(chip,[{scale:'1 .1'},{scale:'1 1'}],470,80*i+60*j));
      });
    }
    if (element.matches('.count')) {
      all('i',element).reverse().forEach((node,i) => animate(node,[{scale:'1 .15',transformOrigin:'50% 100%'},{scale:'1 1',transformOrigin:'50% 100%'}],610,95*i));
    }
    if (element.matches('.voices article,.op-ledger>div,.op-skills>div,.re4-competences>div,.re2-skills>div')) {
      const mark=element.querySelector('dt,a');
      if (mark) {
        mark.style.backgroundImage='linear-gradient(currentColor,currentColor)';
        mark.style.backgroundRepeat='no-repeat';
        mark.style.backgroundPosition='left bottom';
        mark.style.backgroundSize='0 1px';
        animate(mark,[{backgroundSize:'0% 1px'},{backgroundSize:'65% 1px',offset:.54},{backgroundSize:'0% 1px',backgroundPosition:'right bottom'}],1250);
      }
    }
    if (element.matches('.proofs:not(.compact)')) {
      all('div',element).forEach((node,i)=>animate(node,[{rotate:i?'-9deg':'10deg',translate:(i?'-12%':'12%')+' 4%'},{rotate:'0deg',translate:'0 0'}],840,i*100));
    }
    if (element.matches('.am-scene')) {
      all('.am-shell,.am-cream,.am-fruit',element).forEach((node,i)=> animate(node,[{translate:'0 '+(-9-i*12)+'px'},{translate:'0 0'}],710,i*95));
      all('.am-petals',element).forEach((node,i)=>animate(node,[{scale:'.2',rotate:'-32deg'},{scale:'1',rotate:'0deg'}],770,23*i));
      all('.am-copy',element).forEach((node,i)=>animate(node,[{translate:'0 -9px',opacity:.32},{translate:'0 0',opacity:1}],690,82*i));
    }
  }
  if (window.IntersectionObserver) {
    const observer = new IntersectionObserver(entries => {
      for (const item of entries) if(item.isIntersecting) {
        observer.unobserve(item.target);
        enter(item.target);
      }
    },{threshold:.16});
    all('.am-tail,.am-stamp,.am-scene,.am-map,.route.wrap li,.atlas-columns,.count,.proofs,.voices article,.op-ledger>div,.op-skills>div,.re4-competences>div,.re2-skills>div').forEach(el=>observer.observe(el));
  }
  for (const study of all('.am-scene')) {
    const group=study.querySelector('.am-switch');
    const notes=all('figcaption>span',study);
    const buttons=all('button',group);
    buttons.forEach((button,index)=>button.addEventListener('click',()=>{
      if (+study.dataset.state===index) return;
      study.dataset.state=String(index);
      buttons.forEach((b,i)=>{
        b.setAttribute('aria-pressed',String(i===index));
        notes[i].hidden=i!==index;
      });
      animate(notes[index],[{opacity:.45,translate:'0 4px'},{opacity:1,translate:'0 0'}],340);
      all('.am-petals',study).forEach((p,i)=>animate(p,[{rotate:'0deg'},{rotate:'18deg'},{rotate:'0deg'}],690,i*12));
      all('.am-copy .am-ink',study).forEach((p,i)=>trace(p,40*i));
      all('.am-book'+index+' .am-ink',study).forEach(p=>trace(p));
      all('.am-maybe',study).forEach((p,i)=>animate(p,[{translate:'0 -6px'},{translate:'0 0'}],480,165*i));
    }));
    group.hidden=false;
  }
  for (const radio of all('.choice input[name=percurso]')) radio.addEventListener('change',()=>{
    trace(document.querySelector('.am-fork'+Number(radio.value==='bebida')+' .am-ink'));
  });
  // Medir a posição antes da troca do modo e animar até a nova posição.
  const proofs=document.querySelector('#metodo .proofs');
  if (proofs) proofs.parentNode.addEventListener('click',event=>{
    const target=event.target.closest('button[aria-pressed=false]');
    if (!target || reduce.matches) return;
    const cards=all('div',proofs);
    const before=cards.map(card=>card.getBoundingClientRect());
    for (const card of cards) active.get(card)?.cancel();
    requestAnimationFrame(()=>{
      const after=cards.map(card=>card.getBoundingClientRect());
      cards.forEach((card,i)=>{
        const a=before[i],b=after[i];
        animate(card,[{translate:(a.x+a.width/2-b.x-b.width/2)+'px '+(a.y+a.height/2-b.y-b.height/2)+'px',scale:Math.min(1.3,a.width/b.width)+'',rotate:((i?1:-1)*(proofs.classList.contains('compact')?8:-8))+'deg'},{translate:'0 0',scale:'1',rotate:'0deg'}],530,i*55);
      });
    });
  },true);
  document.querySelector('#ensaio button')?.addEventListener('click',()=>{
    all('#ensaio .hit span').forEach((el,i)=>animate(el,[{opacity:.48},{opacity:1}],430,95*i));
  });
})();
