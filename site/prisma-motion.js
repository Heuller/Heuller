/* Espectro P2: artwork is immutable. All temporary state lives in WAAPI effects.
 * Tese: o feixe inicia a decomposição; lâminas se expandem radialmente, não giram.
 * Last effect ends at 2980 ms. Cancellation restores the approved vector. */
(() => {
  "use strict";
  const EASE = "cubic-bezier(.18,.72,.22,1)";
  window.espectroMotion = (svg, animate) => {
    if (!svg || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const one = s => svg.querySelector(s);
    const all = s => [...svg.querySelectorAll(s)];
    const blades = all(".wheel > .segment");
    const depth = all(".wheel-depth > path");
    const inner = all(".inner-wheel > path");
    const ticks = all(".index-marks > path");
    const strip = all(".atlas-strip > rect");
    const optical = all(".optical-core > path");
    if (blades.length !== 48 || depth.length !== 48 || inner.length !== 48 || optical.length !== 8) return;
    const opacity = (el, delay, duration = 330) => {
      if (!el) return;
      animate(el, [{ opacity: 0 }, { opacity: getComputedStyle(el).opacity }], duration, delay, EASE);
    };
    const draw = (el, delay, duration) => {
      const length = el.getTotalLength();
      animate(el, [{strokeDasharray: String(length), strokeDashoffset: length, opacity: 0},
        {strokeDasharray: String(length), strokeDashoffset: length * .72, opacity: 1, offset: .28},
        {strokeDasharray: String(length), strokeDashoffset: 0, opacity: 1}], duration, delay, EASE);
    };
    // The nucleus remains a physical reference: trace incoming beam and its three outgoing rays.
    draw(optical[0], 0, 370);
    draw(optical[1], 260, 340);
    for (let i=2;i<5;i++) draw(optical[i], 490+(i-2)*75, 420);
    // Grow each blade from its own radial direction; shadow follows the same material.
    // Ordering travels from the yellow/red region, not by spinning the whole disc.
    const wave = (i) => (i + 42) % 48;
    const spread = (el, i, isDepth) => {
      const angle = (-107 + i*7.5 + 3.15) * Math.PI / 180;
      const dx = Math.cos(angle), dy = Math.sin(angle);
      const shift = (n) => `translate(${(dx*n).toFixed(3)}px,${(dy*n).toFixed(3)}px)`;
      animate(el, [{transform:shift(-56),opacity:0},
        {transform:shift(5),opacity:isDepth ? .88 : 1,offset:.79},
        {transform:"translate(0px,0px)",opacity:1}], 660, 670+wave(i)*25+(isDepth?65:0), EASE);
    };
    blades.forEach((el,i)=>spread(el,i,false));
    depth.forEach((el,i)=>spread(el,i,true));
    // Registration marks, inner atlas, four captions, and horizontal sample archive.
    inner.forEach((el,i)=>opacity(el, 1210+wave(i)*16, 440));
    ticks.forEach((el,i)=>opacity(el, 1440+wave(i)*14, 310));
    const labels = all("g").find(g=>g.children.length===4 && [...g.children].every(n=>n.localName==="text"));
    const callouts = labels?.previousElementSibling;
    if(callouts && callouts.localName==="g") opacity(callouts,2180,420);
    opacity(labels,2300,380);
    strip.forEach((el,i)=>opacity(el,2300+i*23,358));
  };
})();
/* P2.1 — Giroscópio: concentric mechanisms calibrate against a fixed optical core.
   Temporary transforms only; the original approved SVG is not modified. */
(() => {
  "use strict";
  window.espectroGyro = (svg, animate) => {
    if (!svg || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const q = s => svg.querySelector(s), all = s => [...svg.querySelectorAll(s)];
    const outer = q(".wheel"), shadow = q(".wheel-depth"), inner = q(".inner-wheel");
    const ticks = q(".index-marks"), core = q(".optical-core");
    if (!outer || !shadow || !inner || !ticks || !core) return;
    // Explicit pivot in SVG user coordinates. Matching front/depth angles retain material coherence.
    const pivot = (x,y,angle,sx,sy) => `translate(${x}px,${y}px) rotate(${angle}deg) scale(${sx},${sy}) translate(${-x}px,${-y}px)`;
    function rotor(el,x,y,angles,scales,offsets,duration,delay=0) {
      animate(el, angles.map((angle,i)=>({
        transformBox:"view-box", transformOrigin:"0px 0px",
        transform:pivot(x,y,angle,scales[i][0],scales[i][1]),
        opacity:i===0?.18:1,offset:offsets[i],
        easing:i===0?"cubic-bezier(.45,.03,.8,.6)":i===1?"linear":"cubic-bezier(.12,.72,.18,1)"
      })),duration,delay,"linear");
    }
    // A complete clockwise turn, accelerating into the scan, then braking to the exact registered angle.
    const angles=[-360,-290,-86,3,0], offsets=[0,.25,.68,.91,1];
    const scales=[[.82,.72],[.95,.88],[1,1],[1,1],[1,1]];
    rotor(outer,400,286,angles,scales,offsets,2500,180);
    rotor(shadow,404,297,angles,scales,offsets,2500,180);
    // Inner instrument counter-rotates; fixed central prism and stationary annotations remain legible.
    rotor(inner,400,286,[360,276,94,-3,0],[[.82,.82],[.95,.95],[1,1],[1,1],[1,1]],offsets,2160,340);
    rotor(ticks,400,286,[-90,-66,-21,1,0],[[1,1],[1,1],[1,1],[1,1],[1,1]],offsets,2380,100);
    const optical=all(".optical-core > path");
    optical.slice(0,5).forEach((p,i)=>{
      const length=p.getTotalLength();
      animate(p,[{strokeDasharray:String(length),strokeDashoffset:length,opacity:0},{strokeDasharray:String(length),strokeDashoffset:0,opacity:1}],360,i<2?i*160:520+(i-2)*100,"cubic-bezier(.18,.7,.22,1)");
    });
    // A small core pulse, no whole-picture flash or looping.
    animate(core,[{opacity:.55},{opacity:1,offset:.42},{opacity:.82,offset:.72},{opacity:1}],660,90,"ease-in-out");
    // The archive registers colors from the center outward, then rests.
    const labels=all("g").find(g=>g.children.length===4&&[...g.children].every(n=>n.localName==="text"));
    const callouts=labels?.previousElementSibling;
    for(const node of [callouts,labels]) if(node) animate(node,[{opacity:0},{opacity:getComputedStyle(node).opacity}],410,2350,"ease-out");
    all(".atlas-strip > rect").forEach((node,i)=>{
      const rank=Math.abs(i-7);
      animate(node,[{opacity:0,transform:"translateY(8px)"},{opacity:1,transform:"translateY(0px)"}],330,2490+rank*47,"cubic-bezier(.2,.7,.2,1)");
    });
  };
})();