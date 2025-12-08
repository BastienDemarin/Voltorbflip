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


## Licence

Ce projet est créé à des fins éducatives. Voltorb Flip est la propriété de Nintendo/Game Freak/Creatures Inc.
