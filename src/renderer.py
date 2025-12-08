"""Rendu graphique du jeu."""

import pygame
from typing import Dict, Tuple
from .constants import (ROWS, COLS, CELL_SIZE, BLACK, WHITE, GRAY, GREEN, 
                        RED, BLUE, MODE_MEMO, MODE_NORMAL)
from .game_state import GameState


class Renderer:
    """Gère le rendu graphique du jeu."""
    
    def __init__(self, screen: pygame.Surface):
        """
        Initialise le renderer.
        
        Args:
            screen: Surface pygame principale
        """
        self.screen = screen
        self.textures = self._load_textures()
        self.texture_mapping = self._create_texture_mapping()
        self.font = pygame.font.Font(None, 40)
        self.small_font = pygame.font.Font(None, 28)
    
    def _load_textures(self) -> Dict[str, pygame.Surface]:
        """
        Charge et redimensionne toutes les textures.
        
        Returns:
            Dictionnaire des textures chargées
        """
        texture_files = {
            'int': "assets/voltorb_flip_textures/int_layout_tile.png",
            'off': "assets/voltorb_flip_textures/basic_tile.png",
            'voltorb': "assets/voltorb_flip_textures/voltorb_tile.png",
            'x1': "assets/voltorb_flip_textures/x1_tile.png",
            'x2': "assets/voltorb_flip_textures/x2_tile.png",
            'x3': "assets/voltorb_flip_textures/x3_tile.png"
        }
        
        textures = {}
        for key, path in texture_files.items():
            try:
                texture = pygame.image.load(path).convert()
                textures[key] = pygame.transform.scale(texture, (CELL_SIZE, CELL_SIZE))
            except pygame.error as e:
                print(f"Erreur lors du chargement de {path}: {e}")
                # Créer une texture de remplacement
                textures[key] = self._create_placeholder_texture(key)
        
        return textures
    
    def _create_placeholder_texture(self, key: str) -> pygame.Surface:
        """
        Crée une texture de remplacement si le fichier n'existe pas.
        
        Args:
            key: Clé de la texture
            
        Returns:
            Surface de remplacement
        """
        surface = pygame.Surface((CELL_SIZE, CELL_SIZE))
        colors = {
            'int': GRAY,
            'off': WHITE,
            'voltorb': RED,
            'x1': WHITE,
            'x2': BLUE,
            'x3': GREEN
        }
        surface.fill(colors.get(key, WHITE))
        
        # Ajouter du texte
        font = pygame.font.Font(None, 36)
        text = font.render(key.upper(), True, BLACK)
        text_rect = text.get_rect(center=(CELL_SIZE//2, CELL_SIZE//2))
        surface.blit(text, text_rect)
        
        return surface
    
    def _create_texture_mapping(self) -> Dict[int, pygame.Surface]:
        """
        Crée le mapping entre valeurs et textures.
        
        Returns:
            Dictionnaire de mapping
        """
        return {
            0: self.textures['voltorb'],
            1: self.textures['x1'],
            2: self.textures['x2'],
            3: self.textures['x3']
        }
    
    def draw_info_cell(self, rect: pygame.Rect, game_state: GameState, 
                       target_coins: int) -> None:
        """
        Dessine la cellule d'information (coin supérieur gauche).
        
        Args:
            rect: Rectangle de la cellule
            game_state: État du jeu
            target_coins: Coins cibles pour ce niveau
        """
        pygame.draw.rect(self.screen, GRAY, rect)
        
        level_text = self.font.render(f"Niv:{game_state.level}", True, BLACK)
        coins_earned = self.font.render(f"×{game_state.running_count}", True, BLACK)
        
        # Coins totaux
        total_text = self.small_font.render(
            f"Total: {game_state.total_coins}", True, BLACK
        )
        
        self.screen.blit(level_text, (rect.x + 5, rect.y + 5))
        self.screen.blit(coins_earned, (rect.x + 5, rect.y + 35))
        self.screen.blit(total_text, (rect.x + 5, rect.y + 65))
    
    def draw_game_cell(self, rect: pygame.Rect, row: int, col: int, 
                       game_state: GameState) -> None:
        """
        Dessine une cellule de jeu.
        
        Args:
            rect: Rectangle de la cellule
            row: Ligne
            col: Colonne
            game_state: État du jeu
        """
        game_row, game_col = row - 1, col - 1
        
        if game_state.revealed[row][col]:
            # Case révélée : afficher la vraie valeur
            cell_value = game_state.voltorb_board[game_row, game_col]
            texture = self.texture_mapping[cell_value]
        else:
            # Case cachée
            texture = self.textures['off']
        
        self.screen.blit(texture, rect)
        
        # Dessiner les mémos si la case n'est pas révélée
        if not game_state.revealed[row][col]:
            game_state.memo_system.draw_memo(self.screen, rect, row, col)
    
    def draw_board(self, game_state: GameState, infos: Dict, 
                   target_coins: int) -> None:
        """
        Dessine l'ensemble du plateau.
        
        Args:
            game_state: État du jeu
            infos: Informations des lignes/colonnes
            target_coins: Coins cibles
        """
        self.screen.fill(BLACK)
        
        for row in range(ROWS):
            for col in range(COLS):
                rect = pygame.Rect(col * CELL_SIZE, row * CELL_SIZE, 
                                 CELL_SIZE, CELL_SIZE)
                
                if row == 0 and col == 0:
                    self.draw_info_cell(rect, game_state, target_coins)
                elif row == 0 or col == 0:
                    self.screen.blit(self.textures['int'], rect)
                else:
                    self.draw_game_cell(rect, row, col, game_state)
                
                # Afficher les infos sur les bordures
                if (row, col) in infos:
                    for text_str, pos_x, pos_y in infos[(row, col)]:
                        text = self.font.render(str(text_str), True, BLACK)
                        self.screen.blit(text, (rect.x + pos_x, rect.y + pos_y))
                
                # Contour
                pygame.draw.rect(self.screen, BLACK, rect, 2)
        
        # Dessiner le panneau de mémo si en mode mémo
        if game_state.game_mode == MODE_MEMO:
            memo_panel_rect = game_state.memo_system.draw_memo_panel(
                self.screen, 10, ROWS * CELL_SIZE + 10, 
                game_state.selected_memo_symbol
            )
        
        # Instructions
        self._draw_instructions(game_state)
    
    def _draw_instructions(self, game_state: GameState) -> None:
        """
        Affiche les instructions en bas de l'écran.
        
        Args:
            game_state: État du jeu
        """
        y_offset = ROWS * CELL_SIZE + 10
        
        if game_state.game_mode == MODE_NORMAL:
            instructions = [
                "Clic gauche: Révéler une case",
                "M: Mode Mémo | Q: Quitter la partie | ESC: Quitter le jeu"
            ]
        else:
            instructions = [
                "Clic gauche: Placer un mémo",
                "M: Mode Normal | Q: Quitter la partie"
            ]
        
        for i, instruction in enumerate(instructions):
            text = self.small_font.render(instruction, True, WHITE)
            self.screen.blit(text, (250, y_offset + i * 30))
    
    def draw_game_over(self, result: str, game_state: GameState) -> None:
        """
        Affiche l'écran de fin de partie.
        
        Args:
            result: 'win' ou 'lose'
            game_state: État du jeu
        """
        overlay = pygame.Surface((COLS * CELL_SIZE, ROWS * CELL_SIZE))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Révéler tout le plateau
        for row in range(1, ROWS):
            for col in range(1, COLS):
                rect = pygame.Rect(col * CELL_SIZE, row * CELL_SIZE, 
                                 CELL_SIZE, CELL_SIZE)
                game_row, game_col = row - 1, col - 1
                cell_value = game_state.voltorb_board[game_row, game_col]
                texture = self.texture_mapping[cell_value]
                self.screen.blit(texture, rect)
                pygame.draw.rect(self.screen, BLACK, rect, 2)
        
        # Message
        big_font = pygame.font.Font(None, 72)
        if result == 'win':
            message = big_font.render("VICTOIRE!", True, GREEN)
            coins_text = self.font.render(
                f"+{game_state.running_count} coins", True, WHITE
            )
        else:
            message = big_font.render("DÉFAITE!", True, RED)
            coins_text = self.font.render("Vous avez perdu vos gains", True, WHITE)
        
        message_rect = message.get_rect(center=(COLS * CELL_SIZE // 2, 
                                                ROWS * CELL_SIZE // 2 - 50))
        coins_rect = coins_text.get_rect(center=(COLS * CELL_SIZE // 2, 
                                                 ROWS * CELL_SIZE // 2 + 20))
        
        self.screen.blit(message, message_rect)
        self.screen.blit(coins_text, coins_rect)
        
        # Instructions
        continue_text = self.small_font.render(
            "Appuyez sur ESPACE pour continuer", True, WHITE
        )
        continue_rect = continue_text.get_rect(center=(COLS * CELL_SIZE // 2, 
                                                       ROWS * CELL_SIZE // 2 + 80))
        self.screen.blit(continue_text, continue_rect)