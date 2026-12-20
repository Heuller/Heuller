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
  // O pólen parte do miolo junto com a última corola. A prancha final fica livre.
  if (t > .34 && t < 1 && !document.documentElement.classList.contains("dark")) {
    for (let i=0;i<11;i++) {
      const u=(t-.34-(i%4)*.048)/.51;
      if(u<=0||u>=1)continue;
      const a=petals[i*3].angle+1.2+sin(PI*u)*.11;
      const r=28+(168+18*sin(i*5))*(1-(1-u)**1.65);
      ctx.globalAlpha=.93*sin(PI*u)**.7;
      ctx.beginPath();
      ctx.ellipse(cos(a)*r+12*u*u,sin(a)*r-28*u*u,2.1+i%3,1.6+.44*(i%3),a+u*2,0,2*PI);
      ctx.fillStyle=i%3===0?"#f9c842":"#ffdc81";
      ctx.fill();ctx.strokeStyle="#99401c";ctx.lineWidth=.75;ctx.stroke();
    }
  }
  ctx.restore();
}

function iniciarFlor() {
  const stage = document.querySelector(".instrument");
  const canvas = document.createElement("canvas");
  const ctx = canvas.getContext("2d");
  if (!ctx || !window.Path2D || !window.ResizeObserver || !window.IntersectionObserver) return;
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const duration = 3200;
  const turn = 2 * PI;
  const drag = 1.08;     // resistência proporcional à velocidade, em 1/s
  const friction = .70;  // desaceleração final, em rad/s²
  let visible = false, elapsed = 0, previous, frame = 0;
  let amount = 0, target = 0, dirty = true;
  let angle = 0, speed = 0, gesture = null, lastSpin = 0;
  let hover = true;

  function wake() {
    if (visible && !document.hidden && !frame) frame = requestAnimationFrame(step);
  }

  function renderAngle() {
    // A pintura é a mesma durante o giro. Só a camada da flor se move.
    canvas.style.transform = 'rotate(' + angle + 'rad)';
    const degrees = Math.round(angle * 360 / turn) % 360;
    const value = String((degrees + 360) % 360);
    if (stage.getAttribute('aria-valuenow') !== value) {
      stage.setAttribute('aria-valuenow', value);
      stage.setAttribute('aria-valuetext', value + '°');
    }
  }

  function coast(now) {
    if (!speed || now <= lastSpin) return;
    // Integração exata até o instante de parada, mesmo se um quadro atrasar.
    const v = Math.abs(speed), sign = Math.sign(speed);
    const stop = Math.log1p(drag * v / friction) / drag;
    const dt = Math.min(stop, (now - lastSpin) / 1000);
    const loss = (v + friction / drag) * -Math.expm1(-drag * dt);
    angle += sign * (loss - friction * dt) / drag;
    speed = dt >= stop ? 0 : sign * (v - loss);
    lastSpin = now;
    renderAngle();
  }

  function step(now) {
    frame = 0;
    const delta = previous === undefined ? 0 : Math.max(0, now - previous);
    previous = now;
    coast(now);
    if (dirty || elapsed < duration || amount !== target) {
      elapsed = Math.min(duration, elapsed + delta);
      amount += (target - amount) * (1 - Math.exp(-Math.min(60, delta) / 105));
      if (Math.abs(amount - target) < .002) amount = target;
      ctx.clearRect(0, 0, flowerSize, flowerSize);
      drawFlower(ctx, elapsed / duration, amount);
      stage.classList.add('live');
      dirty = false;
    }
    if (elapsed < duration || amount !== target || speed) wake();
    else previous = undefined;
  }

  function cancel() {
    speed = 0;
    const id = gesture?.id;
    gesture = null;
    if (id !== undefined && stage.hasPointerCapture(id)) stage.releasePointerCapture(id);
  }
  function syncVisibility() {
    if (!visible || document.hidden) {
      cancel();
      cancelAnimationFrame(frame);
      frame = 0;
      previous = undefined;
    } else wake();
  }
  function measure() {
    const side = Math.round(stage.clientWidth * Math.min(2, devicePixelRatio));
    if (!side || (side === canvas.width && side === canvas.height)) return;
    cancel();
    canvas.width = canvas.height = side;
    ctx.setTransform(side / flowerSize, 0, 0, side / flowerSize, 0, 0);
    dirty = true;
    wake();
  }
  function syncMotion() {
    cancel();
    previous = undefined;
    elapsed = reduced.matches ? duration : 0;
    amount = target = 0;
    dirty = true;
    wake();
  }

  function begin(e) {
    if (!e.isPrimary) { cancel(); return; }
    if (e.button !== 0 || gesture) return;
    // Tocar novamente detém a rotação na posição atual.
    speed = 0;
    hover = false;
    target = amount;
    const rect = stage.getBoundingClientRect();
    const r = rect.width / 2;
    const cx = rect.left + r, cy = rect.top + r;
    const x = e.clientX - cx, y = e.clientY - cy;
    gesture = { id:e.pointerId, cx, cy, r, x, y, time:e.timeStamp,
      mode:'', velocity:0, moved:false };
    stage.setPointerCapture(e.pointerId);
  }

  function move(e) {
    const g = gesture;
    const x = e.clientX - g.cx, y = e.clientY - g.cy;
    const dx = x - g.x, dy = y - g.y;
    if (!g.mode) {
      if (Math.hypot(dx,dy) < 5) return;
      // O navegador continua responsável pela rolagem vertical e pela pinça.
      if (e.pointerType === 'touch' && Math.abs(dy) > Math.abs(dx)) {
        cancel();
        return;
      }
      // Perto do miolo não há ângulo estável. Aceitar uma varredura horizontal.
      g.mode = Math.abs(g.y) < .32*g.r && Math.abs(dx) >= Math.abs(dy) ? 'line' : 'arc';
    }
    const dt = Math.max(1, e.timeStamp - g.time);
    if (!dx && !dy) return;
    let change;
    if (g.mode === 'line') {
      change = dx / (.62 * g.r);
    } else {
      // Ângulo assinado entre raios sucessivos, sem salto ao cruzar ±π.
      const dead = .19*g.r;
      const dot = g.x*x + g.y*y;
      const cross = g.x*y - g.y*x;
      change = Math.atan2(cross, Math.max(dot, dead*dead));
    }
    angle += change;
    const instant = Math.max(-24, Math.min(24, change * 1000 / dt));
    const blend = g.moved ? -Math.expm1(-dt/40) : 1;
    g.velocity += (instant - g.velocity) * blend;
    g.x = x; g.y = y; g.time = e.timeStamp; g.moved = true;
    renderAngle();
  }

  stage.addEventListener('pointerdown',begin);
  stage.addEventListener('pointermove',e=>{
    if (gesture?.id === e.pointerId) {
      const samples = e.getCoalescedEvents?.() || [];
      for (const point of samples) {
        if (!gesture) return;
        move(point);
      }
      if (gesture) move(e);
    } else if (!gesture && hover && e.pointerType === 'mouse' && !reduced.matches) {
      const box = stage.getBoundingClientRect();
      target = Math.max(-1, Math.min(1, 2*(e.clientX-box.left)/box.width-1));
      wake();
    }
  });
  stage.addEventListener('pointerup',e=>{
    if (gesture?.id !== e.pointerId) return;
    const g = gesture;
    if (g.moved) move(e);
    const rest = Math.max(0,e.timeStamp - g.time);
    const impulse = g.velocity * Math.exp(-Math.max(0,rest-24)/37);
    cancel();
    if (reduced.matches || !g.moved || rest > 130 || Math.abs(impulse)<.35) return;
    speed = 16.8 * Math.tanh(impulse / 16.8);
    lastSpin = performance.now();
    wake();
  });
  for (const type of ['pointercancel','lostpointercapture']) {
    stage.addEventListener(type,e=>{ if (gesture?.id === e.pointerId) cancel(); });
  }
  stage.addEventListener('pointerleave',e=>{
    if (!gesture && hover && e.pointerType === 'mouse') { target=0; wake(); }
  });
  stage.addEventListener('dragstart',e=>e.preventDefault());
  stage.addEventListener('keydown',e=>{
    const direction = {ArrowLeft:-1,ArrowDown:-1,ArrowRight:1,ArrowUp:1,PageUp:3,PageDown:-3}[e.key];
    if (!direction && e.key!=='Home' && e.key!=='End') return;
    e.preventDefault();
    cancel();
    hover = false; target = amount;
    if (direction) angle += direction * turn/24;
    else angle = e.key==='Home' ? 0 : 359*turn/360;
    renderAngle();
  });

  stage.setAttribute('role','slider');
  stage.setAttribute('aria-label','Girar a flor');
  stage.setAttribute('aria-valuemin','0');
  stage.setAttribute('aria-valuemax','359');
  stage.tabIndex = 0;
  stage.style.overflow = 'hidden';
  stage.style.userSelect = 'none';
  canvas.style.pointerEvents = 'none';
  canvas.setAttribute('aria-hidden','true');
  stage.append(canvas);
  renderAngle();
  reduced.addEventListener('change', syncMotion);
  document.addEventListener('visibilitychange', syncVisibility);
  window.addEventListener('pagehide', cancel);
  syncMotion();
  measure();
  new ResizeObserver(measure).observe(stage);
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    syncVisibility();
  }).observe(stage);
}
if (typeof document !== "undefined") iniciarFlor();
