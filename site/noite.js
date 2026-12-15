// A gravura avulsa só aparece ao anoitecer.
(() => {
  const visitor = document.querySelector(".moth");
  const sheet = document.querySelector(".nocturne");
  if (!visitor || !sheet?.showModal) return;
  const art = sheet.querySelector(".proof-art");
  const fold = sheet.querySelector(".fold");
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const themeButton = document.querySelector(".theme");
  const night = () => document.documentElement.classList.contains("dark");
  let entered = false;

  function cancel(el) {
    el.getAnimations({ subtree: true }).forEach(animation => animation.cancel());
  }
  function flutter(el, count, period) {
    el.querySelectorAll(".wing").forEach(wing => {
      wing.animate([
        { transform: "none" },
        { transform: "skewY(13deg) scaleX(.34)", offset: .42 },
        { transform: "none" },
      ], { iterations: count, duration: period, easing: "ease-in-out" });
    });
  }
  // Coordenadas em porcentagens do botão. O último trecho aponta para
  // a flor e termina com a mesma inclinação da mariposa em repouso.
  function approach() {
    const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
    path.setAttribute("d", "M14 204 C23 130 -65 114 -65 47 C-65 -9 -36 -39 -9 -39 C21 -39 21 -15.26 0 0");
    const length = path.getTotalLength();
    const point = distance => path.getPointAtLength(Math.max(0, Math.min(length, distance)));
    return Array.from({ length: 97 }, (_, i) => {
      const progress = i / 96;
      const distance = progress * length;
      const { x, y } = point(distance);
      const before = point(distance - .1);
      const after = point(distance + .1);
      // O desenho aponta para cima. Usar a tangente evita voar de ré na curva.
      const angle = Math.atan2(after.y - before.y, after.x - before.x) * 180 / Math.PI + 90;
      const scale = .48 + .52 * progress;
      return {
        transform: `translate(${x}%, ${y}%) rotate(${angle}deg) scale(${scale})`,
        opacity: Math.min(1, progress * 9),
      };
    });
  }
  let route;
  function land() {
    visitor.hidden = !night();
    cancel(visitor);
    if (visitor.hidden || !entered || reduced.matches) return;
    route ??= approach();
    visitor.animate(route, { duration: 2280, easing: "ease-in-out" });
    flutter(visitor, 9, 260);
  }
  if ("IntersectionObserver" in window) {
    const entry = new IntersectionObserver(([item]) => {
      if (item.intersectionRatio < .4) return;
      entered = true;
      entry.disconnect();
      land();
    }, { threshold: .4 });
    entry.observe(document.querySelector(".plate"));
  } else entered = true;
  land();
  themeButton.addEventListener("click", land);
  reduced.addEventListener("change", () => {
    if (reduced.matches) {
      cancel(visitor);
      cancel(art);
    }
  });
  visitor.addEventListener("click", () => {
    cancel(visitor);
    art.classList.remove("folded");
    fold.textContent = "Fechar as asas";
    sheet.showModal();
    sheet.scrollTop = 0;
    if (!reduced.matches) flutter(art, 2, 690);
  });
  fold.addEventListener("click", () => {
    for (const animation of art.getAnimations({ subtree: true })) {
      if (!("transitionProperty" in animation)) animation.cancel();
    }
    const folded = art.classList.toggle("folded");
    fold.textContent = folded ? "Abrir as asas" : "Fechar as asas";
  });
  sheet.querySelector(".close-proof").addEventListener("click", () => sheet.close());
  sheet.addEventListener("click", event => {
    if (event.target === sheet || event.target.closest("a")) sheet.close();
  });
})();
