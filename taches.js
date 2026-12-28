/* ============================================================
   Liste de tâches — JavaScript + localStorage.
   Les tâches sont stockées dans le navigateur : aucune base de
   données, aucun serveur nécessaire.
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

/* --- Données : chargement depuis le localStorage --- */
const CLE_STOCKAGE = "mes-taches";
let taches = JSON.parse(localStorage.getItem(CLE_STOCKAGE) || "[]");
let filtreActuel = "toutes";

// Quelques exemples au tout premier lancement
if (localStorage.getItem(CLE_STOCKAGE) === null) {
  taches = [
    { id: Date.now(), texte: "Découvrir ce premier projet public", faite: true },
    { id: Date.now() + 1, texte: "Essayer la calculatrice", faite: false },
    { id: Date.now() + 2, texte: "Ajouter votre première tâche ci-dessus", faite: false },
  ];
}

const formulaire = document.getElementById("todoForm");
const champ = document.getElementById("todoInput");
const liste = document.getElementById("todoList");
const vide = document.getElementById("todoEmpty");

function sauvegarder() {
  localStorage.setItem(CLE_STOCKAGE, JSON.stringify(taches));
}

/* --- Affichage de la liste selon le filtre choisi --- */
function afficherTaches() {
  const visibles = taches.filter((t) =>
    filtreActuel === "toutes" ? true :
    filtreActuel === "actives" ? !t.faite : t.faite
  );

  liste.innerHTML = "";
  visibles.forEach((tache) => {
    const li = document.createElement("li");
    li.className = "todo-item" + (tache.faite ? " done" : "");

    const caseACocher = document.createElement("input");
    caseACocher.type = "checkbox";
    caseACocher.checked = tache.faite;
    caseACocher.setAttribute("aria-label", "Marquer comme terminée : " + tache.texte);
    caseACocher.addEventListener("change", () => {
      tache.faite = caseACocher.checked;
      sauvegarder();
      afficherTaches();
    });

    const texte = document.createElement("label");
    texte.textContent = tache.texte;
    texte.addEventListener("click", () => caseACocher.click());

    const supprimer = document.createElement("button");
    supprimer.className = "todo-delete";
    supprimer.textContent = "🗑️";
    supprimer.title = "Supprimer cette tâche";
    supprimer.setAttribute("aria-label", "Supprimer : " + tache.texte);
    supprimer.addEventListener("click", () => {
      taches = taches.filter((t) => t.id !== tache.id);
      sauvegarder();
      afficherTaches();
    });

    li.append(caseACocher, texte, supprimer);
    liste.appendChild(li);
  });

  vide.style.display = visibles.length === 0 ? "block" : "none";

  const terminees = taches.filter((t) => t.faite).length;
  document.getElementById("todoCount").textContent =
    `${taches.length} tâche${taches.length > 1 ? "s" : ""} au total`;
  document.getElementById("todoDone").textContent =
    `${terminees} terminée${terminees > 1 ? "s" : ""}`;
}

/* --- Ajout d'une tâche --- */
formulaire.addEventListener("submit", (evenement) => {
  evenement.preventDefault();
  const texte = champ.value.trim();
  if (!texte) return;
  taches.unshift({ id: Date.now(), texte, faite: false });
  champ.value = "";
  filtreActuel = "toutes";
  document.querySelectorAll(".todo-filter").forEach((b) =>
    b.classList.toggle("active", b.dataset.filter === "toutes")
  );
  sauvegarder();
  afficherTaches();
  champ.focus();
});

/* --- Filtres : Toutes / À faire / Terminées --- */
document.querySelectorAll(".todo-filter").forEach((bouton) => {
  bouton.addEventListener("click", () => {
    document
      .querySelectorAll(".todo-filter")
      .forEach((b) => b.classList.remove("active"));
    bouton.classList.add("active");
    filtreActuel = bouton.dataset.filter;
    afficherTaches();
  });
});

/* --- Nettoyage des tâches terminées --- */
document.getElementById("clearDone").addEventListener("click", () => {
  taches = taches.filter((t) => !t.faite);
  sauvegarder();
  afficherTaches();
});

afficherTaches();
