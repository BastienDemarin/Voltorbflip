import pygame
import sys
import numpy as np
from src.level import generate_board, generate_infos

# --- Constantes ---
ROWS, COLS = 6, 6
CELL_SIZE = 100
WIDTH, HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE

# Couleurs
GRAY = (160, 160, 160)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


def load_textures():
    """Charge et redimensionne toutes les textures du jeu."""
    textures = {
        'int': pygame.image.load("assets/voltorb_flip_textures/int_layout_tile.png").convert(),
        'off': pygame.image.load("assets/voltorb_flip_textures/basic_tile.png").convert(),
        'voltorb': pygame.image.load("assets/voltorb_flip_textures/voltorb_tile.png").convert(),
        'x1': pygame.image.load("assets/voltorb_flip_textures/x1_tile.png").convert(),
        'x2': pygame.image.load("assets/voltorb_flip_textures/x2_tile.png").convert(),
        'x3': pygame.image.load("assets/voltorb_flip_textures/x3_tile.png").convert()
    }
    
    # Redimensionner toutes les textures
    for key in textures:
        textures[key] = pygame.transform.scale(textures[key], (CELL_SIZE, CELL_SIZE))
    
    return textures


def init_music():
    """Initialise et lance la musique de fond."""
    pygame.mixer.init()
    pygame.mixer.music.load("assets/voltorb_flip_music/Johto Game Corner Remix.mp3")
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)


def create_texture_mapping(textures):
    """Crée le mapping entre les valeurs du plateau et les textures."""
    return {
        0: textures['voltorb'],
        1: textures['x1'],
        2: textures['x2'],
        3: textures['x3']
    }


def init_board_state():
    """Initialise l'état du plateau (toutes les cases cachées)."""
    return [[False for _ in range(COLS)] for _ in range(ROWS)]


def handle_click(event, board, voltorb_board, running_count,discovered_cells):
    """Gère le clic sur une case et met à jour le compteur."""
    x, y = event.pos
    row = y // CELL_SIZE
    col = x // CELL_SIZE
    if (row,col) not in discovered_cells:
        if row > 0 and col > 0 and row < ROWS and col < COLS:
            board[row][col] = True
            running_count *= voltorb_board[row-1, col-1]
        discovered_cells.append((row,col))
    
    return running_count


def draw_info_cell(screen, rect, level, coins, running_count, font):
    """Dessine la cellule d'information (coin supérieur gauche)."""
    pygame.draw.rect(screen, GRAY, rect)
    level_text = font.render(f"Niv:{level}", True, BLACK)
    points_text = font.render(f"Pts:{coins - running_count}", True, BLACK)
    screen.blit(level_text, (rect.x + 5, rect.y + 10))
    screen.blit(points_text, (rect.x + 5, rect.y + 50))


def draw_game_cell(screen, rect, row, col, board, voltorb_board, texture_mapping, textures):
    """Dessine une cellule de jeu."""
    game_row, game_col = row-1, col-1
    case_on = texture_mapping[voltorb_board[game_row, game_col]]
    texture = case_on if board[row][col] else textures['off']
    screen.blit(texture, rect)


def draw_board(screen, board, voltorb_board, infos, level, coins, running_count, textures, texture_mapping, font):
    """Dessine l'ensemble du plateau de jeu."""
    screen.fill(BLACK)
    
    for row in range(ROWS):
        for col in range(COLS):
            rect = pygame.Rect(col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            
            if row == 0 and col == 0:
                draw_info_cell(screen, rect, level, coins, running_count, font)
            elif row == 0 or col == 0:
                screen.blit(textures['int'], rect)
            else:
                draw_game_cell(screen, rect, row, col, board, voltorb_board, texture_mapping, textures)
            
            # Affichage des infos sur les bordures
            if (row, col) in infos:
                for text_str, pos_x, pos_y in infos[(row, col)]:
                    text = font.render(str(text_str), True, BLACK)
                    screen.blit(text, (rect.x + pos_x, rect.y + pos_y))
            
            # Contour noir
            pygame.draw.rect(screen, BLACK, rect, 2)


def check_game_status(running_count, coins):
    """
    Vérifie l'état de la partie.
    Retourne: 'win' si victoire, 'lose' si défaite, 'continue' sinon
    """
    if running_count == coins:
        return 'win'
    elif running_count == 0:
        return 'lose'
    return 'continue'


def play_level(screen, level, textures, texture_mapping, font):

    """Joue un niveau complet du jeu."""
    voltorb_board, coins = generate_board(level)
    infos = generate_infos(voltorb_board)
    board = init_board_state()
    DISCOVERED_CELLS = []
    running_count = 1
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'quit'
            if event.type == pygame.MOUSEBUTTONDOWN:
                running_count = handle_click(event, board, voltorb_board, running_count, DISCOVERED_CELLS)
        
        draw_board(screen, board, voltorb_board, infos, level, coins, running_count, textures, texture_mapping, font)
        pygame.display.flip()
        
        status = check_game_status(running_count, coins)
        if status == 'win':
            return 'win'
        elif status == 'lose':
            return 'lose'
    
    return 'continue'


def start_game():
    """Fonction principale du jeu."""
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Voltorb Flip")
    
    textures = load_textures()
    texture_mapping = create_texture_mapping(textures)
    init_music()
    
    font = pygame.font.Font(None, 40)
    level = 1
    max_level = 10
    
    while level <= max_level:
        result = play_level(screen, level, textures, texture_mapping, font)
        
        if result == 'quit':
            pygame.quit()
            sys.exit()
        elif result == 'win':
            level += 1
        elif result == 'lose':
            # Réinitialise le même niveau ou quitte
            pass
    
    print("Toutes les parties terminées !")
    pygame.quit()