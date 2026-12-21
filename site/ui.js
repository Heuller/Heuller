const theme = document.querySelector(".theme");
const toggle = document.querySelector(".toggle");
const menu = document.querySelector("#menu");

function setTheme(dark) {
  document.documentElement.classList.toggle("dark", dark);
  theme.setAttribute("aria-pressed", dark);
}
setTheme(document.documentElement.classList.contains("dark"));
theme.hidden = toggle.hidden = false;
theme.addEventListener("click", () => {
  setTheme(!document.documentElement.classList.contains("dark"));
  try {
    sessionStorage.removeItem("light-study");
    localStorage.setItem("theme", theme.getAttribute("aria-pressed") === "true" ? "dark" : "light");
  } catch {}
});

function expand(open) {
  toggle.setAttribute("aria-expanded", open);
  toggle.querySelector("path").setAttribute("d", open ? "M2 12H22M12 2V22" : "M2 8H22M2 16H22");
  menu.classList.toggle("expanded", open);
}
toggle.addEventListener("click", () => expand(!menu.classList.contains("expanded")));
document.addEventListener("click", (event) => {
  if (!toggle.contains(event.target) && !theme.contains(event.target)) expand(false);
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && menu.classList.contains("expanded")) {
    expand(false);
    toggle.focus();
  }
});
document.addEventListener("focusin", (event) => {
  if (!event.target.closest("header")) expand(false);
});

// Pequenos índices das gravuras. O mesmo desenho sublinha o link no computador.
const emblems = [
  '<path d="M25 24C2-2 44-2 25 24C51 1 56 42 25 24C52 50 5 54 25 24C-2 51-6 5 25 24" fill="currentColor"/><circle cx="25" cy="24" r="6" fill="#ff6626"/>',
  '<path d="M3 17 38 6 47 36 12 46Z" fill="currentColor"/><path d="M9 6 46 13 41 43 4 36Z" fill="#ff5822" stroke="var(--white)" stroke-width="2"/><circle cx="25" cy="24" r="10" fill="#ffe090"/><circle cx="25" cy="24" r="7" fill="none" stroke="#ec4417" stroke-dasharray="1 3" stroke-width="6"/>',
  '<path d="M2 30 24 18 46 30 24 43Z" fill="currentColor"/><path d="M2 21 24 9 46 21 24 34Z" fill="var(--white)" stroke="currentColor" stroke-width="1.6"/><ellipse cx="24" cy="16" rx="15" ry="8" fill="#ff571c"/><ellipse cx="24" cy="16" rx="7" ry="4" fill="none" stroke="#fff6d4"/>',
  '<path d="M3 34 32 25 45 33 16 43Z" fill="currentColor"/><path d="M4 30 32 21 45 29 16 39Z" fill="var(--white)" stroke="currentColor" stroke-width="2"/><path d="M33 14Q49 9 37 21L31 23" fill="none" stroke="#ff5214" stroke-width="3"/><path d="M7 12Q7 33 22 32Q33 31 36 12Z" fill="#ff5214"/><ellipse cx="21.5" cy="12" rx="14.5" ry="5.5" fill="#ffcb71"/><ellipse cx="21.5" cy="13" rx="11" ry="4" fill="#3a1813"/>',
  '<path d="M2 16 47 5 24 43 19 24Z" fill="#ff5317"/><path d="M19 24 47 5 22 27 16 35Z" fill="currentColor"/><path d="M3 16 47 5 19 23Z" fill="#ffab2b"/>',
];
for (const [i, link] of [...menu.children].entries()) {
  link.insertAdjacentHTML(
    "beforeend",
    `<svg class="emblem" viewBox="0 0 50 48" aria-hidden="true">${emblems[i]}</svg>
    <svg class="nib" aria-hidden="true" viewBox="0 0 110 12" preserveAspectRatio="none">
      <path pathLength="1" d="M2 9Q47 1 108 4Q81 5 63 9"/>
    </svg>`,
  );
}


// O Índice acompanha a visita aos estudos e aos dois laboratórios.
if (new URLSearchParams(location.search).get("via") === "indice") {
  const project = /^(gabi|braghin|jackeline|prisma|fpb|oficina|atlas|atelie|humanidades|prisma-laboratorio|fpb-laboratorio|gravuras)\.html$/;
  for (const a of document.querySelectorAll('a[href*=".html"]')) {
    const url = new URL(a.href);
    if (url.origin !== location.origin) continue;
    const file = url.pathname.split("/").pop();
    if (file === "index.html" && /^#(obra[0-8]|projetos)$/.test(url.hash)) {
      url.searchParams.set("modo", "indice");
      if (a.closest("footer") && url.hash.startsWith("#obra")) a.textContent = "← Voltar ao índice";
    } else if (project.test(file)) {
      url.searchParams.set("via", "indice");
    } else continue;
    a.href = url.href;
  }
}

// A âncora de entrada permanece como referência durante o exercício.
if (document.querySelector('[data-parent-study]')) {
  const originId = new URLSearchParams(location.search).get("origem") === "livro" ? "livro" : location.hash.slice(1);
  const anchors = location.pathname.endsWith('/fpb-laboratorio.html')
    ? ['livro','arquivo-temas','lentes-interativas','fonte-narrativa']
    : ['atlas-interativo','decisao-interativa','dimensoes','laboratorio'];
  if (anchors.includes(originId)) {
    for (const back of document.querySelectorAll('[data-parent-study]')) back.hash = originId;
  }
}

// LG2 · Cristal. A navegação e a escolha do modo continuam nos controles nativos.
(() => {
  const mobile = matchMedia("(max-width: 760px)");
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const opaque = matchMedia("(prefers-reduced-transparency: reduce), (prefers-contrast: more), (forced-colors: active)");
  const bar = menu.parentElement;
  let map, key, frame;
  mobile.addEventListener("change", () => expand(false));

  function sizePanel() {
    if (!mobile.matches || !menu.classList.contains("expanded")) return;
    menu.style.setProperty("--lg-header", bar.offsetHeight + "px");
    if (opaque.matches || !CSS.supports("backdrop-filter", 'url("#lg-bend") blur(1px)')) return;
    // Um mapa de deslocamento a meia resolução, recalculado apenas se mudar o tamanho.
    const width = Math.round(menu.offsetWidth / 2), height = Math.round(menu.offsetHeight / 2);
    if (!width || !height || key === width + ":" + height) return;
    const canvas = document.createElement("canvas");
    canvas.width = width;
    canvas.height = height;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;
    const pixels = ctx.createImageData(width, height);
    const r = parseFloat(getComputedStyle(menu).borderRadius) / 2;
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        const i = (y * width + x) * 4;
        const u = x - width / 2, v = y - height / 2;
        const dx = Math.max(0, Math.abs(u) - width / 2 + r);
        const dy = Math.max(0, Math.abs(v) - height / 2 + r);
        const length = Math.sqrt(dx * dx + dy * dy);
        const depth = Math.max(0, Math.min(1, (r - length) / 12));
        const bend = 96 * (1 - depth) ** 2 / (length || 1);
        pixels.data[i] = 128 - Math.sign(u) * dx * bend;
        pixels.data[i + 1] = 128 - Math.sign(v) * dy * bend;
        pixels.data[i + 3] = 255;
      }
    }
    ctx.putImageData(pixels, 0, 0);
    if (!map) {
      document.body.insertAdjacentHTML("beforeend", '<svg width="0" height="0" aria-hidden="true" style="position:absolute;top:0;left:0"><defs><filter id="lg-bend" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feImage preserveAspectRatio="none" x="0" y="0" width="100%" height="100%" result="map"/><feDisplacementMap in="SourceGraphic" in2="map" scale="38" xChannelSelector="R" yChannelSelector="G"/></filter></defs></svg>');
      map = document.querySelector("#lg-bend feImage");
    }
    map.setAttribute("href", canvas.toDataURL());
    key = width + ":" + height;
    menu.classList.add("lg-lens");
  }
  if ("ResizeObserver" in window) {
    const sizes = new ResizeObserver(sizePanel);
    sizes.observe(menu);
    sizes.observe(bar);
  }
  menu.addEventListener("pointermove", e => {
    if (frame || reduced.matches || opaque.matches || !menu.classList.contains("expanded")) return;
    frame = requestAnimationFrame(() => {
      frame = 0;
      const r = menu.getBoundingClientRect();
      menu.style.setProperty("--lg-x", Math.round(e.clientX - r.left) + "px");
      menu.style.setProperty("--lg-y", Math.round(e.clientY - r.top + menu.scrollTop) + "px");
    });
  }, {passive: true});

  const group = document.querySelector(".core-index .modes.av-switch");
  if (!group) return;
  const choices = group.querySelectorAll("button");
  const marker = document.createElement("span");
  marker.className = "lg-marker";
  marker.setAttribute("aria-hidden", "true");
  group.append(marker);
  let drag, ignoreClick = false;
  group.addEventListener("pointerdown", e => {
    if (!e.isPrimary || e.button !== 0) return;
    ignoreClick = false;
    drag = {
      id: e.pointerId, start: e.clientX, step: (group.clientWidth - 8) / 2,
      value: choices[1].getAttribute("aria-pressed") === "true" ? 1 : 0,
      active: false
    };
  });
  group.addEventListener("pointermove", e => {
    if (e.pointerId !== drag?.id || !e.buttons) return;
    const delta = e.clientX - drag.start;
    if (!drag.active) {
      if (Math.abs(delta) < 5) return;
      drag.active = true;
      group.setPointerCapture(e.pointerId);
      group.classList.add("lg-drag");
    }
    drag.position = Math.min(1, Math.max(0, drag.value + delta / drag.step));
    marker.style.setProperty("--lg-slide", drag.position * 100 + "%");
  });
  function finish(e) {
    if (e.pointerId !== drag?.id || (e.type === "lostpointercapture" && e.target !== group)) return;
    const last = drag;
    drag = null;
    if (!last.active) return;
    group.classList.remove("lg-drag");
    marker.style.removeProperty("--lg-slide");
    if (e.type === "pointerup") {
      ignoreClick = true;
      choices[Math.round(last.position)].click();
    }
  }
  for (const name of ["pointerup", "pointercancel", "lostpointercapture"]) group.addEventListener(name, finish);
  group.addEventListener("click", e => {
    // O navegador pode enviar um clique adicional depois do arraste.
    if (e.isTrusted && ignoreClick && e.detail) {
      ignoreClick = false;
      e.stopImmediatePropagation();
      return;
    }
    if (reduced.matches || !marker.animate || !e.target.closest('button[aria-pressed="false"]')) return;
    marker.animate([{scale:"1"},{scale:"1.13 .94",offset:.37},{scale:"1"}], {duration:345,easing:"ease-out"});
  }, true);
})();
