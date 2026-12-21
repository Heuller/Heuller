(() => {
  const stage = document.querySelector("#espectro-stage");
  if (!stage || !window.IntersectionObserver || !Element.prototype.animate || typeof window.espectroGyro !== "function") return;
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  let running = [], loading = null;
  function stop() { for (const effect of running) effect.cancel(); running=[]; }
  async function prepare() {
    if (stage.querySelector("svg")) return true;
    if (reduced.matches || location.protocol==="file:" || !Element.prototype.animate) return false;
    if (!loading) loading=(async()=>{
      try {
        const img=stage.querySelector("img");
        const response=await fetch(img.src,{mode:"same-origin",redirect:"error"});
        if(!response.ok || !response.headers.get("content-type")?.startsWith("image/svg+xml")) return false;
        const svg=new DOMParser().parseFromString(await response.text(),"image/svg+xml").documentElement;
        if(svg.localName!=="svg" || !img.isConnected || reduced.matches) return false;
        svg.setAttribute("aria-label",img.alt);
        img.replaceWith(document.importNode(svg,true)); return true;
      } catch { return false; }
      finally { loading=null; }
    })();
    return loading;
  }
  let generation=0;
  async function play(motion) {
    const token=++generation;
    stop();
    if (reduced.matches || !(await prepare()) || token!==generation || reduced.matches || document.hidden) return;
    motion(stage.querySelector("svg"),(node,frames,duration,delay=0,easing="linear")=>{
      const effect=node.animate(frames,{duration,delay,easing,fill:"backwards"});
      effect.onfinish=()=>effect.cancel();
      running.push(effect);
    });
  }
  let visible=false;
  function sync(){
    ++generation;stop();
    if(visible&&!reduced.matches&&!document.hidden) play(window.espectroGyro);
  }
  reduced.addEventListener('change',sync);
  document.addEventListener('visibilitychange',sync);
  new IntersectionObserver(([e])=>{
    const next=e.isIntersecting&&e.intersectionRatio>=.32;
    if(next!==visible){visible=next;sync()}
  },{threshold:[0,.32]}).observe(stage);
})();

// P3.1: a one-shot analytical reading of the synthetic garment, not an actual scan.
(() => {
  const figure=document.querySelector(".prisma-specimen"),svg=figure?.querySelector(".specimen-art");
  if(!svg||!Element.prototype.animate||!window.IntersectionObserver)return;
  const still=matchMedia("(prefers-reduced-motion: reduce)");
  let effects=[],seen=false,visible=false;
  function stop(){for(const a of effects)a.cancel();effects=[];}
  function play(){
    stop();if(still.matches||document.hidden)return;
    const animate=(el,frames,duration,delay=0,easing="cubic-bezier(.2,.65,.2,1)")=>{if(el)effects.push(el.animate(frames,{duration,delay,easing,fill:"backwards"}));};
    animate(svg.querySelector(".spec-sweep"),[{opacity:0,transform:"translateY(0px)"},{opacity:.85,transform:"translateY(20px)",offset:.12},{opacity:.85,transform:"translateY(285px)",offset:.86},{opacity:0,transform:"translateY(320px)"}],1450,0,"linear");
    const groups=[...svg.querySelectorAll(".spec-call")];
    groups.forEach((g,i)=>{
      const delay=650+i*440;
      animate(g,[{opacity:0},{opacity:1}],440,delay);
      animate(g.querySelector(".spec-leader"),[{strokeDasharray:"1",strokeDashoffset:1},{strokeDasharray:"1",strokeDashoffset:0}],440,delay);
    });
  }
  const observer=new IntersectionObserver(([entry])=>{visible=entry.isIntersecting&&entry.intersectionRatio>=.42;if(visible&&!seen&&!still.matches&&!document.hidden){seen=true;play();}else if(!visible)stop();},{threshold:.42});
  observer.observe(svg);
  function configure(){stop();if(!still.matches&&visible&&!seen&&!document.hidden){seen=true;play();}}
  still.addEventListener("change",configure);
  document.addEventListener("visibilitychange",()=>{if(document.hidden)stop();});
  window.addEventListener("pagehide",stop);
  configure();
})();