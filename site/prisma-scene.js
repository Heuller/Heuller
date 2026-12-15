(() => {
  const stage = document.querySelector("#espectro-stage");
  const replay = document.querySelector("#espectro-replay");
  if (!stage || !replay || typeof window.espectroMotion !== "function") return;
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
        if(svg.localName!=="svg" || !img.isConnected) return false;
        img.replaceWith(document.importNode(svg,true)); return true;
      } catch { return false; }
      finally { loading=null; }
    })();
    return loading;
  }
  let generation=0;
  async function play() {
    const token=++generation;
    stop();
    if (reduced.matches || !(await prepare()) || token!==generation || reduced.matches || document.hidden) return;
    window.espectroMotion(stage.querySelector("svg"),(node,frames,duration,delay=0,easing="linear")=>{
      running.push(node.animate(frames,{duration,delay,easing,fill:"backwards"}));
    });
  }
  async function configure() {
    ++generation;
    stop();
    replay.hidden=true;
    if (!reduced.matches && await prepare() && !reduced.matches) replay.hidden=false;
  }
  replay.addEventListener("click",play);
  reduced.addEventListener("change",configure);
  document.addEventListener("visibilitychange",()=>{if(document.hidden)stop()});
  window.addEventListener("pagehide",stop);
  const observer=new IntersectionObserver(entries=>{if(!entries.some(e=>e.isIntersecting))stop()},{threshold:.15});
  observer.observe(stage);
  // Arrival is intentionally still: preserve the shared sheet transition. Replay is explicit.
  configure();
})();