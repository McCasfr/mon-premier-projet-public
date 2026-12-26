/* ============================================================
   Calculatrice — logique en JavaScript pur.
   Idée clé : on construit une expression (ex. "12+7"), puis on
   la calcule en toute sécurité sans utiliser eval().
   ============================================================ */

/* --- Thème clair/sombre (même comportement que la page d'accueil) --- */
const themeToggle = document.getElementById("themeToggle");
function appliquerTheme(theme) {
  document.documentElement.setAttribute("data-theme", theme);
  themeToggle.textContent = theme === "sombre" ? "☀️" : "🌙";
  localStorage.setItem("theme", theme);
}
appliquerTheme(localStorage.getItem("theme") || "clair");
themeToggle.addEventListener("click", () =>
  appliquerTheme(
    document.documentElement.getAttribute("data-theme") === "sombre"
      ? "clair"
      : "sombre"
  )
);
document.getElementById("annee").textContent = new Date().getFullYear();

/* --- État de la calculatrice --- */
const display = document.getElementById("calcDisplay");
const historyLine = document.getElementById("calcHistory");
const logList = document.getElementById("calcLog");
let expression = "";      // ex. "12+7"
let vientDeCalculer = false;

const symboles = { "/": "÷", "*": "×", "-": "−", "+": "+" };
const joli = (texte) =>
  texte.replace(/[/\*\-\+]/g, (s) => ` ${symboles[s] || s} `);

function afficher() {
  display.textContent = expression === "" ? "0" : joli(expression);
}

/* Calcule une expression simple "a op b op c…" de gauche à droite,
   en respectant × et ÷ avant + et −. Pas d'eval() : plus sûr. */
function calculer(expr) {
  const jetons = expr.match(/(\d+\.?\d*|\.\d+)|([+\-*/%])/g);
  if (!jetons) throw new Error("Expression vide");
  const nombres = [], operateurs = [];
  jetons.forEach((j) =>
    /[+\-*/]/.test(j) ? operateurs.push(j) : nombres.push(parseFloat(j))
  );
  // 1) Multiplications et divisions
  for (let i = 0; i < operateurs.length; ) {
    if (operateurs[i] === "*" || operateurs[i] === "/") {
      if (operateurs[i] === "/" && nombres[i + 1] === 0)
        throw new Error("Division par zéro");
      nombres.splice(
        i, 2,
        operateurs[i] === "*" ? nombres[i] * nombres[i + 1]
                              : nombres[i] / nombres[i + 1]
      );
      operateurs.splice(i, 1);
    } else i++;
  }
  // 2) Additions et soustractions
  let resultat = nombres[0];
  operateurs.forEach((op, i) => {
    resultat = op === "+" ? resultat + nombres[i + 1] : resultat - nombres[i + 1];
  });
  return Math.round(resultat * 1e10) / 1e10; // évite 0.1 + 0.2 = 0.30000000004
}

function ajouterAuJournal(ligne) {
  if (logList.querySelector("li")?.textContent.includes("Aucun calcul")) logList.innerHTML = "";
  const li = document.createElement("li");
  li.textContent = ligne;
  logList.prepend(li);
  while (logList.children.length > 8) logList.lastChild.remove();
}

function egal() {
  if (!expression || /[+\-*/]$/.test(expression)) return;
  try {
    const resultat = calculer(expression);
    historyLine.textContent = joli(expression) + " =";
    ajouterAuJournal(`${joli(expression)} = ${resultat}`);
    expression = String(resultat);
    vientDeCalculer = true;
  } catch (e) {
    display.textContent = "Erreur";
    historyLine.textContent = e.message;
    expression = "";
    return;
  }
  afficher();
}

function saisir(valeur) {
  if (vientDeCalculer && /[0-9.]/.test(valeur)) expression = "";
  vientDeCalculer = false;
  if (/[+\-*/]/.test(valeur)) {
    if (expression === "" && valeur !== "-") return;
    if (/[+\-*/]$/.test(expression)) expression = expression.slice(0, -1);
    historyLine.textContent = "";
  }
  expression += valeur;
  afficher();
}

/* --- Clics sur les touches --- */
document.getElementById("calcKeys").addEventListener("click", (e) => {
  const touche = e.target.closest(".calc-key");
  if (!touche) return;
  const { value, action } = touche.dataset;
  if (value) saisir(value);
  else if (action === "clear") { expression = ""; historyLine.textContent = ""; afficher(); }
  else if (action === "backspace") { expression = expression.slice(0, -1); afficher(); }
  else if (action === "percent") {
    const m = expression.match(/(\d+\.?\d*)$/);
    if (m) { expression = expression.slice(0, -m[1].length) + String(parseFloat(m[1]) / 100); afficher(); }
  }
  else if (action === "equals") egal();
});

/* --- Clavier --- */
document.addEventListener("keydown", (e) => {
  if (/^[0-9.]$/.test(e.key) || ["+", "-", "*", "/"].includes(e.key)) saisir(e.key);
  else if (e.key === "Enter" || e.key === "=") { e.preventDefault(); egal(); }
  else if (e.key === "Escape") { expression = ""; historyLine.textContent = ""; afficher(); }
  else if (e.key === "Backspace") { expression = expression.slice(0, -1); afficher(); }
  else if (e.key === "%") document.querySelector('[data-action="percent"]').click();
});

afficher();
