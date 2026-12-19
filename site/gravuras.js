// Cada prancha tem endereço próprio. Voltar leva à página de origem.
const prints = [...document.querySelectorAll(".print")];
const proofs = [...document.querySelectorAll(".proofs a")];
const turn = document.querySelector(".turn");
document.querySelector(".proofs").style.setProperty("--plate-count", String(prints.length));
let current = 0;
// A lente reutiliza a matriz vetorial. A posição relativa sobre a impressão
// mantém o detalhe sob a lente quando a página muda de tamanho.
const loupe = document.querySelector(".loupe");
const hint = document.querySelector("#lens-tip");
let glass;
function closeGlass() {
  if (!glass) return;
  const { board, lens, events, size } = glass;
  events.abort();
  size.disconnect();
  lens.remove();
  board.classList.remove("inspecting");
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
  const detail = art.cloneNode();
  lens.className = "lens";
  lens.setAttribute("aria-hidden", "true");
  detail.alt = "";
  lens.append(detail);
  board.append(lens);
  board.classList.add("inspecting");
  board.tabIndex = 0;
  board.setAttribute("role", "group");
  board.setAttribute("aria-label", "Detalhe de " + proofs[current].getAttribute("aria-label"));
  board.setAttribute("aria-describedby", hint.id);
  hint.hidden = false;
  loupe.setAttribute("aria-pressed", "true");
  loupe.querySelector("span").textContent = "Fechar lupa";
  let x = .5, y = .5;
  const zoom = 2.6;
  const bound = (n, max = 1) => Math.max(0, Math.min(n, max));
  function draw() {
    const w = board.clientWidth, h = board.clientHeight;
    const r = lens.clientWidth / 2;
    const left = bound(x * w - r, w - 2 * r);
    const top = bound(y * h - r, h - 2 * r);
    lens.style.transform = 'translate(' + left + 'px,' + top + 'px)';
    // Controle independente do recorte nas bordas, inclusive nas capas inclinadas.
    detail.style.left = (r - (x * w - art.offsetLeft) * zoom) + "px";
    detail.style.top = (r - (y * h - art.offsetTop) * zoom) + "px";
  }
  const size = new ResizeObserver(() => {
    detail.style.width = art.offsetWidth * zoom + "px";
    detail.style.height = art.offsetHeight * zoom + "px";
    draw();
  });
  size.observe(board);
  const events = new AbortController();
  const options = { signal: events.signal };
  function track(event) {
    if (!event.isPrimary) return;
    const box = board.getBoundingClientRect();
    x = bound((event.clientX - box.left) / box.width);
    y = bound((event.clientY - box.top) / box.height);
    draw();
  }
  board.addEventListener("pointerdown", event => {
    if (event.isPrimary) board.setPointerCapture(event.pointerId);
    track(event);
  }, options);
  board.addEventListener("pointermove", track, options);
  board.addEventListener("keydown", event => {
    const direction = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] };
    if (!Object.hasOwn(direction, event.key) || event.altKey || event.metaKey || event.ctrlKey) return;
    event.preventDefault();
    event.stopPropagation();
    const [dx, dy] = direction[event.key];
    x = bound(x + dx * .06);
    y = bound(y + dy * .06);
    draw();
  }, options);
  glass = { board, lens, events, size };
  board.focus({ preventScroll: true });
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
