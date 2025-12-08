# Voltorb Flip

Une implémentation Python du mini-jeu **Voltorb Flip** de Pokémon HeartGold/SoulSilver.

## Description

Voltorb Flip est un jeu de puzzle qui combine des éléments de Picross et du Démineur. Le joueur doit retourner des cartes sur une grille 5×5 pour accumuler des points sans toucher les Voltorb.

### Règles du jeu

- **Objectif**: Trouver toutes les cartes ×2 et ×3 sans toucher de Voltorb
- **Cartes**:
  - ×1 : Multiplie par 1 (neutre)
  - ×2 : Double vos points
  - ×3 : Triple vos points
  - Voltorb : Vous fait perdre tous vos points et termine la partie
- **Progression**: Gagnez pour monter de niveau, perdez pour redescendre
- **Niveau 8**: Atteint en gagnant 5 parties consécutives avec 8+ cartes retournées
- **Maximum**: 50,000 coins

## Installation

```bash
# Cloner le projet
git clone <votre-repo>
cd voltorb_flip

# Installer les dépendances
pip install -r requirements.txt
```

## Structure du projet

```
voltorb_flip/
│
├── src/
│   ├── __init__.py
│   ├── constants.py      # Constantes du jeu
│   ├── level.py          # Génération des niveaux
│   ├── game_state.py     # Gestion de l'état du jeu
│   ├── renderer.py       # Rendu graphique
│   └── memo.py           # Système de mémo
│
├── assets/
│   ├── voltorb_flip_textures/
│   │   ├── basic_tile.png
│   │   ├── voltorb_tile.png
│   │   ├── x1_tile.png
│   │   ├── x2_tile.png
│   │   ├── x3_tile.png
│   │   └── int_layout_tile.png
│   └── voltorb_flip_music/
│       └── Johto Game Corner Remix.mp3
│
├── main.py               # Point d'entrée
├── requirements.txt
└── README.md
```

## Utilisation

```bash
python main.py
```

### Commandes

- **Clic gauche**: Révéler une case (mode normal) ou placer un mémo (mode mémo)
- **M**: Basculer entre mode normal et mode mémo
- **Q**: Quitter la partie en cours (garde les coins gagnés)
- **ESC**: Quitter le jeu

### Mode Mémo

Le mode mémo vous permet de marquer les cases avec des symboles pour vous aider à planifier votre stratégie :

- **V** (rouge) : Voltorb probable
- **1** (gris) : ×1 probable
- **2** (bleu) : ×2 probable
- **3** (jaune) : ×3 probable

1. Appuyez sur **M** pour activer le mode mémo
2. Sélectionnez un symbole dans le panneau en bas
3. Cliquez sur les cases pour placer/retirer des symboles
4. Appuyez sur **M** pour revenir au mode normal

## Fonctionnalités

✅ Génération de niveaux fidèle au jeu original
✅ Système de progression avec 8 niveaux
✅ Mode mémo pour marquer les cases
✅ Affichage des informations (somme et nombre de Voltorb par ligne/colonne)
✅ Musique de fond
✅ Textures graphiques
✅ Système de coins persistant
✅ Règles de régression de niveau
✅ Condition spéciale pour atteindre le niveau 8

## Améliorations apportées

- **Architecture modulaire**: Code organisé en modules séparés
- **Système de mémo complet**: 4 symboles pour marquer les cases
- **Gestion d'état robuste**: Classe GameState pour gérer toute la logique
- **Rendu séparé**: Classe Renderer pour toute la logique graphique
- **Gestion des erreurs**: Textures de remplacement si les fichiers sont manquants
- **Commentaires et docstrings**: Code bien documenté
- **Type hints**: Pour une meilleure lisibilité

## Configuration

Les constantes du jeu peuvent être modifiées dans `src/constants.py` :

- `CELL_SIZE`: Taille des cases (100px par défaut)
- `MAX_LEVEL`: Niveau maximum (8)
- `MAX_COINS`: Plafond de coins (50,000)

## Dépendances

- Python 3.8+
- pygame 2.5.0+
- numpy 1.24.0+
- polars 0.19.0+

## Licence

Ce projet est créé à des fins éducatives. Voltorb Flip est la propriété de Nintendo/Game Freak/Creatures Inc.

## Crédits

- Jeu original: Pokémon HeartGold/SoulSilver (Nintendo)
- Implémentation: Version Python refactorisée