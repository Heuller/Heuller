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
  function land() {
    visitor.hidden = !night();
    cancel(visitor);
    if (visitor.hidden || !entered || reduced.matches) return;
    // Uma curva pela borda da flor. O botão acompanha o desenho inteiro.
    visitor.animate([
      { transform: "translate(14%,204%) rotate(-80deg) scale(.48)", opacity: 0 },
      { transform: "translate(12%,112%) rotate(-28deg) scale(.67)", opacity: 1, offset: .27 },
      { transform: "translate(-52%,39%) rotate(-15deg) scale(.86)", offset: .58 },
      { transform: "translate(-5%,-10%) rotate(9deg)", offset: .85 },
      { transform: "none" },
    ], { duration: 2280, easing: "ease-in-out" });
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
