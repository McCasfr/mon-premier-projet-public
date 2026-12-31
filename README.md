# 🚀 InnovAction — Notre premier projet public

Bienvenue sur notre premier dépôt GitHub public !  
C'est le **site vitrine d'InnovAction, développé en HTML, CSS et JavaScript** (sans aucune librairie externe), qui contient deux mini-applications interactives. Il nous sert à développer nos compétences en développement web et à partager nos progrès.

## 🌐 Voir le site

### 🚀 En ligne : **[mccasfr.github.io/mon-premier-projet-public](https://mccasfr.github.io/mon-premier-projet-public/)**

Le site est publié gratuitement avec GitHub Pages et mis à jour automatiquement à chaque modification. Pages directes :

- 🏠 Accueil : https://mccasfr.github.io/mon-premier-projet-public/
- 🧮 Calculatrice : https://mccasfr.github.io/mon-premier-projet-public/calculatrice.html
- ✅ Liste de tâches : https://mccasfr.github.io/mon-premier-projet-public/taches.html

### 💻 En local

Ouvrez simplement `index.html` dans un navigateur, ou lancez un petit serveur local :

```bash
# Avec Python (déjà installé sur la plupart des ordinateurs)
python3 -m http.server 8000
# Puis ouvrez http://localhost:8000 dans votre navigateur
```

## ✨ Fonctionnalités

| Fonctionnalité | Description |
|---|---|
| 🌙 Mode sombre / clair | Bouton en haut à droite, choix mémorisé d'une visite à l'autre |
| ✍️ Effet machine à écrire | Le titre de la page d'accueil s'écrit tout seul |
| 📊 Compétences animées | Barres de progression et compteurs animés au défilement |
| 🔎 Filtres de projets | Affichez les projets par catégorie |
| 📱 Design responsive | Menu mobile et mise en page adaptée aux téléphones |
| 🧮 Calculatrice | Souris + clavier, priorités de calcul et historique |
| ✅ Liste de tâches | Ajout, filtres et sauvegarde automatique (`localStorage`) |
| ✉️ Formulaire de contact | Validation complète en JavaScript (démonstration, sans envoi réel) |

## 📁 Structure du projet

```
mon-premier-projet-public/
├── .github/workflows/pages.yml  # Déploiement automatique sur GitHub Pages
├── index.html          # Page d'accueil (portfolio)
├── calculatrice.html   # Mini-application : calculatrice
├── taches.html         # Mini-application : liste de tâches
├── style.css           # Tous les styles (clair, sombre, responsive)
├── script.js           # JavaScript de la page d'accueil
├── calculatrice.js     # Logique de la calculatrice
├── taches.js           # Logique de la liste de tâches
└── README.md           # Ce fichier
```

## 🛠️ Technologies

- **HTML5** — structure sémantique des pages
- **CSS3** — variables, Flexbox, Grid, animations, mode sombre
- **JavaScript** (vanilla) — DOM, événements, `IntersectionObserver`, `localStorage`
- **Git & GitHub** — versionnement et publication

## 🎨 Personnaliser le site

1. **Changer le nom** : remplacez « InnovAction » dans les fichiers `.html`.
2. **Changer les couleurs** : modifiez les variables en haut de `style.css` (`--accent`, `--accent-2`, `--bg`, etc.).
3. **Adapter les textes** : sections « À propos », « Compétences » et « Parcours » dans `index.html`.
4. **Ajouter un projet** : copiez un bloc `.project-card` dans `index.html` et créez sa page.

## 🗺️ Feuille de route

- [x] Premier dépôt public et README
- [x] Portfolio responsive avec mode sombre
- [x] Calculatrice avec historique
- [x] Liste de tâches avec sauvegarde locale
- [x] Publier le site en ligne (GitHub Pages) : https://mccasfr.github.io/mon-premier-projet-public/
- [ ] Connecter le formulaire à un vrai service d'envoi
- [ ] Ajouter un troisième mini-projet (jeu ou quiz)

## 📄 Licence

Ce projet est publié sous licence MIT — vous pouvez le copier, le modifier et l'utiliser librement. Voir le fichier [LICENSE](LICENSE).

---

*Fait avec ❤️ au Bénin — les suggestions sont les bienvenues via les [Issues](https://github.com/McCasfr/mon-premier-projet-public/issues) du dépôt !*
