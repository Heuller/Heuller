// Laço de desenho exclusivo da C1. Não exige bibliotecas.
function iniciarFlor() {
  const stage = document.querySelector(".instrument");
  const canvas = document.createElement("canvas"),
    ctx = canvas.getContext("2d");
  if (!ctx || !window.ResizeObserver || !window.IntersectionObserver) return;
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  let width,
    height,
    active = false,
    start,
    amount = 0,
    target = 0,
    previous = 0,
    frame = 0;
  const { sin, cos } = Math;
  function measure() {
    width = stage.clientWidth;
    height = stage.clientHeight;
    const ratio = Math.min(2, devicePixelRatio);
    canvas.width = width * ratio;
    canvas.height = height * ratio;
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    stage.classList.remove("live");
    wake();
  }
  // t indica o progresso da abertura. k é a posição horizontal suavizada.
  function flower(t, k) {
    const radius = Math.min(width, height) * 0.46;
    ctx.save();
    ctx.translate(width * 0.5, height * 0.5);
    ctx.rotate(t * 0.84 + k * 1.8);
    for (let n = 0; n < 34; n++) {
      ctx.rotate(2.4);
      const r =
        radius * (1 - n / 48) * (0.87 + 0.13 * sin(t * 8 + n * 0.85 + k * 5));
      ctx.fillStyle = n < 15 ? "#f34921" : n < 24 ? "#ff7514" : "#1d39ae";
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.bezierCurveTo(-r * 0.46, -r * 0.4, -r * 0.19, -r * 0.99, 0, -r);
      ctx.bezierCurveTo(r * 0.41, -r * 0.79, r * 0.39, -r * 0.49, 0, 0);
      ctx.fill();
      ctx.strokeStyle = n < 24 ? "#761c06" : "#ffc400";
      ctx.lineWidth = 0.65;
      for (let j = -6; j < 7; j++) {
        ctx.beginPath();
        ctx.moveTo(0, 0);
        ctx.quadraticCurveTo(j * r * 0.068, -r * 0.56, 0, -r);
        ctx.stroke();
      }
    }
    ctx.restore();
  }

  function step(now) {
    frame = 0;
    if (!active) return;
    start ??= now;
    const t = reduced.matches ? 1 : Math.min(1, (now - start) / 3200);
    const ease = reduced.matches
      ? 1
      : 1 - Math.exp(-Math.min(60, now - previous) / 105);
    previous = now;
    amount += (target - amount) * ease;
    ctx.clearRect(0, 0, width, height);
    flower(1 - (1 - t) ** 2, amount);
    stage.classList.add("live");
    if (t < 1 || Math.abs(amount - target) > 0.002) wake();
  }
  // Um único quadro pendente. A flor em repouso não mantém o loop ativo.
  function wake() {
    if (active && !frame) frame = requestAnimationFrame(step);
  }
  stage.addEventListener("pointermove", (e) => {
    if (reduced.matches) return;
    target = ((e.clientX - stage.getBoundingClientRect().left) / width) * 2 - 1;
    wake();
  });
  stage.addEventListener("pointerdown", () => {
    start = undefined;
    wake();
  });
  stage.addEventListener("pointerleave", () => {
    target = 0;
    wake();
  });
  reduced.addEventListener("change", () => {
    target = 0;
    wake();
  });
  canvas.setAttribute("aria-hidden", "true");
  stage.append(canvas);
  // Keep the fallback visible until the first actual drawing.
  function syncControl() {
    if (reduced.matches) { stage.removeAttribute("role"); stage.removeAttribute("tabindex"); stage.removeAttribute("aria-label"); }
    else { stage.setAttribute("role", "button"); stage.tabIndex = 0; stage.setAttribute("aria-label", "Flor generativa: pressione Enter ou espaço para repetir a abertura"); }
  }
  syncControl();
  reduced.addEventListener("change", syncControl);
  stage.addEventListener("keydown", (e) => {
    if (!reduced.matches && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); start = undefined; target = 0; wake(); }
  });
  stage.addEventListener("pointercancel", () => { target = 0; wake(); });
  new IntersectionObserver(([entry]) => {
    active = entry.isIntersecting;
    if (!active && frame) { cancelAnimationFrame(frame); frame = 0; }
    wake();
  }).observe(stage);
  new ResizeObserver(measure).observe(stage);
  measure();
}
iniciarFlor();

// R08 — melhoria progressiva do índice; details permanece funcional sem JS.
const siteIndex = document.querySelector('.site-index');
const indexSummary = siteIndex.querySelector('summary');
siteIndex.addEventListener('keydown', e => {
  if (e.key === 'Escape' && siteIndex.open) { e.preventDefault(); siteIndex.open = false; indexSummary.focus(); }
});
siteIndex.querySelectorAll('nav a').forEach(link => link.addEventListener('click', () => {
  siteIndex.open = false;
  const destination = document.getElementById(link.hash.slice(1));
  if (destination) { if (!destination.matches('a,button,[tabindex]')) destination.tabIndex = -1; destination.focus({preventScroll:true}); }
}));
document.addEventListener('pointerdown', e => { if (siteIndex.open && !siteIndex.contains(e.target)) siteIndex.open = false; });
