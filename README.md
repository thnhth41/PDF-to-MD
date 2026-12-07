# Convertisseur PDF → Markdown

Application Windows légère permettant de convertir un ou plusieurs fichiers PDF en fichiers Markdown (`.md`) en quelques clics, sans passer par le terminal.

## Fonctionnalités

- **Interface graphique simple** : sélection de fichiers via l'explorateur Windows.
- **Conversion par lot** : possibilité de sélectionner plusieurs PDF en même temps (`Ctrl` ou `Shift`).
- **Organisation automatique** : chaque fichier `.md` est généré directement dans le même dossier que le PDF d'origine, avec séparation par page.

## Utilisation rapide (sans installer Python)

1. Télécharge le fichier **`convertisseur_pdf.exe`** depuis l'onglet **Releases** de ce dépôt.
2. Double-clique sur `convertisseur_pdf.exe` pour lancer l'application.
3. Clique sur **Choisir des fichiers PDF...** et sélectionne tes documents.

## Lancer depuis le code source (avec Python)

### Prérequis
- Python 3.10 ou plus récent (`tkinter` est inclus par défaut sur Windows).
- La bibliothèque `pypdf`.

### Installation et lancement
```bash
pip install pypdf
python convertisseur_pdf.pyw
```

## Structure du projet

- `convertisseur_pdf.pyw` : code source de l'application avec interface graphique.
- `dcmm.py` : version en ligne de commande (`python dcmm.py fichier.pdf`).