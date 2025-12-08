"""Constantes du jeu Voltorb Flip."""

# Dimensions de la grille
ROWS, COLS = 6, 6
CELL_SIZE = 100
WIDTH, HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE

# Couleurs
GRAY = (160, 160, 160)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (200, 0, 0)
BLUE = (0, 100, 200)
GREEN = (0, 150, 0)
YELLOW = (200, 200, 0)
MEMO_BG = (240, 240, 240)

# Niveau maximum
MAX_LEVEL = 8
MAX_COINS = 50000

# Modes de jeu
MODE_NORMAL = "normal"
MODE_MEMO = "memo"

# Symboles de mémo
MEMO_SYMBOLS = {
    'voltorb': 0,
    'x1': 1,
    'x2': 2,
    'x3': 3
}