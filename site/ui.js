const theme = document.querySelector(".theme");
const toggle = document.querySelector(".toggle");
const menu = document.querySelector("#menu");
const modes = document.querySelector(".modes");

function setTheme(dark) {
  document.documentElement.classList.toggle("dark", dark);
  theme.setAttribute("aria-pressed", dark);
}
try {
  setTheme(localStorage.getItem("theme") === "dark");
} catch {}
theme.hidden = toggle.hidden = false;
theme.addEventListener("click", () => {
  setTheme(!document.documentElement.classList.contains("dark"));
  try {
    localStorage.setItem("theme", document.documentElement.className);
  } catch {}
});

function expand(open) {
  toggle.setAttribute("aria-expanded", open);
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

if (modes) {
  modes.hidden = false;
  const buttons = modes.querySelectorAll("button");
  buttons.forEach((button, index) =>
    button.addEventListener("click", () => {
      buttons.forEach((item) => item.setAttribute("aria-pressed", item === button));
      document.querySelector(".projects").classList.toggle("list", index === 1);
    }),
  );
}
