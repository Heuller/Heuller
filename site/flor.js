// Desdobramento. O Canvas e a gravura estática usam o mesmo desenho em 500 × 500.
const flowerSize = 500;
const petalCount = 34;
const segments = 28;
const { cos, sin, PI } = Math;
const smooth = (value) => {
  const x = Math.max(0, Math.min(1, value));
  return x * x * (3 - 2 * x);
};

// Medidas que não mudam durante a abertura.
const sections = Array.from({ length: segments + 1 }, (_, i) => {
  const u = i / segments;
  return {
    u,
    arc: sin(PI * u),
    offset: 0.022 * sin(2 * PI * u),
    width: 0.277 * (4 * u * (1 - u)) ** 0.75 * (0.77 + 0.33 * u),
  };
});
const petals = Array.from({ length: petalCount }, (_, n) => {
  const angle = n * 2.4;
  return {
    angle,
    core: n >= 24,
    start: (0.32 * n) / 33 + 0.032 * (1 + sin(angle)),
    duration: 0.6 + 0.09 * cos(angle),
    sway: 0.036 * sin(n * 2),
    length: flowerSize * 0.46 * (1 - n / 48),
    phase: 8 + n * 0.85,
    twist: sections.map(({ u }) => 0.28 * sin(angle + u * 2.5)),
    colors:
      n >= 24
        ? ["#081973", "#0925a3", "#1638c9", "#264ffd"]
        : n < 15
          ? ["#9b2010", "#cc2d12", "#f4491c", "#ff5a20"]
          : ["#ab3910", "#e14e0d", "#ff7814", "#ffa323"],
  };
});

// A base se desdobra primeiro. As nervuras acompanham o relevo da pétala.
function petalShape(petal, pace, angle, radius) {
  let reach = 0,
    height = 0;
  const c = cos(angle),
    s = sin(angle);
  const spine = sections.map(({ u, arc, width, offset }, i) => {
    const wave = smooth((pace - 0.24 * u) / 0.76);
    const slope = (1 - wave) * (0.85 + 0.62 * u) + wave * (0.28 - 0.48 * u) + 0.12 * arc * sin(PI * wave);
    if (i) {
      reach += cos(slope) / segments;
      height += sin(slope) / segments;
    }
    return {
      reach,
      height,
      offset,
      width: width * (0.41 + 0.59 * wave),
      lift: 0.33 * (1 - wave) + 0.13 * arc,
      twist: petal.twist[i] * (0.65 + 0.35 * wave),
    };
  });

  // Projeção ortográfica. v vai da borda esquerda (-1) à direita (+1).
  function point(i, v, path) {
    const p = spine[i];
    const wing = p.width * v;
    const bend = p.twist + v * p.lift;
    const depth = p.height + wing * sin(bend);
    const x = wing * cos(bend) - p.offset;
    const px = radius * (c * x + s * p.reach);
    const py = radius * ((s * x - c * p.reach) * 0.994 - 0.11 * depth);
    // Evita alocar um par de coordenadas para cada segmento das nervuras.
    if (path) path.lineTo(px, py);
    else return [px, py];
  }
  const edge = new Path2D();
  edge.moveTo(0, 0);
  for (let i = 1; i <= segments; i++) point(i, 1, edge);
  for (let i = segments - 1; i >= 0; i--) point(i, -1, edge);
  edge.closePath();

  const ribs = new Path2D();
  for (let j = -6; j <= 6; j++) {
    ribs.moveTo(0, 0);
    for (let i = 1; i <= segments; i++) point(i, j / 7.1, ribs);
  }

  const fromLeft = c + 0.45 * s > 0;
  const side = fromLeft ? -1 : 1;
  const rim = new Path2D();
  rim.moveTo(...point(11, side));
  for (let i = 12; i <= segments; i++) point(i, side, rim);
  return { edge, ribs, rim, fromLeft, tip: point(segments, 0), left: point(15, -1), right: point(15, 1) };
}

function drawFlower(ctx, t, pointer = 0) {
  ctx.save();
  ctx.translate(flowerSize / 2, flowerSize / 2);
  // O gesto gira a gravura inteira sem inverter a luz de cada pétala.
  ctx.rotate(pointer * 1.8);
  const rotation = 0.84 - 0.29 * (1 - smooth(t));
  for (const petal of petals) {
    const pace = (t - petal.start) / petal.duration;
    const open = smooth(pace);
    const angle = petal.angle + 2.4 + rotation + petal.sway * (1 - open);
    const radius = petal.length * (0.87 + 0.13 * sin(petal.phase + pointer * 5));
    const { edge, ribs, rim, fromLeft, tip, left, right } = petalShape(petal, pace, angle, radius);
    const tint = ctx.createLinearGradient(0, 0, ...tip);
    [0, 0.48, 0.84, 1].forEach((u, j) => tint.addColorStop(u, petal.colors[j]));
    ctx.fillStyle = tint;
    ctx.fill(edge);

    const side = ctx.createLinearGradient(...left, ...right);
    side.addColorStop(0, fromLeft ? "#fff6a748" : "#2f06266b");
    side.addColorStop(0.48 + 0.18 * sin(petal.angle + open * 2), "#ffda8200");
    side.addColorStop(1, fromLeft ? "#23052455" : "#ffefa145");
    ctx.globalAlpha = petal.core ? 0.54 : 0.88;
    ctx.fillStyle = side;
    ctx.fill(edge);
    ctx.globalAlpha = 1;
    ctx.lineWidth = flowerSize / 860;
    ctx.strokeStyle = petal.core ? "#ffcb16ed" : "#7d230ac4";
    ctx.stroke(ribs);
    ctx.strokeStyle = petal.core ? "#ffc148" : "#892111bb";
    ctx.stroke(edge);
    ctx.strokeStyle = petal.core ? "#ffcf58" : "#ffc15da8";
    ctx.lineWidth = flowerSize / 780;
    ctx.stroke(rim);
  }
  ctx.restore();
}

function iniciarFlor() {
  const stage = document.querySelector(".instrument");
  const replay = document.querySelector(".replay");
  const canvas = document.createElement("canvas");
  const ctx = canvas.getContext("2d");
  if (!ctx || !window.Path2D || !window.ResizeObserver || !window.IntersectionObserver) return;
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const duration = 3200;
  let visible = false,
    elapsed = 0,
    previous,
    frame = 0,
    amount = 0,
    target = 0;

  function wake() {
    if (visible && !document.hidden && !frame) frame = requestAnimationFrame(step);
  }
  function syncVisibility() {
    if (!visible || document.hidden) {
      cancelAnimationFrame(frame);
      frame = 0;
      previous = undefined;
    } else wake();
  }
  function step(now) {
    frame = 0;
    const delta = previous === undefined ? 0 : Math.max(0, now - previous);
    previous = now;
    elapsed = Math.min(duration, elapsed + delta);
    amount += (target - amount) * (1 - Math.exp(-Math.min(60, delta) / 105));
    if (Math.abs(amount - target) < 0.002) amount = target;
    ctx.clearRect(0, 0, flowerSize, flowerSize);
    drawFlower(ctx, elapsed / duration, amount);
    stage.classList.add("live");
    if (elapsed < duration || amount !== target) wake();
  }

  function measure() {
    const side = Math.round(stage.clientWidth * Math.min(2, devicePixelRatio));
    if (!side || (side === canvas.width && side === canvas.height)) return;
    canvas.width = canvas.height = side;
    ctx.setTransform(side / flowerSize, 0, 0, side / flowerSize, 0, 0);
    stage.classList.remove("live");
    wake();
  }
  function restart() {
    if (reduced.matches) return;
    previous = undefined;
    elapsed = amount = target = 0;
    wake();
  }
  function resetPointer() {
    if (target === 0) return;
    target = 0;
    wake();
  }
  function syncMotion() {
    replay.hidden = reduced.matches;
    if (reduced.matches) {
      stage.removeAttribute("role");
      stage.removeAttribute("tabindex");
      stage.removeAttribute("aria-label");
      elapsed = duration;
      amount = target = 0;
    } else {
      stage.setAttribute("role", "button");
      stage.tabIndex = 0;
      stage.setAttribute("aria-label", "Flor generativa: pressione Enter ou espaço para repetir a abertura");
    }
    wake();
  }
  stage.addEventListener("pointermove", (e) => {
    if (reduced.matches) return;
    const box = stage.getBoundingClientRect();
    target = Math.max(-1, Math.min(1, (2 * (e.clientX - box.left)) / box.width - 1));
    wake();
  });
  stage.addEventListener("pointerleave", resetPointer);
  stage.addEventListener("pointercancel", resetPointer);
  // O clique preserva o toque de rolagem e a ativação por tecnologia assistiva.
  stage.addEventListener("click", restart);
  replay.addEventListener("click", restart);
  stage.addEventListener("keydown", (e) => {
    if (!reduced.matches && (e.key === "Enter" || e.key === " ")) {
      e.preventDefault();
      if (!e.repeat) restart();
    }
  });
  reduced.addEventListener("change", syncMotion);
  document.addEventListener("visibilitychange", syncVisibility);
  canvas.setAttribute("aria-hidden", "true");
  stage.append(canvas);
  syncMotion();
  measure();
  new ResizeObserver(measure).observe(stage);
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    syncVisibility();
  }).observe(stage);
}
if (typeof document !== "undefined") iniciarFlor();
