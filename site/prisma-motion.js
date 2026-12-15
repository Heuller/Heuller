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