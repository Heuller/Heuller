// Os canais são links diretos. O roteiro opcional vive apenas nesta página.
const get = (id) => document.getElementById(id);
const whatsapp = get("whatsapp");
const brief = get("brief");
const review = get("review");
const message = get("message");
const area = get("area");
const goal = get("goal");
const requested = new URLSearchParams(location.search).get("area");
if (requested && [...area.options].some((opt) => opt.value === requested)) {
  area.value = requested;
  document.querySelector(".correspondence .lead").textContent =
    "Você escolheu “" +
    area.selectedOptions[0].textContent +
    "”. Pode me chamar diretamente ou preparar uma mensagem abaixo.";
}
get("roteiro").hidden = false;
document.querySelector(".draft-link").hidden = false;

const motion = matchMedia("(prefers-reduced-motion: reduce)");
const replay = document.querySelector(".again");
const drawing = document.querySelector(".engraving");
function printStamp() {
  drawing.getAnimations({ subtree: true }).forEach((anim) => anim.cancel());
  replay.hidden = motion.matches;
  if (motion.matches) return;
  drawing
    .querySelector(".plane")
    .animate([{ transform: "translate(-69px,38px)" }, { transform: "translate(0)" }], {
      duration: 1080,
      easing: "cubic-bezier(.17,.64,.24,1)",
    });
  drawing.querySelector(".postmark").animate(
    [
      { opacity: 0, transform: "translateY(-18px)" },
      { opacity: 1, transform: "translateY(4px)", offset: 0.7 },
      { opacity: 1, transform: "translateY(0)" },
    ],
    { duration: 330, delay: 770, fill: "backwards", easing: "ease-out" },
  );
}

async function copy(text, node, status, success) {
  try {
    await navigator.clipboard.writeText(text);
    status.textContent = success;
  } catch {
    if (node instanceof HTMLTextAreaElement) {
      node.focus();
      node.select();
    } else {
      const range = document.createRange();
      range.selectNodeContents(node);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
    }
    status.textContent = "A cópia automática falhou. Use a opção Copiar no texto selecionado.";
  }
}
if (get("instagram")) {
  get("profile").href = get("instagram").href;
  get("profile").hidden = false;
}
if (whatsapp) {
  get("copy-number").hidden = false;
  get("copy-number").onclick = () =>
    copy(get("number").textContent, get("number"), get("number-status"), "Número copiado.");
  get("open-chat").hidden = false;
}

function compose() {
  const lines = [
    "Olá, Heuller!",
    area.value && area.value !== "outro"
      ? "Quero conversar sobre " + area.selectedOptions[0].textContent.toLocaleLowerCase("pt-BR") + "."
      : "Gostaria de conversar sobre um projeto.",
    goal.value.trim(),
  ];
  for (const [id, label] of [
    ["audience", "Público"],
    ["materials", "Materiais disponíveis"],
    ["date", "Prazo desejado"],
  ]) {
    const text = get(id).value.trim();
    if (text) lines.push(label + " — " + text);
  }
  return lines.join("\n\n");
}
function error(field, id, text) {
  get(id).textContent = text;
  if (text) {
    field.setAttribute("aria-invalid", "true");
    field.focus();
  } else field.removeAttribute("aria-invalid");
}
function resetFeedback() {
  get("feedback").textContent = "";
  error(message, "draft-error", "");
  const long = encodeURIComponent(message.value.trim()).length > 1750;
  get("review-hint").textContent = !whatsapp
    ? "Edite o texto antes de copiar."
    : long
      ? "Para uma mensagem longa, copie o texto e cole na conversa. O WhatsApp vai abrir sem o rascunho."
      : "Ao abrir o WhatsApp, o texto será compartilhado com o aplicativo. Você confirma o envio lá. Para usar o Instagram, copie a mensagem.";
}
const instructions = get("guidance").textContent;
function showReview(on) {
  brief.hidden = on;
  review.hidden = !on;
  get("roteiro").scrollIntoView({ behavior: "instant" });
  document.querySelector("#draft-title span").textContent = on ? "Última leitura" : "Primeiro rascunho";
  get("guidance").textContent = on
    ? "A mensagem é sua. Edite o texto como preferir antes de abrir a conversa."
    : instructions;
  get("draft-title").focus({ preventScroll: true });
}
let generated = "",
  previous = "";
brief.addEventListener("submit", (event) => {
  event.preventDefault();
  if (!goal.value.trim()) {
    error(goal, "goal-error", "Conte em uma frase o que você gostaria de fazer.");
    return;
  }
  const next = compose();
  if (next !== generated || !message.value.trim()) {
    previous = message.value.trim() && message.value !== generated ? message.value : "";
    get("restore").textContent = "Recuperar edição anterior";
    get("restore").hidden = !previous;
    generated = next;
    message.value = next;
  }
  resetFeedback();
  showReview(true);
});
get("restore").onclick = () => {
  [message.value, previous] = [previous, message.value];
  get("restore").textContent = previous === generated ? "Usar texto do roteiro" : "Recuperar edição anterior";
  resetFeedback();
  message.focus();
};
goal.oninput = () => error(goal, "goal-error", "");
message.oninput = resetFeedback;
get("back").onclick = () => showReview(false);
function checkedText() {
  const text = message.value.trim();
  if (!text) error(message, "draft-error", "Escreva sua mensagem ou volte ao roteiro para ajustá-la.");
  return text;
}
get("copy").onclick = () => {
  const text = checkedText();
  if (text) copy(text, message, get("feedback"), "Mensagem copiada. Cole na conversa que preferir.");
};
get("open-chat").onclick = () => {
  const text = checkedText();
  if (!text || !whatsapp) return;
  const encoded = encodeURIComponent(text);
  const link = whatsapp.href + (encoded.length > 1750 ? "" : "?text=" + encoded);
  window.open(link, "_blank", "noopener,noreferrer");
  get("feedback").textContent =
    "Se a conversa não abrir, copie a mensagem e use o número no início da página.";
};
if (typeof drawing.animate === "function") {
  replay.onclick = printStamp;
  motion.addEventListener("change", printStamp);
  printStamp();
}
