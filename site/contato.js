// Os canais são links diretos. O roteiro opcional vive apenas nesta página.
const get = (id) => document.getElementById(id);
const whatsapp = get("whatsapp");
// A mensagem direta e o roteiro partem sempre do número sem parâmetros.
const chatBase = whatsapp?.href;
const subjects = new Map([
  ["sites", "um site"],
  ["direcao", "direção criativa"],
  ["arquitetura", "arquitetura da informação"],
  ["ia", "o uso de inteligência artificial em um projeto"],
  ["editorial", "um projeto editorial"],
  ["audiovisual", "imagens e animações"],
]);
function chatLink(text) {
  let encoded;
  try { encoded = encodeURIComponent(text); } catch { return chatBase; }
  return encoded && encoded.length <= 1750 ? chatBase + "?text=" + encoded : chatBase;
}
const brief = get("brief");
const review = get("review");
const message = get("message");
const area = get("area");
const goal = get("goal");
const requested = new URLSearchParams(location.search).get("area");
if (requested && [...area.options].some((opt) => opt.value === requested)) {
  area.value = requested;
  const back = document.querySelector('footer a[href="servicos.html"]');
  if (back && requested !== "outro") {
    back.hash = requested;
    const label = back.querySelector("span");
    if (label) label.textContent = area.selectedOptions[0].textContent;
    else back.textContent = "← " + area.selectedOptions[0].textContent;
  }
}
// Apenas a origem determina o link de retorno. Os exemplos nunca entram no texto digitado.
const examples = {
  "": "Minha equipe perde tempo procurando documentos. Quero entender o que podemos melhorar.",
  "sites": "Dou aulas e presto consultoria. Quero apresentar as duas atividades no mesmo site.",
  "direcao": "Já tenho uma marca e quero definir a aparência das minhas apresentações e publicações.",
  "arquitetura": "Temos dez anos de boletins. Precisamos abrir vários arquivos para encontrar um assunto.",
  "ia": "Quero testar uma forma de localizar as fontes usadas nos relatórios da equipe.",
  "editorial": "Preciso de um modelo de apresentação que minha equipe possa atualizar a cada reunião.",
  "audiovisual": "Quero mostrar no meu site como as peças de um produto se encaixam.",
  "outro": "Gostaria de conversar sobre…"
};
const lead = document.querySelector(".correspondence .lead");
const defaultLead = lead.textContent.trim();
function syncArea() {
  goal.placeholder = examples[area.value] || examples[""];
  const subject = subjects.get(area.value);
  const greeting = subject ? "Olá, Heuller! Gostaria de conversar sobre " + subject + "." : "";
  if (whatsapp) whatsapp.href = chatLink(greeting);
  if (!greeting || !whatsapp) {
    lead.textContent = defaultLead;
    return;
  }
  const quote = document.createElement("span");
  quote.style.display = "block";
  quote.style.marginBottom = ".55em";
  quote.textContent = "“" + greeting + "”";
  const hint = document.createElement("span");
  hint.style.fontSize = ".85em";
  hint.textContent = "Você pode editar essa frase no WhatsApp antes de enviar.";
  lead.replaceChildren(quote, hint);
}
syncArea();
area.addEventListener("change", syncArea);
window.addEventListener("pageshow", syncArea);
get("roteiro").hidden = false;
document.querySelector(".draft-link").hidden = false;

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
    status.textContent = "O texto está selecionado. Use a opção “Copiar” do seu dispositivo.";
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
  const lines = ["Olá, Heuller!"];
  if (!area.value) lines.push("Gostaria de conversar sobre um projeto.");
  else if (area.value !== "outro")
    lines.push("Quero conversar sobre " + area.selectedOptions[0].textContent.toLocaleLowerCase("pt-BR") + ".");
  lines.push(goal.value.trim());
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
const includeDraft = get("include-draft");
function updateHint() {
  const text = message.value.trim();
  const canInclude = whatsapp && text && chatLink(text) !== chatBase;
  get("link-choice").hidden = !canInclude;
  if (!canInclude) includeDraft.checked = false;
  get("review-hint").textContent = !whatsapp || !text
    ? "Revise o texto antes de copiar."
    : !canInclude
      ? "O texto é longo para um link. Copie a mensagem e cole na conversa."
      : includeDraft.checked
        ? "Ao abrir a conversa, o WhatsApp recebe o texto no link, que pode ficar no histórico do navegador. Você decide se envia a mensagem."
        : "Copie a mensagem e cole na conversa. O WhatsApp abre sem o rascunho.";
}
includeDraft.onchange = updateHint;
window.addEventListener("pageshow", resetFeedback);
function resetFeedback() {
  get("feedback").textContent = "";
  error(message, "draft-error", "");
  includeDraft.checked = false;
  updateHint();
}
const instructions = get("guidance").textContent;
function showReview(on) {
  brief.hidden = on;
  review.hidden = !on;
  get("draft-intro-note").hidden = on;
  get("roteiro").scrollIntoView({ behavior: "instant" });
  document.querySelector("#draft-title span").textContent = on ? "Revisar mensagem" : "Primeiro rascunho";
  get("guidance").textContent = on
    ? "Edite o texto como preferir. A mensagem ainda não foi enviada."
    : instructions;
  get("draft-title").focus({ preventScroll: true });
}
let generated = "",
  previous = "";
brief.addEventListener("submit", (event) => {
  event.preventDefault();
  if (!goal.value.trim()) {
    error(goal, "goal-error", "Conte em poucas palavras o que você precisa.");
    return;
  }
  const next = compose();
  if (next !== generated || !message.value.trim()) {
    if (message.value.trim() && message.value !== generated) previous = message.value;
    else if (previous === generated) previous = "";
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
  const link = includeDraft.checked ? chatLink(text) : chatBase;
  window.open(link, "_blank", "noopener,noreferrer");
  get("feedback").textContent =
    "Se a conversa não abrir, copie a mensagem e use o número no início da página.";
};
