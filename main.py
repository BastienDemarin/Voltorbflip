"""Point d'entrée du jeu Voltorb Flip."""

import pygame
import sys
from src.constants import WIDTH, HEIGHT, MAX_LEVEL, MAX_COINS
from src.level import generate_board, generate_infos
from src.game_state import GameState
from src.renderer import Renderer


def init_music() -> None:
    """Initialise et lance la musique de fond."""
    try:
        pygame.mixer.init()
        pygame.mixer.music.load("assets/voltorb_flip_music/Johto Game Corner Remix.mp3")
        pygame.mixer.music.set_volume(0.5)
        pygame.mixer.music.play(-1)
    except pygame.error as e:
        print(f"Impossible de charger la musique: {e}")


def handle_events(game_state: GameState, renderer: Renderer) -> str:
    """
    Gère tous les événements pygame.
    
    Args:
        game_state: État du jeu
        renderer: Renderer pour obtenir les rectangles
        
    Returns:
        'quit', 'quit_round', ou 'continue'
    """
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return 'quit'
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return 'quit'
            elif event.key == pygame.K_m:
                game_state.toggle_game_mode()
            elif event.key == pygame.K_q:
                return 'quit_round'
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            handle_mouse_click(event.pos, game_state, renderer)
    
    return 'continue'


def handle_mouse_click(pos: tuple, game_state: GameState, 
                       renderer: Renderer) -> None:
    """
    Gère les clics de souris.
    
    Args:
        pos: Position du clic (x, y)
        game_state: État du jeu
        renderer: Renderer pour calculer les zones
    """
    x, y = pos
    row = y // 100  # CELL_SIZE = 100
    col = x // 100
    
    # Vérifier si on clique dans le panneau de mémo
    if game_state.game_mode == "memo":
        # Zone du panneau de mémo (approximative)
        panel_rect = pygame.Rect(10, 610, 200, 120)
        clicked_symbol = game_state.memo_system.get_clicked_symbol(pos, panel_rect)
        
        if clicked_symbol is not None:
            game_state.selected_memo_symbol = clicked_symbol
            return
        
        # Sinon, ajouter un mémo sur la case
        game_state.add_memo(row, col)
    else:
        # Mode normal : révéler la case
        game_state.reveal_cell(row, col)


def play_level(screen: pygame.Surface, game_state: GameState, 
               renderer: Renderer) -> str:
    """
    Joue un niveau complet.
    
    Args:
        screen: Surface pygame
        game_state: État du jeu
        renderer: Renderer
        
    Returns:
        'quit', 'win', 'lose', ou 'quit_round'
    """
    voltorb_board, target_coins = generate_board(game_state.level)
    infos = generate_infos(voltorb_board)
    game_state.reset_board(voltorb_board)
    
    clock = pygame.time.Clock()
    
    while True:
        clock.tick(60)  # 60 FPS
        
        # Gestion des événements
        event_result = handle_events(game_state, renderer)
        if event_result in ('quit', 'quit_round'):
            return event_result
        
        # Rendu
        renderer.draw_board(game_state, infos, target_coins)
        pygame.display.flip()
        
        # Vérification de l'état du jeu
        status = game_state.check_win_condition(target_coins)
        if status != 'continue':
            # Afficher l'écran de fin pendant 2 secondes
            renderer.draw_game_over(status, game_state)
            pygame.display.flip()
            
            # Attendre que le joueur appuie sur ESPACE
            waiting = True
            while waiting:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return 'quit'
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE:
                            waiting = False
                        elif event.key == pygame.K_ESCAPE:
                            return 'quit'
            
            return status


def main():
    """Fonction principale du jeu."""
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT + 150))  # Espace pour les instructions
    pygame.display.set_caption("Voltorb Flip")
    
    init_music()
    
    game_state = GameState()
    renderer = Renderer(screen)
    
    print("=== Voltorb Flip ===")
    print("Objectif: Atteindre le niveau 8 et accumuler 50,000 coins!")
    print("\nCommandes:")
    print("- Clic gauche: Révéler une case")
    print("- M: Basculer en mode Mémo")
    print("- Q: Quitter la partie en cours (garde les coins)")
    print("- ESC: Quitter le jeu")
    
    while True:
        if game_state.total_coins >= MAX_COINS:
            print(f"\nFélicitations! Vous avez atteint {MAX_COINS} coins!")
            break
        
        if game_state.level > MAX_LEVEL:
            print(f"\nFélicitations! Vous avez terminé tous les niveaux!")
            print(f"Total de coins: {game_state.total_coins}")
            break
        
        result = play_level(screen, game_state, renderer)
        
        if result == 'quit':
            break
        elif result == 'win':
            game_state.handle_win()
            print(f"Niveau {game_state.level - 1} réussi! "
                  f"Total: {game_state.total_coins} coins")
        elif result == 'lose':
            game_state.handle_loss()
            print(f"Défaite! Niveau actuel: {game_state.level}")
        elif result == 'quit_round':
            game_state.quit_round()
            print(f"Partie quittée. Total: {game_state.total_coins} coins")
    
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()