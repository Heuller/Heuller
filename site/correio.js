// Correio aéreo. Cada avião usa a curva e o vinco da própria gravura.
(() => {
  const invitation = document.querySelector(".invitation");
  const drawing = document.querySelector(".flight, .correspondence .engraving");
  if (!drawing || !drawing.animate || !("IntersectionObserver" in window)) return;
  const plane = drawing.querySelector(".plane");
  const trail = drawing.querySelector(".postal-route");
  if (!trail || !plane) return;
  const postmark = drawing.querySelector(".postmark");
  const replay = drawing.querySelector(".again");
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const duration = invitation ? 2440 : 1680;
  const length = trail.getTotalLength();
  const point = distance => trail.getPointAtLength(Math.max(0, Math.min(distance, length)));
  const tail = point(length);

  // A máscara revela o pontilhado sem deslocar os traços já desenhados.
  const mask = document.createElementNS(trail.namespaceURI, "mask");
  mask.id = "traco-postal";
  const pen = document.createElementNS(trail.namespaceURI, "path");
  pen.setAttribute("d", trail.getAttribute("d"));
  pen.setAttribute("stroke", "white");
  pen.setAttribute("stroke-width", "7");
  pen.setAttribute("stroke-dasharray", "none");
  pen.setAttribute("fill", "none");
  pen.setAttribute("pathLength", "1");
  mask.append(pen);
  trail.before(mask);
  trail.setAttribute("mask", "url(#traco-postal)");

  // Amostras por distância percorrida. A tangente continua pela volta inteira
  // mesmo quando o ângulo passa de -180 a +180 graus.
  const frames = [];
  let turn = 0;
  for (let i = 0; i <= 120; i++) {
    const t = i / 120;
    const distance = length * t;
    const p = point(distance);
    const a = point(distance - 2);
    const b = point(distance + 2);
    let angle = Math.atan2(b.y - a.y, b.x - a.x) * 180 / Math.PI;
    angle += 360 * Math.round((turn - angle) / 360);
    turn = angle;
    const approach = Math.max(0, (t - .61) / .39);
    const near = approach * approach * (3 - 2 * approach);
    const scale = (invitation ? .40 : .18) + (invitation ? .6 : .82) * near;
    const bank = Math.sin(2 * Math.PI * t);
    frames.push({ p, angle, scale, bank, opacity: Math.min(1, t * 18) });
  }
  const positions = frames.map(({ p, angle, scale, bank, opacity }) => ({
    transform: `translate(${p.x}px,${p.y}px) rotate(${angle - turn}deg) scale(${scale},${scale * (1 - .26 * bank ** 2)}) translate(${-tail.x}px,${-tail.y}px)`,
    opacity,
  }));

  let active = [];
  let seen = false;
  function waitForView(waiting) {
    for (const part of [plane, trail, postmark]) {
      if (part) part.style.visibility = waiting ? "hidden" : "";
    }
  }
  function finish() {
    for (const animation of active) animation.cancel();
    active = [];
  }
  function fly() {
    finish();
    waitForView(false);
    if (reduced.matches) return;
    const timing = { duration, easing: "cubic-bezier(.29,.16,.55,1)" };
    active = [
      plane.animate(positions, timing),
      pen.animate([{ strokeDasharray: "1", strokeDashoffset: 1 },
                   { strokeDasharray: "1", strokeDashoffset: 0 }], timing),
    ];
    if (postmark) {
      active.push(postmark.animate([
        { opacity: 0, transform: "translateY(-24px)" },
        { opacity: 1, transform: "translateY(4px)", offset: .72 },
        { opacity: 1, transform: "translateY(0)" },
      ], { duration: 340, delay: duration - 120, fill: "backwards", easing: "ease-out" }));
    }
  }
  function syncPreference() {
    if (replay) replay.hidden = reduced.matches;
    if (reduced.matches) finish();
    waitForView(!seen && !reduced.matches);
  }
  syncPreference();
  reduced.addEventListener("change", syncPreference);
  if (replay) replay.addEventListener("click", fly);
  const threshold = invitation ? .75 : .55;
  const arrival = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (entry.intersectionRatio >= threshold && !seen) {
        seen = true;
        fly();
      } else if (!entry.isIntersecting) {
        finish();
        if (invitation) {
          seen = false;
          waitForView(!reduced.matches);
        }
      }
    }
  }, { threshold: [0, threshold] });
  arrival.observe(drawing);

  if (!invitation) return;
  const link = invitation.querySelector("a");
  const departure = drawing.querySelector(".departure");
  let outgoing;
  link.addEventListener("click", event => {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey ||
        event.shiftKey || event.altKey || reduced.matches || link.target || link.hasAttribute("download")) return;
    if (outgoing) {
      event.preventDefault();
      return;
    }
    waitForView(false);
    // A saída parte da posição atual, mesmo no meio da curva.
    active.forEach(animation => animation.pause());
    outgoing = departure.animate([
      { transform: "none" },
      { transform: "translate(65px,-34px) rotate(-5deg)", opacity: 1, offset: .52 },
      { transform: "translate(388px,-180px) rotate(-8deg)", opacity: 0 },
    ], { duration: 280, easing: "ease-in", fill: "forwards" });
    event.preventDefault();
    outgoing.onfinish = () => location.assign(link.href);
  });
  function reset() {
    if (outgoing) {
      outgoing.onfinish = null;
      outgoing.cancel();
      outgoing = null;
    }
    finish();
  }
  window.addEventListener("pagehide", reset);
  reduced.addEventListener("change", () => {
    if (outgoing && reduced.matches) outgoing.finish();
  });
})();
