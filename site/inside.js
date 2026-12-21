window.addEventListener("pagereveal", event => {
  const origin = window.navigation?.activation?.from?.url;
  if (event.viewTransition && origin && /\/(index\.html)?$/.test(new URL(origin).pathname)) {
    const root = document.documentElement;
    root.classList.add("from-gallery");
    // Isolar a gravura de saída só durante a entrada pela exposição.
    // Na volta, a página recupera o nome da sua ilustração.
    root.classList.add("lifting-print");
    const restore = () => root.classList.remove("lifting-print");
    event.viewTransition.finished.then(restore, restore);
  }
});


// Abrir o serviço antes da navegação pela âncora. Posicionar o foco
// depois que o navegador terminar de localizar o fragmento.
function showService() {
  const target = document.getElementById(location.hash.slice(1));
  const item = target?.closest("details");
  if (item && !item.open) {
    item.open = true;
    item.scrollIntoView({ block: "start", behavior: "instant" });
  }
  return item && target === item ? item : null;
}
function focusService(item) {
  if (!item) return;
  // No WebKit a âncora ainda pode retirar o foco no primeiro quadro.
  requestAnimationFrame(() => requestAnimationFrame(() => {
    if (location.hash === "#" + item.id && document.activeElement === document.body)
      item.querySelector("summary").focus({ preventScroll: true });
  }));
}
const firstService = showService();
window.addEventListener("pageshow", event => {
  if (!event.persisted) focusService(firstService);
});
window.addEventListener("hashchange", () => focusService(showService()));

const still = matchMedia("(prefers-reduced-motion: reduce)");
const printFigure = document.querySelector(".front .engraving");
const motions = new Set();
function animate(el, frames, duration, delay = 0) {
  if (still.matches || !el) return;
  const motion = el.animate(frames, {
    duration,
    delay,
    fill: "backwards",
    easing: "cubic-bezier(.2,.65,.22,1)",
  });
  motions.add(motion);
  motion.onfinish = motion.oncancel = () => motions.delete(motion);
}
// O café assenta no pires antes de o vapor subir, fio por fio.
function coffee(figure) {
  animate(figure.querySelector(".cup"), [
    { transform: "translateY(-48px)" },
    { transform: "translateY(2px)", offset: .68 },
    { transform: "none" },
  ], 840);
  figure.querySelectorAll(".ripple").forEach((ring, i) => {
    animate(ring, [
      { transform: "scale(.14)", opacity: 0 },
      { opacity: .9, offset: .23 },
      { transform: "scale(.98)", opacity: 0 },
    ], 1050, 370 + i * 240);
  });
  figure.querySelectorAll(".steam path").forEach((thread, i) => {
    animate(thread, [
      { strokeDasharray: "1", strokeDashoffset: 1, transform: "translate(-9px, 9px)" },
      { strokeDasharray: "1", strokeDashoffset: .32, transform: "translate(6px, 1px)", offset: .52 },
      { strokeDasharray: "1", strokeDashoffset: 0, transform: "none" },
    ], 1880, 450 + i * 90);
  });
}

// As elipses giram no plano da chapa, antes da projeção em perspectiva.
function plates(figure) {
  for (const [layer, delta] of [[".top-plate", 118], [".base-plate", -118]]) {
    animate(figure.querySelector(layer), [
      { transform: "translateY(" + delta + "px)" },
      { transform: "none" },
    ], 1550);
  }
  figure.querySelectorAll(".top-plate ellipse").forEach((line) => {
    const angle = line.transform.baseVal.getItem(0).angle;
    animate(line, [
      { transform: "rotate(0deg)" },
      { transform: "rotate(" + angle + "deg)" },
    ], 1820, 235);
  });
}
function playPrint() {
  if (still.matches) return;
  const figure = printFigure;
  if (!figure) return;
  figure.getAnimations({ subtree: true }).forEach((animation) => animation.cancel());
  if (figure.querySelector(".cup")) coffee(figure);
  else plates(figure);
}
if (!("IntersectionObserver" in window)) playPrint();
still.addEventListener("change", () => {
  if (still.matches) motions.forEach((motion) => motion.cancel());
});
if ("IntersectionObserver" in window) {
  const reveal = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (entry.intersectionRatio < .45) continue;
        reveal.unobserve(entry.target);
        if (entry.target.matches(".engraving > svg")) {
          playPrint();
          continue;
        }
        if (entry.target.matches(".case-envelope")) {
          animate(entry.target.querySelector(".insert"), [
            { translate: "0 32%", rotate: "8deg" },
            { translate: "0 -5%", rotate: "-2deg", offset: .7 },
            { translate: "0 0", rotate: "0deg" },
          ], 1100);
          continue;
        }
        if (entry.target.matches(".prints")) {
          entry.target.querySelectorAll("img").forEach((card, i) => {
            animate(card, [
              { translate: (1 - i) * 76 + "% 12%", rotate: [9, -4, -13][i] + "deg" },
              { translate: "0 0", rotate: "0deg" },
            ], 940, i * 85);
          });
          continue;
        }
        if (entry.target.matches(".next-work img")) {
          animate(entry.target, [
            { translate: "12% 14%", rotate: "10deg" },
            { translate: "0 -4%", rotate: "-2deg", offset: .72 },
            { translate: "0 0", rotate: "0deg" },
          ], 900);
          continue;
        }
        if (entry.target.matches(".ending")) {
          animate(entry.target.firstElementChild, [
            { strokeDasharray: 1, strokeDashoffset: 1 },
            { strokeDasharray: 1, strokeDashoffset: 0 },
          ], 1080);
          animate(entry.target.lastElementChild, [
            { transform: "scale(.6) rotate(-14deg)", opacity: 0, offset: 0 },
            { transform: "scale(.6) rotate(-14deg)", opacity: 0, offset: .35 },
            { transform: "none", opacity: 1 },
          ], 1250);
          continue;
        }
        if (entry.target.matches(".orange")) {
          animate(entry.target.querySelector(".wheel"), [
            { transform: "translate(48px, -8px) rotate(28deg)" },
            { transform: "none" },
          ], 1250);
          animate(entry.target.querySelector(".blossom"), [
            { transform: "scale(.42) rotate(-56deg)" },
            { transform: "none" },
          ], 1750);
          continue;
        }
        if (entry.target.closest(".decisions")) {
          const lines = entry.target.querySelectorAll("[pathLength]");
          lines.forEach((line, i) =>
            animate(
              line,
              [
                { strokeDasharray: "1", strokeDashoffset: 1 },
                { strokeDasharray: "1", strokeDashoffset: 0 },
              ],
              1050 + i * 52,
            ),
          );
          entry.target.querySelectorAll('use[href="#nervuras"]').forEach((leaf, i) => {
            animate(leaf, [{ opacity: 0 }, { opacity: 1 }], 560, 350 + i * 65);
          });
          continue;
        }
        animate(entry.target, [{ transform: "rotate(-40deg) scale(.82)" }, { transform: "none" }], 1150);
      }
    },
    { threshold: 0.45 },
  );
  document
    .querySelectorAll(".engraving>svg,.case-envelope,.prints,.next-work img,.ending,.orange,.study-mark svg,.discipline>svg,.decisions .aside>svg")
    .forEach((el) => reveal.observe(el));
}

// Somente uma exportação com registros de arquivo tem esta figura.
const record = document.querySelector(".record");
if (record && typeof HTMLDialogElement !== "undefined") {
  const openButton = record.querySelector("button");
  const image = record.querySelector("img");
  const dialog = document.createElement("dialog");
  dialog.className = "record-view";
  dialog.setAttribute("aria-label", "Registro do projeto");
  dialog.innerHTML =
    '<div class="glass-tools"><button type="button" aria-pressed="false"><svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="M15 15l6 6M7 10h6"/><path d="M10 7v6"/></svg><span>Tamanho original</span></button><button type="button" autofocus>Fechar<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button></div><div class="viewport" tabindex="0" role="region" aria-label="Imagem do projeto"></div>';
  const [zoom, closeButton] = dialog.querySelectorAll("button");
  const viewport = dialog.querySelector(".viewport");
  const original = image.cloneNode();
  original.removeAttribute("height");
  original.removeAttribute("width");

  viewport.append(original);
  document.body.append(dialog);
  function toggleZoom() {
    const natural = dialog.classList.toggle("zoom");
    zoom.setAttribute("aria-pressed", natural);
    zoom.querySelector("span").textContent = natural ? "Ajustar à tela" : "Tamanho original";
    viewport.scrollLeft = (viewport.scrollWidth - viewport.clientWidth) / 2;
    viewport.scrollTop = 0;
    if (!natural) updateZoom();
  }
  function updateZoom() {
    if (!dialog.open || dialog.classList.contains("zoom")) return;
    zoom.hidden = original.naturalWidth <= original.clientWidth;
    original.style.cursor = zoom.hidden ? "default" : "zoom-in";
  }
  function show() {
    // Ao abrir pela foto, dê ao diálogo a mesma origem de teclado do botão.
    openButton.focus({ preventScroll: true });
    original.loading = "eager";
    dialog.showModal();
    updateZoom();
  }
  original.addEventListener("load", updateZoom);
  window.addEventListener("resize", updateZoom);
  openButton.hidden = false;
  image.style.cursor = "zoom-in";
  openButton.addEventListener("click", show);
  image.addEventListener("click", show);
  zoom.addEventListener("click", () => {
    toggleZoom();
    original.style.cursor = dialog.classList.contains("zoom") ? "zoom-out" : "zoom-in";
  });
  original.addEventListener("click", () => {
    if (!zoom.hidden) zoom.click();
  });
  closeButton.addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener("close", () => {
    if (dialog.classList.contains("zoom")) toggleZoom();
  });
}

// A gravura entra uma vez. O texto e as capturas já estão à vista.
const engraving = document.querySelector(".drinks, .bridge");
if (engraving && !still.matches && "IntersectionObserver" in window) {
  const ink = new IntersectionObserver(
    ([entry]) => {
      if (!entry.isIntersecting) return;
      ink.disconnect();
      engraving.querySelectorAll(".glass").forEach((glass, i) => {
        animate(
          glass,
          [
            { transform: "translateY(15px)" },
            { transform: "translateY(-4px)", offset: 0.72 },
            { transform: "translateY(0)" },
          ],
          500,
          i * 105,
        );
      });
      engraving.querySelectorAll("[pathLength]").forEach((arc, i) => {
        animate(
          arc,
          [
            { strokeDasharray: 1, strokeDashoffset: 1 },
            { strokeDasharray: 1, strokeDashoffset: 0 },
          ],
          1280,
          i * 55,
        );
      });
    },
    { threshold: 0.4 },
  );
  ink.observe(engraving);
}
