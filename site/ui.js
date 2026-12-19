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
  if (!toggle.contains(event.target)) expand(false);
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
