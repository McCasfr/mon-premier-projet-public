# CV — Sènami Corneille AÏZANNON

CV remis en page au format PDF A4 standard (« norme CV ») à partir du fichier
Word d'origine.

## Fichier livré

- `CV_Aizannon_Senami_Corneille.pdf` — CV final : 1 page A4, police Lato
  intégrée au PDF, liens courriel cliquables, métadonnées (titre, auteur,
  langue `fr-FR`).

## Régénérer le PDF

```bash
pip install reportlab
python3 cv/generate_cv.py            # → cv/CV_Aizannon_Senami_Corneille.pdf
```

Le script `generate_cv.py` contient tout le contenu et la mise en page ;
`assets/` contient la photo, la signature et les polices Lato (licence OFL).

## Améliorations par rapport à l'original

- Format A4 strict, marges égales (17 mm), tout tient sur une seule page.
- Hiérarchie visuelle : en-tête nom + qualification + contacts, sections à
  filet doré, sous-titres, tableau des diplômes à en-tête bleu marine.
- Colonne latérale pour l'état civil, les langues, les distinctions, les
  compétences et l'attestation signée.
- Polices intégrées (rendu identique sur tout appareil), texte sélectionnable.
- Numérote automatiquement les pages si le contenu venait à dépasser une page.
