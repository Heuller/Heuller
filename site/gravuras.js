// Cada prancha tem endereço próprio. Voltar leva à página de origem.
const prints = [...document.querySelectorAll(".print")];
const proofs = [...document.querySelectorAll(".proofs a")];
const turn = document.querySelector(".turn");
let current = 0;
function turnTo(index, updateAddress = true) {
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
  if (event.key === "ArrowRight" || event.key === "ArrowLeft") {
    event.preventDefault();
    turnTo(current + (event.key === "ArrowRight" ? 1 : -1));
  }
});
let start;
const edition = document.querySelector(".edition");
edition.addEventListener("pointerdown", (event) => {
  start = event.isPrimary && event.pointerType === "touch" && event.target.closest(".impression")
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
