// Só os estudos abertos pelo Índice oferecem esse caminho de volta.
const returnLink = document.querySelector(".case-footer a");
if (returnLink && new URLSearchParams(location.search).get("via") === "indice") {
  returnLink.search = "?modo=indice";
  returnLink.textContent = "← Índice";
}

// Um link vindo da capa pode apontar diretamente a um serviço fechado.
function showService() {
  const target = document.getElementById(location.hash.slice(1));
  const item = target?.closest("details");
  if (item && !item.open) {
    item.open = true;
    item.scrollIntoView({ block: "start", behavior: "instant" });
  }
}
showService();
window.addEventListener("hashchange", showService);

const still = matchMedia("(prefers-reduced-motion: reduce)");
const replay = document.querySelector(".again");
const motions = new Set();
function animate(el, frames, duration) {
  if (still.matches || !el) return;
  const motion = el.animate(frames, { duration, easing: "cubic-bezier(.2,.65,.22,1)" });
  motions.add(motion);
  motion.onfinish = motion.oncancel = () => motions.delete(motion);
}
function playPrint() {
  const figure = replay.closest("figure");
  figure.getAnimations({ subtree: true }).forEach((animation) => animation.cancel());
  for (const [selector, delta] of [
    [".top-plate", 118],
    [".base-plate", -118],
    [".cup", -36],
  ]) {
    animate(
      figure.querySelector(selector),
      [{ transform: "translateY(" + delta + "px)" }, { transform: "translateY(0)" }],
      1520,
    );
  }
  animate(
    figure.querySelector(".steam"),
    [
      { strokeDasharray: "1", strokeDashoffset: 1 },
      { strokeDasharray: "1", strokeDashoffset: 0 },
    ],
    2300,
  );
}
if (replay) {
  replay.hidden = still.matches;
  replay.addEventListener("click", playPrint);
  playPrint();
}
still.addEventListener("change", () => {
  if (replay) replay.hidden = still.matches;
  if (still.matches) motions.forEach((motion) => motion.cancel());
});
if ("IntersectionObserver" in window) {
  const reveal = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        reveal.unobserve(entry.target);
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
    .querySelectorAll(".ending,.orange,.study-mark svg,.discipline>svg,.decisions .aside>svg")
    .forEach((el) => reveal.observe(el));
}

// Somente uma exportação com registros de arquivo tem esta figura.
const record = document.querySelector(".record");
if (record && typeof HTMLDialogElement !== "undefined") {
  const openButton = record.querySelector("button");
  const image = record.querySelector("img");
  const dialog = document.createElement("dialog");
  dialog.setAttribute("aria-label", "Registro do projeto");
  dialog.innerHTML =
    '<div><button type="button" aria-pressed="false">Tamanho original</button><button type="button" autofocus>Fechar ×</button></div><div class="viewport" tabindex="0" role="region" aria-label="Imagem do projeto"></div>';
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
    zoom.textContent = natural ? "Ajustar à tela" : "Tamanho original";
    viewport.scrollLeft = (viewport.scrollWidth - viewport.clientWidth) / 2;
  }
  function updateZoom() {
    if (!dialog.open || dialog.classList.contains("zoom")) return;
    zoom.hidden = original.naturalWidth <= original.clientWidth;
    original.style.cursor = zoom.hidden ? "default" : "zoom-in";
  }
  function show() {
    // Ao abrir pela foto, dê ao diálogo a mesma origem de teclado do botão.
    openButton.focus({ preventScroll: true });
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
