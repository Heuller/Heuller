// A ordem do HTML é a ordem de leitura, inclusive sem JavaScript.
const reduced = matchMedia("(prefers-reduced-motion: reduce)");
const wide = matchMedia("(min-width: 900px) and (min-height: 540px)");
const gallery = document.querySelector(".projects");
const articles = [...gallery.querySelectorAll(".project")];
const covers = articles.map((article) => article.querySelector(".cover"));
const modes = document.querySelector(".modes");
const stack = document.createElement("div");
stack.className = "stack";
gallery.style.setProperty("--project-count", String(articles.length));
const animations = new Map();

// As gravuras pertencem ao site. A imagem estática permanece até a leitura
// do próprio SVG terminar, e continua sendo usada em arquivo local.
async function prepare(cover) {
  if (cover.dataset.motion === "partilha") return;
  const img = cover.querySelector("img");
  if (!img || img.hasAttribute("data-remissivo") || location.protocol === "file:" || reduced.matches) return;
  try {
    const response = await fetch(img.src, { mode: "same-origin", redirect: "error" });
    if (!response.ok || !response.headers.get("content-type")?.startsWith("image/svg+xml")) return;
    const svg = new DOMParser().parseFromString(await response.text(), "image/svg+xml").documentElement;
    if (svg.localName !== "svg" || !img.isConnected) return;
    if (cover.dataset.motion === "espectro" && reduced.matches) return;
    svg.setAttribute("aria-hidden", "true");
    // A capa ilustrada e o link de leitura nomeiam o mesmo projeto.
    // Ao inserir uma gravura com inscrições, separar o nome do link da arte.
    if (svg.querySelector("text") && cover.hasAttribute("aria-label")) {
      svg.setAttribute("role", "img");
      const name = document.createElement("span");
      name.style.cssText = "position:absolute;clip-path:inset(50%);width:1px;height:1px;overflow:hidden;white-space:nowrap";
      name.textContent = cover.getAttribute("aria-label");
      cover.append(name);
      cover.removeAttribute("aria-label");
    }
    img.replaceWith(document.importNode(svg, true));
    if (cover.classList.contains("playing")) play(cover);
  } catch {
    /* Mantém a imagem estática. */
  }
}

function stop(cover) {
  if (cover.dataset.motion === "partilha") window.partilhaPlayer?.stop(cover);
  for (const animation of animations.get(cover) || []) animation.cancel();
  animations.delete(cover);
  cover.classList.remove("playing");
}

function play(cover) {
  if (reduced.matches || gallery.classList.contains("list")) return;
  stop(cover);
  if (cover.dataset.motion === "partilha") { window.partilhaPlayer?.play(cover); return; }
  cover.classList.add("playing");
  const svg = cover.querySelector("svg");
  if (!svg) return;
  const running = [];
  animations.set(cover, running);
  const animate = (node, frames, duration, delay = 0, easing = "cubic-bezier(.2,.7,.18,1)") => {
    const effect=node.animate(frames, { duration, delay, easing, fill: "backwards" });
    if (cover.dataset.motion === "espectro") effect.onfinish=()=>effect.cancel();
    running.push(effect);
  };
  const motion = Object.hasOwn(projectMotions, cover.dataset.motion) && projectMotions[cover.dataset.motion];
  if (motion) motion(svg, animate);
}

// Cada obra registra a própria coreografia; sem registro, permanece estática.
const projectMotions = {
  heranca(svg, animate) {
    const sun=svg.querySelector(".atlas-sun");
    if(!sun)return;
    animate(sun,[{translate:"-42px 96px",opacity:.25},{translate:"0 0",opacity:1}],2450);
    animate(svg.querySelector(".atlas-fog"),[{translate:"0 45px",opacity:0},{translate:"0 0",opacity:1}],2000);
    animate(svg.querySelector(".atlas-light"),[{opacity:0},{opacity:1},{opacity:.82}],980,830);
    animate(svg.querySelector(".atlas-ghost"),[{opacity:0,translate:"-7px 0"},{opacity:.9},{opacity:.62,translate:"0 0"}],1350,1210);
  },
  "mesa-investigacao"(svg, animate) {
    const ease = "cubic-bezier(.22,.7,.25,1)";
    svg.querySelectorAll(".op-card-motion").forEach((card, i) => {
      // O wrapper interno se move, sem sobrescrever a transformação da ficha.
      animate(card, [{opacity:.2,transform:"translateY(16px)"},{opacity:1,transform:"translateY(0)"}], 620, i*330, ease);
    });
    svg.querySelectorAll(".op-draw").forEach((path, i) => {
      animate(path, [{strokeDasharray:"1 1",strokeDashoffset:1,opacity:.2},{strokeDasharray:"1 1",strokeDashoffset:0,opacity:1}], 800, 400+i*200, ease);
    });
  },
  espectro(svg, animate) {
    if (typeof window.espectroGyro === "function") window.espectroGyro(svg, animate);
  },
  gomo(svg, animate) {
    const groups = svg.querySelectorAll(":scope > g");
    if (!svg.querySelector("#slice") || !groups[0]) return;
    const fruit = groups[0];
    // Manter o centro da rotação em coordenadas locais da fruta.
    let wheel = fruit.querySelector("g");
    if (!wheel) {
      wheel = document.createElementNS(svg.namespaceURI, "g");
      wheel.append(...fruit.children);
      fruit.append(wheel);
    }
    animate(wheel, [{ rotate: "-72deg" }, { rotate: "0deg" }], 1820);
    fruit.querySelectorAll('use[href="#slice"],use[*|href="#slice"]').forEach((piece, i) => {
      animate(piece, [{ translate: "0 0" }, { translate: "0 -12px" }, { translate: "0 0" }], 610, 75 * i);
    });
    const spark = svg.lastElementChild;
    animate(spark, [{ opacity: 1 }, { opacity: 0.1 }, { opacity: 1 }], 760, 400);
  },
  grao(svg, animate) {
    const groups = svg.querySelectorAll(":scope > g");
    if (!svg.querySelector("#bean") || !groups[0]) return;
    Array.from(groups[0].children).forEach((ring, i) => {
      animate(ring, [{ rotate: "-38deg" }, { rotate: "0deg" }], 1150, i * 24);
    });
  },
  eco(svg, animate) {
    if (!svg.querySelector("#ball")) return;
    const sphere = svg.querySelector("circle");
    const shadow = svg.querySelector("ellipse");
    if (!sphere || !shadow) return;
    shadow.style.transformOrigin = "320px 454px";
    const ease = "cubic-bezier(.37,0,.63,1)";
    animate(
      sphere,
      [
        { translate: "0 0", easing: "cubic-bezier(.45,0,1,1)" },
        { translate: "0 73px", offset: 0.3, easing: "cubic-bezier(0,.6,.4,1)" },
        { translate: "0 -20px", offset: 0.66, easing: ease },
        { translate: "0 0" },
      ],
      2160,
      0,
      "linear",
    );
    animate(
      shadow,
      [
        { scale: "1", opacity: 0.5 },
        { scale: 1.45, opacity: 0.94, offset: 0.3 },
        { scale: 0.8, opacity: 0.32 },
        { scale: 1, opacity: 0.5 },
      ],
      2160,
      0,
      ease,
    );
  },
};
const visible = new Set();
const observer = new IntersectionObserver(
  (entries) => {
    for (const entry of entries) {
      const cover = entry.target;
      if (entry.intersectionRatio >= 0.24) {
        visible.add(cover);
        if (!gallery.classList.contains("stacked") || cover.classList.contains("current")) play(cover);
      } else {
        visible.delete(cover);
        stop(cover);
      }
    }
  },
  { threshold: 0.24 },
);
// A Mesa começa apenas quando a maior parte da prancha já está à vista.
const mesaObserver = new IntersectionObserver(entries => {
  for (const entry of entries) {
    const cover = entry.target;
    if (entry.intersectionRatio >= .65) {
      visible.add(cover);
      if (!gallery.classList.contains("stacked") || cover.classList.contains("current")) play(cover);
    } else {
      visible.delete(cover);
      stop(cover);
    }
  }
}, {threshold: .65});
covers.forEach((cover, i) => {
  cover.style.zIndex = covers.length - i;
  (cover.dataset.motion === "mesa-investigacao" ? mesaObserver : observer).observe(cover);
  cover.addEventListener("pointerenter", (event) => {
    if (
      event.pointerType === "mouse" &&
      visible.has(cover) &&
      (!["espectro","partilha","mesa-investigacao","heranca"].includes(cover.dataset.motion) || !gallery.classList.contains("stacked") || cover.classList.contains("current")) &&
      !animations.get(cover)?.some((a) => a.playState === "running") && !window.partilhaPlayer?.busy(cover)
    )
      play(cover);
  });
});

// Só retirar da pilha a gravura que atravessa os dois documentos.
// Nomear as três faria as de baixo aparecerem através da folha em movimento.
function carryPrint(url) {
  const path = url && new URL(url).pathname;
  for (const cover of covers) {
    const linked = new URL(cover.href).pathname;
    cover.style.viewTransitionName = path === linked ? cover.dataset.transition || linked.split("/").pop().split(".")[0] : "";
  }
}
window.addEventListener("pageswap", event => {
  if (event.viewTransition) {
    // Preservar na transição o quadro que o visitante tocou.
    // A pausa ao sair continua sob responsabilidade de visibilitychange.
    carryPrint(event.activation?.entry?.url);
  }
});
window.addEventListener("pagereveal", event => {
  carryPrint(event.viewTransition && window.navigation?.activation?.from?.url);
});

// Leitura vertical nativa. Só há uma pilha quando a altura comporta a gravura.
let current = -1;
let frame = 0;
function align() {
  frame = 0;
  if (!stack.isConnected) return;
  // A rolagem pode chegar antes do evento de mudança da preferência.
  // Nesse quadro, devolva as capas à sequência de leitura.
  if (reduced.matches) {
    layout();
    return;
  }
  const middle = window.innerHeight / 2;
  const next = articles.findIndex((article) => article.getBoundingClientRect().bottom > middle);
  const active = next < 0 ? articles.length - 1 : next;
  if (current === active) return;
  current = active;
  covers.forEach((cover, i) => {
    cover.classList.toggle("past", i < active);
    cover.classList.toggle("current", i === active);
    cover.inert = i !== active;
    if (i !== active) stop(cover);
    else if (visible.has(cover)) play(cover);
  });
}
function schedule() {
  if (stack.isConnected && !frame) frame = requestAnimationFrame(align);
}
function layout() {
  current = -1;
  const list = gallery.classList.contains("list");
  const layered = wide.matches && !list && !reduced.matches;
  gallery.classList.toggle("stacked", layered);
  for (const [i, cover] of covers.entries()) {
    stop(cover);
    cover.classList.remove("past", "current");
    cover.inert = false;
    if (layered) stack.append(cover);
    else articles[i].prepend(cover);
  }
  if (layered) {
    gallery.prepend(stack);
    align();
  } else stack.remove();
  // Reavaliar somente a Mesa após troca de modo ou de layout.
  for (const cover of covers) if (cover.dataset.motion === "mesa-investigacao") {
    mesaObserver.unobserve(cover);
    visible.delete(cover);
    mesaObserver.observe(cover);
  }
}
wide.addEventListener("change", layout);
reduced.addEventListener("change", () => {
  layout();
  openAt(0);
  covers.forEach(prepare);
});
window.addEventListener("scroll", schedule, { passive: true });
window.addEventListener("resize", schedule);
window.addEventListener("pageshow", schedule);
// Ao tabular entre estudos, manter a capa ao lado do texto em foco.
articles.forEach((article) => {
  article.querySelector(".study").addEventListener("focus", (e) => {
    if (stack.isConnected && e.target.matches(":focus-visible"))
      article.scrollIntoView({ block: "center", behavior: "instant" });
  });
});
document.fonts.ready.then(schedule);
modes.hidden = false;
// O modo pertence a esta entrada no histórico. Uma visita nova começa na Exposição.
const buttons = modes.querySelectorAll("button");
const links = Array.from(gallery.querySelectorAll(".cover, .study"), (link) => [
  link,
  link.getAttribute("href"),
]);
function setMode(list) {
  buttons.forEach((button, i) => button.setAttribute("aria-pressed", (i === 1) === list));
  gallery.classList.toggle("list", list);
  for (const [link, path] of links) link.setAttribute("href", list ? path + "?via=indice" : path);
  layout();
}
buttons.forEach((button, i) => {
  button.addEventListener("click", () => {
    if (button.getAttribute("aria-pressed") === "true") return;
    const list = i === 1;
    setMode(list);
    const url = new URL(location.href);
    if (list) url.searchParams.set("modo", "indice");
    else url.searchParams.delete("modo");
    if (url.protocol !== "file:") history.replaceState(history.state, "", url);
  });
});
setMode(new URLSearchParams(location.search).get("modo") === "indice");
gallery.addEventListener("click", (event) => {
  const link = event.target.closest(".study, .cover");
  if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  const work = articles.find((item) => item.querySelector(".study").href === link.href);
  if (work) history.replaceState({ ...history.state, work: work.id }, "");
});
window.addEventListener("pageshow", () => {
  const target = history.state?.work || location.hash.slice(1);
  const work = articles.find((item) => item.id === target);
  if (!work) return;
  // O navegador repõe a rolagem logo após pageshow. Só então conferir a posição.
  requestAnimationFrame(() => {
    const study = work.querySelector(".study");
    study.focus({ preventScroll: true });
    const rect = study.getBoundingClientRect();
    if (rect.top < 0 || rect.bottom > innerHeight)
      work.scrollIntoView({ block: "center", behavior: "instant" });
  });
  if (history.state?.work) history.replaceState({ ...history.state, work: null }, "");
});
document.addEventListener("visibilitychange", () => {
  if (document.hidden) covers.filter(c => ["espectro","partilha","mesa-investigacao","heranca"].includes(c.dataset.motion)).forEach(stop);
});
covers.forEach(prepare);

// Um caderno aberto visto de perfil. Cada serviço desloca as folhas.
const book = document.querySelector(".pages");
book.removeAttribute("hidden");
const sheets = Array.from({ length: 33 }, (_, i) => {
  const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
  path.setAttribute("fill", "var(--paper)");
  book.append(path);
  return path;
});
function turn(amount) {
  sheets.forEach((path, i) => {
    const t = (i - 16) / 16;
    const angle = t * 1.39 + amount * 0.72 * (1 - t * t);
    const x = 204 + 175 * Math.sin(angle);
    const y = 222 - 175 * Math.cos(angle);
    const bend = Math.sin(angle) * 58;
    path.setAttribute(
      "d",
      `M204 222 Q${x - bend} ${y - 22} ${x} ${y} l32 -23 Q${x + 32 - bend} ${y - 45} 236 199 Z`,
    );
  });
}
let position = 0,
  goal = 0,
  tick = 0,
  previousTime = 0;
function leaf(now) {
  const dt = Math.min(50, now - previousTime);
  previousTime = now;
  position += (goal - position) * (1 - Math.exp(-dt / 145));
  if (Math.abs(goal - position) < 0.002) position = goal;
  turn(position);
  tick = position === goal ? 0 : requestAnimationFrame(leaf);
}
function openAt(value) {
  goal = reduced.matches ? 0 : value;
  if (reduced.matches) {
    position = goal;
    turn(position);
  } else if (!tick) tick = requestAnimationFrame(leaf);
}
turn(0);
const rows = document.querySelector("#servicos .rows");
rows.querySelectorAll("a").forEach((item, i, all) => {
  const flip = () => openAt((i / (all.length - 1) - 0.5) * 2);
  item.addEventListener("focus", flip);
  item.addEventListener("pointerenter", flip);
});
rows.addEventListener("pointerleave", () => openAt(0));
rows.addEventListener("focusout", () => openAt(0));
const entry = new IntersectionObserver(([e]) => {
  if (!e.isIntersecting) return;
  entry.disconnect();
  if (!reduced.matches && !tick) {
    position = -1;
    openAt(0);
  }
});
entry.observe(book);

// Uma pergunta por etapa. As cinco ficam disponíveis se o script não carregar.
const questions = document.querySelector(".questions");
for (const [i, word] of questions.querySelectorAll(".pencil").entries()) {
  const stroke = document.createElementNS(book.namespaceURI, "svg");
  stroke.setAttribute("viewBox", "0 0 200 15");
  stroke.setAttribute("preserveAspectRatio", "none");
  stroke.setAttribute("aria-hidden", "true");
  const line = document.createElementNS(book.namespaceURI, "path");
  line.setAttribute("pathLength", "1");
  line.setAttribute("d", i % 2 ? "M2 11 Q90 -3 196 7 Q143 7 110 13" : "M2 12 Q75 -1 198 5 Q150 4 63 13");
  stroke.append(line);
  word.append(stroke);
}
const steps = document.createElement("div");
steps.className = "steps";
steps.setAttribute("role", "tablist");
steps.setAttribute("aria-label", "Etapas do método");
const panels = [...questions.children];
const tabs = panels.map((panel, i) => {
  const tab = document.createElement("button");
  const heading = panel.querySelector("h3");
  tab.textContent = heading.textContent;
  heading.hidden = true;
  panel.id = "pergunta-" + i;
  tab.id = "etapa-" + i;
  tab.setAttribute("role", "tab");
  panel.setAttribute("role", "tabpanel");
  panel.setAttribute("aria-labelledby", tab.id);
  tab.setAttribute("aria-controls", panel.id);
  tab.addEventListener("click", () => select(i));
  tab.addEventListener("keydown", (e) => {
    const actions = {
      ArrowLeft: (i + panels.length - 1) % panels.length,
      ArrowRight: (i + 1) % panels.length,
      Home: 0,
      End: panels.length - 1,
    };
    if (Object.hasOwn(actions, e.key)) {
      e.preventDefault();
      select(actions[e.key]);
      tabs[actions[e.key]].focus();
    }
  });
  steps.append(tab);
  return tab;
});
// Os fragmentos do arquivo funcionam inclusive na exportação local.
// Ao aproximar a seção, importar o desenho permite animar cada parte.
const vine = document.querySelector(".vine");
const advance = document.querySelector(".advance");
const names = ["Semente", "Rama", "Flor", "Fruto", "Polpa"];
const stages = ["semente", "rama", "flor", "fruto", "polpa"];
let branch;
let phase;
const growth = {
  curl: [{ strokeDasharray: 1, strokeDashoffset: 1 }, { strokeDasharray: 1, strokeDashoffset: 0 }],
  unfold: [{ transform: "rotate(-26deg) scale(.08,.3)" }, { transform: "none" }],
  petals: [{ transform: "rotate(-32deg) scale(.22)" }, { transform: "none" }],
  filaments: [{ transform: "rotate(38deg) scale(.32)" }, { transform: "none" }],
  heart: [{ transform: "scale(.1)" }, { transform: "none" }],
  disk: [{ transform: "scale(.18)" }, { transform: "none" }],
  pip: [{ transform: "rotate(12deg) scale(.83)" }, { transform: "none" }],
  ripen: [{ transform: "translate(0,-36px) rotate(-12deg) scale(.67)" }, { transform: "none" }],
  slice: [{ transform: "translate(-75px,-4px) rotate(-32deg) scale(.72)" }, { transform: "none" }],
  gleam: [{ transform: "scale(0)" }, { transform: "scale(1.25)", offset: .68 }, { transform: "none" }],
};
function grow() {
  if (!branch || reduced.matches) return;
  const delays = { unfold: 200, filaments: 160, heart: 420, slice: 240, gleam: 530 };
  const offsets = {};
  for (const part of branch.querySelectorAll("[class]")) {
    const name = part.getAttribute("class");
    if (!growth[name]) continue;
    const delay = offsets[name] ?? delays[name] ?? 0;
    offsets[name] = delay + 110;
    part.animate(growth[name], {
      duration: name === "curl" ? 1430 : name === "gleam" ? 620 : 1110,
      delay,
      fill: "backwards",
      easing: "cubic-bezier(.25,.68,.21,1)",
    });
  }
}
function stopGrowth() {
  branch?.getAnimations({ subtree: true }).forEach(animation => animation.cancel());
}
let inView = false;
function illustrate(index) {
  stopGrowth();
  phase = stages[index];
  const image = vine.querySelector("img");
  if (image) {
    image.src = "maracuja.svg#" + phase;
    return;
  }
  for (const group of vine.querySelectorAll(".passiflora")) {
    group.style.display = group.id === phase ? "" : "none";
    if (group.id === phase) branch = group;
  }
  if (inView) grow();
}
const germination = new IntersectionObserver(([entry]) => {
  if (entry.intersectionRatio < .35) return;
  germination.disconnect();
  inView = true;
  grow();
}, { threshold: .35 });
germination.observe(vine);
reduced.addEventListener("change", stopGrowth);
async function plant() {
  if (location.protocol === "file:" || !vine.animate) return;
  try {
    const response = await fetch("maracuja.svg", { mode: "same-origin" });
    if (!response.ok || !response.headers.get("content-type")?.startsWith("image/svg+xml")) return;
    const svg = new DOMParser().parseFromString(await response.text(), "image/svg+xml").documentElement;
    if (svg.querySelectorAll(".passiflora").length !== stages.length) return;
    svg.querySelector("style").remove();
    svg.querySelector(".bunch").remove();
    vine.replaceChildren(document.importNode(svg, true));
    illustrate(stages.indexOf(phase));
  } catch {
    // Sem acesso ao arquivo, ficam as estampas estáticas por fragmento.
  }
}
function select(index) {
  illustrate(index);
  advance.querySelector("span").textContent = names[index];
  const next = tabs[(index + 1) % tabs.length].textContent;
  advance.setAttribute("aria-label", names[index] + ". Ver próxima etapa, " + next);
  tabs.forEach((tab, i) => {
    tab.setAttribute("aria-selected", i === index);
    tab.tabIndex = i === index ? 0 : -1;
    panels[i].inert = i !== index;
    panels[i].tabIndex = i === index ? 0 : -1;
  });
}
advance.addEventListener("click", () => select((stages.indexOf(phase) + 1) % stages.length));
advance.hidden = false;
select(0);
questions.classList.add("scenes");
questions.parentElement.before(steps);
plant();

// Uma visita breve. O desenho estático e o texto não dependem da animação.
const sky = document.querySelector(".sky");
let flight = [];
function land() {
  for (const part of flight) part.cancel();
  flight = [];
}
function visit() {
  land();
  if (reduced.matches || !sky.querySelector(".visitor")) return;
  function move(selector, frames, duration, iterations = 1, easing = "ease-in-out") {
    flight.push(sky.querySelector(selector).animate(frames, { duration, iterations, easing }));
  }
  move(".visitor", [
    { transform: "translate(-20px, 10px)" },
    { transform: "translate(-5px, -9px)", offset: .24 },
    { transform: "translate(10px, -2px)", offset: .52 },
    { transform: "translate(-5px, 5px)", offset: .8 },
    { transform: "none" },
  ], 2580);
  for (const [name, angle] of [[".wing-near", -23], [".wing-far", 12]]) {
    move(name, [
      { transform: "rotate(0deg) scaleY(1)" },
      { transform: "rotate(" + angle + "deg) scaleY(.7)" },
      { transform: "rotate(0deg) scaleY(1)" },
    ], 215, 12);
  }
  move(".streamers", [
    { rotate: "0deg" }, { rotate: "-4deg" }, { rotate: "0deg" },
  ], 1290, 2);
  move(".sprig", [
    { rotate: "0deg" }, { rotate: "1.5deg", offset: .54 }, { rotate: "0deg" },
  ], 2580);
}
async function prepareVisit() {
  if (location.protocol === "file:" || !("IntersectionObserver" in window)) return;
  const img = sky.querySelector("img");
  try {
    const response = await fetch(img.src, { mode: "same-origin", redirect: "error" });
    if (!response.ok || !response.headers.get("content-type")?.startsWith("image/svg+xml")) return;
    const svg = new DOMParser().parseFromString(await response.text(), "image/svg+xml").documentElement;
    if (svg.localName !== "svg" || !svg.querySelector(".visitor")) return;
    svg.setAttribute("role", "img");
    svg.setAttribute("aria-label", img.alt);
    // A capa ilustrada e o link de leitura nomeiam o mesmo projeto.
    // Ao inserir uma gravura com inscrições, separar o nome do link da arte.
    if (svg.querySelector("text") && cover.hasAttribute("aria-label")) {
      svg.setAttribute("role", "img");
      const name = document.createElement("span");
      name.style.cssText = "position:absolute;clip-path:inset(50%);width:1px;height:1px;overflow:hidden;white-space:nowrap";
      name.textContent = cover.getAttribute("aria-label");
      cover.append(name);
      cover.removeAttribute("aria-label");
    }
    img.replaceWith(document.importNode(svg, true));
  } catch {
    return;
  }
  const scene = document.querySelector("#sobre");
  const light = scene.querySelector(".light-study");
  function illuminate(night) {
    scene.classList.toggle("night-scene", night);
    light.textContent = night ? "Ver de dia" : "Ver à noite";
    sky.querySelector("svg").setAttribute("aria-label", img.alt + (night ? " sob a lua" : " à luz do sol"));
  }
  const followTheme = () => illuminate(document.documentElement.classList.contains("dark"));
  followTheme();
  light.hidden = false;
  light.addEventListener("click", () => illuminate(!scene.classList.contains("night-scene")));
  document.querySelector(".theme").addEventListener("click", followTheme);
  reduced.addEventListener("change", () => {
    if (reduced.matches) land();
  });
  let visited = false;
  const arrival = new IntersectionObserver(([entry]) => {
    if (entry.intersectionRatio >= .38 && !visited) {
      visited = true;
      visit();
    }
    if (!entry.isIntersecting) land();
  }, { threshold: [0, .38] });
  arrival.observe(sky);
}
if ("IntersectionObserver" in window) {
  const nearby = new IntersectionObserver(([entry]) => {
    if (!entry.isIntersecting) return;
    nearby.disconnect();
    prepareVisit();
  }, { rootMargin: "550px" });
  nearby.observe(sky);
}

