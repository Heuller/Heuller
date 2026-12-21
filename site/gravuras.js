// Cada prancha tem endereço próprio. Voltar leva à página de origem.
const prints = [...document.querySelectorAll(".print")];
const proofs = [...document.querySelectorAll(".proofs a")];
const turn = document.querySelector(".turn");
document.querySelector(".proofs").style.setProperty("--plate-count", String(prints.length));
let current = 0;
// LG3 · Cristal. O núcleo é a própria gravura em escala. Só a periferia
// comprime a imagem, com um mapa radial reutilizado nas dezesseis pranchas.
let lensMap;
const stillGlass = matchMedia("(prefers-reduced-motion: reduce)");
function curveRim(field, diameter) {
  if (!CSS.supports("filter", "url(#loupe-optics)")) return;
  if (!lensMap) {
    const canvas = document.createElement("canvas");
    const side = 320;
    canvas.width = canvas.height = side;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;
    const map = ctx.createImageData(side, side);
    // A caixa óptica tem 12,5% de reserva por lado para as amostras da borda.
    for (let j = 0; j < side; j++) {
      for (let i = 0; i < side; i++) {
        const index = (j * side + i) * 4;
        const dx = i + .5 - side/2, dy = j + .5 - side/2;
        const distance = Math.sqrt(dx * dx + dy * dy);
        const u = Math.min(1, Math.max(0, (distance / (.4 * side) - .70) / .30));
        const displacement = 127 * u * u / (distance || 1);
        map.data[index] = 128 + displacement * dx;
        map.data[index + 1] = 128 + displacement * dy;
        map.data[index + 3] = 255;
      }
    }
    ctx.putImageData(map, 0, 0);
    document.body.insertAdjacentHTML("beforeend",
      '<svg aria-hidden="true" width="0" height="0" style="position:absolute;top:0;left:0">' +
      '<defs><filter id="loupe-optics" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">' +
      '<feImage x="0" y="0" width="100%" height="100%" preserveAspectRatio="none" result="bend"/>' +
      '<feDisplacementMap in="SourceGraphic" in2="bend" xChannelSelector="R" yChannelSelector="G"/>' +
      '</filter></defs></svg>');
    const filter = document.getElementById("loupe-optics");
    filter.firstElementChild.setAttribute("href", canvas.toDataURL());
    lensMap = filter.lastElementChild;
  }
  lensMap.setAttribute("scale", diameter * .20);
  field.classList.add("curved");
}

const loupe = document.querySelector(".loupe");
const hint = document.querySelector("#lens-tip");
let glass;
function closeGlass() {
  if (!glass) return;
  const { board, lens, point, events, size } = glass;
  events.abort();
  size.disconnect();
  lens.remove();
  point.remove();
  board.classList.remove("inspecting", "touching", "pressed");
  for (const name of ["tabindex", "aria-describedby", "aria-label", "role"]) board.removeAttribute(name);
  hint.hidden = true;
  loupe.setAttribute("aria-pressed", "false");
  loupe.querySelector("span").textContent = "Lupa";
  glass = null;
}
function openGlass() {
  const board = prints[current].querySelector(".impression");
  const art = board.querySelector("img");
  const lens = document.createElement("div");
  const field = document.createElement("div");
  const point = document.createElement("span");
  const detail = art.cloneNode();
  lens.className = "lens";
  field.className = "lens-field";
  point.className = "lens-point";
  point.setAttribute("aria-hidden", "true");
  lens.setAttribute("aria-hidden", "true");
  detail.alt = "";
  detail.loading = "eager";
  field.append(detail);
  lens.append(field);
  board.append(lens, point);
  board.classList.add("inspecting");
  board.tabIndex = 0;
  board.setAttribute("role", "group");
  board.setAttribute("aria-label", "Detalhe de " + proofs[current].getAttribute("aria-label"));
  board.setAttribute("aria-describedby", hint.id);
  hint.hidden = false;
  loupe.setAttribute("aria-pressed", "true");
  loupe.querySelector("span").textContent = "Fechar lupa";

  const zoom = 2.6;
  const clamp = (v, lo, hi) => Math.max(lo, Math.min(v, hi));
  const events = new AbortController();
  const options = { signal: events.signal };
  let x = .5, y = .5, active = null, touch = false, frame = 0;
  let w, h, radius, originX, originY, upperSpace;
  let side, settle;

  function draw() {
    frame = 0;
    // O ponto inspecionado independe da posição física da lente.
    const px = x * w, py = y * h;
    let left = clamp(px - radius, 0, w - 2 * radius);
    const top = touch
      ? clamp(py - 2 * radius - 20, -upperSpace, h - 2 * radius)
      : clamp(py - radius, 0, h - 2 * radius);
    // Quando a lente esbarra no alto, ela contorna o dedo pelo lado livre.
    if (touch) {
      const dy = py - (top + radius);
      const margin = Math.min(18, w / 2 - 2 * radius + 3);
      const reach = Math.sqrt(Math.max(0, (radius + margin) ** 2 - dy ** 2));
      if (reach === 0 || !side) side = x <= .5 ? 1 : -1;
      if (side * (px - w / 2) > 3) side *= -1;
      left = clamp(px - radius + side * reach, 0, w - 2 * radius);
    }
    lens.style.translate = left + 'px ' + top + 'px';
    // A translação individual preserva a inclinação original de cada capa.
    const sx = 1.25 * radius - (px - originX) * zoom;
    const sy = 1.25 * radius - (py - originY) * zoom;
    detail.style.translate = sx + "px " + sy + "px";
    if (touch) point.style.transform = "translate(" + px + "px," + py + "px)";
    const light = stillGlass.matches ? 0 : (x - .5) * 48 + (y - .5) * 24;
    lens.style.setProperty("--inclination", light.toFixed(1) + "deg");
  }
  function schedule() {
    if (!frame) frame = requestAnimationFrame(draw);
  }
  function measure() {
    w = board.clientWidth;
    h = board.clientHeight;
    originX = art.offsetLeft;
    originY = art.offsetTop;
    const d = Math.round(Math.min(w * .76, h * .84, 264, Math.max(132, w * .46)));
    radius = d / 2;
    lens.style.width = d + "px";
    upperSpace = Math.max(0, Math.min(d*.83, board.getBoundingClientRect().top - turn.getBoundingClientRect().bottom - 9));
    detail.style.width = art.offsetWidth * zoom + "px";
    detail.style.height = art.offsetHeight * zoom + "px";
    curveRim(field, d);
    schedule();
  }
  const size = new ResizeObserver(measure);
  size.observe(board);
  size.observe(art);
  size.observe(hint);
  events.signal.addEventListener("abort", () => cancelAnimationFrame(frame));

  function track(event) {
    if (!event.isPrimary || (active !== null && active !== event.pointerId)) return;
    settle?.cancel();
    const rect = board.getBoundingClientRect();
    if (touch) {
      upperSpace = Math.max(0, Math.min(1.66 * radius, rect.top - 8, rect.top - turn.getBoundingClientRect().bottom - 9));
    }
    x = clamp((event.clientX - rect.left) / rect.width, 0, 1);
    y = clamp((event.clientY - rect.top) / rect.height, 0, 1);
    schedule();
  }
  board.addEventListener("pointerdown", event => {
    if (!event.isPrimary || event.button !== 0) return;
    active = event.pointerId;
    touch = event.pointerType === "touch";
    side = 0;
    board.setPointerCapture(active);
    board.classList.toggle("touching", touch);
    board.classList.add("pressed");
    track(event);
  }, options);
  board.addEventListener("pointermove", track, options);
  function release(event) {
    if (event.pointerId !== active) return;
    if (event.type === "pointerup") track(event);
    const from = lens.style.translate;
    const animate = touch && !stillGlass.matches && lens.animate && from;
    active = null;
    touch = false;
    board.classList.remove("touching", "pressed");
    cancelAnimationFrame(frame);
    draw();
    if (animate) {
      settle = lens.animate([{translate: from}, {translate: lens.style.translate}],
        { duration: 205, easing: "cubic-bezier(.22,.78,.32,1.04)" });
    }
  }
  for (const name of ["pointerup", "pointercancel", "lostpointercapture"]) board.addEventListener(name, release, options);
  board.addEventListener("keydown", event => {
    const direction = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] };
    if (!Object.hasOwn(direction, event.key) || event.altKey || event.metaKey || event.ctrlKey) return;
    event.preventDefault();
    event.stopPropagation();
    settle?.cancel();
    const [dx, dy] = direction[event.key];
    const step = event.shiftKey ? .012 : .05;
    x = clamp(x + dx * step, 0, 1);
    y = clamp(y + dy * step, 0, 1);
    schedule();
  }, options);
  glass = { board, lens, point, events, size };
  measure();
  board.focus({ preventScroll: true });
  function reveal() {
    const rect = board.getBoundingClientRect();
    if (rect.height < innerHeight && (rect.bottom > innerHeight || rect.top < 0)) {
      board.scrollIntoView({block:"nearest",behavior:"instant"});
    }
  }
  reveal();
  window.addEventListener("resize", () => {
    if (document.activeElement === board) reveal();
  }, options);
}
loupe.hidden = !("ResizeObserver" in window);
loupe.onclick = () => glass ? closeGlass() : openGlass();


function turnTo(index, updateAddress = true) {
  closeGlass();
  const next = (index + prints.length) % prints.length;
  prints[next].style.setProperty("--angle", index < current ? "30deg" : "-30deg");
  current = next;
  for (const [i, page] of prints.entries()) {
    page.hidden = i !== current;
    if (i === current) proofs[i].setAttribute("aria-current", "true");
    else proofs[i].removeAttribute("aria-current");
  }
  if (updateAddress && location.protocol !== "file:") history.replaceState(null, "", proofs[current].hash);
}
function fromAddress() {
  turnTo(Math.max(0, proofs.findIndex((link) => link.hash === location.hash)), false);
}
fromAddress();
window.addEventListener("hashchange", fromAddress);
turn.hidden = false;
turn.firstElementChild.onclick = () => turnTo(current - 1);
turn.lastElementChild.onclick = () => turnTo(current + 1);
for (const [i, link] of proofs.entries()) {
  link.addEventListener("click", (event) => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    turnTo(i);
    if (turn.getBoundingClientRect().bottom < 0) {
      turn.firstElementChild.focus({ preventScroll: true });
      turn.parentElement.scrollIntoView({ block: "start" });
    }
  });
}
document.addEventListener("keydown", (event) => {
  if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey ||
      event.target.closest("header,footer") || menu.classList.contains("expanded")) return;
  if (glass && event.key === "Escape") {
    closeGlass();
    loupe.focus();
    return;
  }
  if (event.key === "ArrowRight" || event.key === "ArrowLeft") {
    event.preventDefault();
    turnTo(current + (event.key === "ArrowRight" ? 1 : -1));
  }
});
let start;
const edition = document.querySelector(".edition");
edition.addEventListener("pointerdown", (event) => {
  start = !glass && event.isPrimary && event.pointerType === "touch" && event.target.closest(".impression")
    ? event : null;
});
edition.addEventListener("pointercancel", () => { start = null; });
edition.addEventListener("pointerup", (event) => {
  if (!start || event.pointerId !== start.pointerId) return;
  const dx = event.clientX - start.clientX;
  if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(event.clientY - start.clientY) * 1.5) {
    turnTo(current + (dx < 0 ? 1 : -1));
  }
  start = null;
});

const printBook = document.querySelector(".print-book");
printBook.hidden = false;
printBook.addEventListener("click", () => window.print());

// Usar somente a rota de origem do próprio portfólio, sem campos de formulário.
if (document.referrer) {
  const from = new URL(document.referrer);
  const file = from.pathname.split("/").pop() || "index.html";
  if (from.origin===location.origin && /^(index|servicos|sobre|contato|gabi|braghin|jackeline|prisma|fpb|oficina|atlas|atelie|humanidades|prisma-laboratorio|fpb-laboratorio)\.html$/.test(file)) {
    const link = document.querySelector(".album-actions .origin");
    const dest = new URL(file, location.href);
    for(const key of ["via","modo"]) if (from.searchParams.get(key)==="indice") dest.searchParams.set(key,"indice");
    link.href = dest.href;
    link.hidden = false;
  }
}
