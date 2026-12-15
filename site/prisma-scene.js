(() => {
  const stage = document.querySelector("#espectro-stage");
  const replay = document.querySelector("#espectro-replay");
  const radial = document.querySelector("#espectro-radial");
  if (!stage || !replay || !radial || typeof window.espectroMotion !== "function" || typeof window.espectroGyro !== "function") return;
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
  async function play(motion) {
    const token=++generation;
    stop();
    if (reduced.matches || !(await prepare()) || token!==generation || reduced.matches || document.hidden) return;
    motion(stage.querySelector("svg"),(node,frames,duration,delay=0,easing="linear")=>{
      running.push(node.animate(frames,{duration,delay,easing,fill:"backwards"}));
    });
  }
  async function configure() {
    ++generation;
    stop();
    replay.hidden=radial.hidden=true;
    if (!reduced.matches && await prepare() && !reduced.matches) replay.hidden=radial.hidden=false;
  }
  replay.addEventListener("click",()=>play(window.espectroGyro));
  radial.addEventListener("click",()=>play(window.espectroMotion));
  reduced.addEventListener("change",configure);
  document.addEventListener("visibilitychange",()=>{if(document.hidden){++generation;stop()}});
  window.addEventListener("pagehide",()=>{++generation;stop()});
  const observer=new IntersectionObserver(entries=>{if(!entries.some(e=>e.isIntersecting)){++generation;stop()}},{threshold:.15});
  observer.observe(stage);
  // Arrival is intentionally still: preserve the shared sheet transition. Replay is explicit.
  configure();
})();