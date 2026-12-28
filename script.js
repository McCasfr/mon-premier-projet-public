/* ============================================================
   Mon premier projet public — JavaScript de la page d'accueil
   Chaque bloc est commenté pour faciliter l'apprentissage.
   ============================================================ */

/* ---------- 1. Mode sombre / clair (mémorisé) ---------- */
const themeToggle = document.getElementById("themeToggle");

function appliquerTheme(theme) {
  document.documentElement.setAttribute("data-theme", theme);
  themeToggle.textContent = theme === "sombre" ? "☀️" : "🌙";
  localStorage.setItem("theme", theme);
}
// Au chargement : on restaure le choix précédent (clair par défaut)
appliquerTheme(localStorage.getItem("theme") || "clair");

themeToggle.addEventListener("click", () => {
  const actuel = document.documentElement.getAttribute("data-theme");
  appliquerTheme(actuel === "sombre" ? "clair" : "sombre");
});

/* ---------- 2. Menu mobile ---------- */
const navToggle = document.getElementById("navToggle");
const navLinks = document.getElementById("navLinks");

navToggle.addEventListener("click", () => {
  const ouvert = navLinks.classList.toggle("open");
  navToggle.setAttribute("aria-expanded", ouvert);
});
// Fermer le menu après un clic sur un lien
navLinks.querySelectorAll("a").forEach((lien) =>
  lien.addEventListener("click", () => navLinks.classList.remove("open"))
);

/* ---------- 3. Texte qui s'écrit tout seul (effet machine à écrire) ---------- */
const phrases = [
  "des sites web modernes",
  "des mini-applications utiles",
  "des solutions numériques sur mesure",
  "des projets innovants, pas à pas",
];
const typedText = document.getElementById("typedText");
let phraseIndex = 0, charIndex = 0, efface = false;

function machineAEcrire() {
  const phrase = phrases[phraseIndex];
  typedText.textContent = phrase.slice(0, charIndex);

  if (!efface) {
    if (charIndex < phrase.length) {
      charIndex++;
      setTimeout(machineAEcrire, 70);
    } else {
      efface = true;
      setTimeout(machineAEcrire, 1600); // petite pause avant d'effacer
    }
  } else if (charIndex > 0) {
    charIndex--;
    setTimeout(machineAEcrire, 35);
  } else {
    efface = false;
    phraseIndex = (phraseIndex + 1) % phrases.length;
    setTimeout(machineAEcrire, 300);
  }
}
machineAEcrire();

/* ---------- 4. Apparition des sections + barres + compteurs au défilement ---------- */
function animerCompteur(element) {
  const cible = Number(element.dataset.count);
  const suffixe = element.dataset.suffix || "";
  const duree = 1200, depart = performance.now();
  function pas(maintenant) {
    const progression = Math.min((maintenant - depart) / duree, 1);
    element.textContent = Math.round(cible * progression) + suffixe;
    if (progression < 1) requestAnimationFrame(pas);
  }
  requestAnimationFrame(pas);
}

const observateur = new IntersectionObserver(
  (entrees) => {
    entrees.forEach((entree) => {
      if (!entree.isIntersecting) return;
      entree.target.classList.add("visible");
      // Barres de compétences
      entree.target.querySelectorAll(".skill-fill").forEach((barre) => {
        barre.style.width = barre.dataset.level + "%";
      });
      // Compteurs du hero
      entree.target.querySelectorAll("[data-count]").forEach(animerCompteur);
      observateur.unobserve(entree.target);
    });
  },
  { threshold: 0.2 }
);
document
  .querySelectorAll(".reveal, .hero")
  .forEach((el) => observateur.observe(el));

/* ---------- 5. Filtres des projets ---------- */
document.querySelectorAll(".filter-btn").forEach((bouton) => {
  bouton.addEventListener("click", () => {
    document
      .querySelectorAll(".filter-btn")
      .forEach((b) => b.classList.remove("active"));
    bouton.classList.add("active");

    const filtre = bouton.dataset.filter;
    document.querySelectorAll(".project-card").forEach((carte) => {
      const visible =
        filtre === "tous" || carte.dataset.category.split(" ").includes(filtre);
      carte.classList.toggle("hidden", !visible);
    });
  });
});

/* ---------- 6. Formulaire de contact (validation en JavaScript) ---------- */
const formulaire = document.getElementById("contactForm");
const feedback = document.getElementById("formFeedback");

formulaire.addEventListener("submit", (evenement) => {
  evenement.preventDefault(); // empêche le rechargement de la page

  const nom = document.getElementById("nom").value.trim();
  const email = document.getElementById("email").value.trim();
  const message = document.getElementById("message").value.trim();
  const emailValide = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);

  if (!nom || !email || !message) {
    feedback.textContent = "⚠️ Merci de remplir tous les champs.";
    feedback.className = "form-feedback erreur";
    return;
  }
  if (!emailValide) {
    feedback.textContent = "⚠️ L'adresse e-mail ne semble pas valide.";
    feedback.className = "form-feedback erreur";
    return;
  }
  feedback.textContent = `✅ Merci ${nom} ! Votre message est prêt (démonstration : aucun e-mail n'a été envoyé).`;
  feedback.className = "form-feedback succes";
  formulaire.reset();
});

/* ---------- 7. Bouton « retour en haut » + année automatique ---------- */
const backToTop = document.getElementById("backToTop");
window.addEventListener("scroll", () => {
  backToTop.classList.toggle("visible", window.scrollY > 400);
});
backToTop.addEventListener("click", () =>
  window.scrollTo({ top: 0, behavior: "smooth" })
);

document.getElementById("annee").textContent = new Date().getFullYear();
