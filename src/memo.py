"""Système de mémo pour marquer les cases."""

import pygame
from typing import Set, Tuple, Optional
from .constants import CELL_SIZE, BLACK, MEMO_BG, MEMO_SYMBOLS, WHITE


class MemoSystem:
    """Gère les notes/mémos sur les cases non révélées."""
    
    def __init__(self, rows: int, cols: int):
        """
        Initialise le système de mémo.
        
        Args:
            rows: Nombre de lignes du plateau
            cols: Nombre de colonnes du plateau
        """
        self.rows = rows
        self.cols = cols
        # Stocke les symboles pour chaque case : {(row, col): set de symboles}
        self.memos = {}
        self.font = pygame.font.Font(None, 24)
    
    def toggle_symbol(self, row: int, col: int, symbol: int) -> None:
        """
        Active/désactive un symbole sur une case.
        
        Args:
            row: Ligne de la case
            col: Colonne de la case
            symbol: Symbole à activer/désactiver (0=Voltorb, 1=x1, 2=x2, 3=x3)
        """
        key = (row, col)
        if key not in self.memos:
            self.memos[key] = set()
        
        if symbol in self.memos[key]:
            self.memos[key].remove(symbol)
        else:
            self.memos[key].add(symbol)
    
    def get_symbols(self, row: int, col: int) -> Set[int]:
        """
        Récupère les symboles d'une case.
        
        Args:
            row: Ligne de la case
            col: Colonne de la case
            
        Returns:
            Ensemble des symboles actifs sur cette case
        """
        return self.memos.get((row, col), set())
    
    def clear_cell(self, row: int, col: int) -> None:
        """
        Efface tous les symboles d'une case.
        
        Args:
            row: Ligne de la case
            col: Colonne de la case
        """
        key = (row, col)
        if key in self.memos:
            del self.memos[key]
    
    def reset(self) -> None:
        """Réinitialise tous les mémos."""
        self.memos.clear()
    
    def draw_memo(self, screen: pygame.Surface, rect: pygame.Rect, 
                  row: int, col: int) -> None:
        """
        Dessine les symboles de mémo sur une case.
        
        Args:
            screen: Surface pygame où dessiner
            rect: Rectangle de la case
            row: Ligne de la case
            col: Colonne de la case
        """
        symbols = self.get_symbols(row, col)
        if not symbols:
            return
        
        # Positions pour 4 symboles max (grille 2x2)
        positions = [
            (rect.x + 15, rect.y + 15),   # Haut gauche
            (rect.x + 55, rect.y + 15),   # Haut droite
            (rect.x + 15, rect.y + 55),   # Bas gauche
            (rect.x + 55, rect.y + 55)    # Bas droite
        ]
        
        symbol_texts = {0: 'V', 1: '1', 2: '2', 3: '3'}
        symbol_colors = {0: (200, 0, 0), 1: (100, 100, 100), 
                        2: (0, 100, 200), 3: (200, 150, 0)}
        
        for idx, symbol in enumerate(sorted(symbols)):
            if idx >= 4:  # Maximum 4 symboles
                break
            
            text = self.font.render(symbol_texts[symbol], True, 
                                   symbol_colors[symbol])
            
            # Fond pour le symbole
            symbol_bg = pygame.Rect(positions[idx][0] - 3, positions[idx][1] - 3, 
                                   20, 20)
            pygame.draw.rect(screen, MEMO_BG, symbol_bg)
            pygame.draw.rect(screen, BLACK, symbol_bg, 1)
            
            screen.blit(text, positions[idx])
    
    def draw_memo_panel(self, screen: pygame.Surface, x: int, y: int, 
                       selected_symbol: Optional[int] = None) -> pygame.Rect:
        """
        Dessine le panneau de sélection des symboles de mémo.
        
        Args:
            screen: Surface pygame où dessiner
            x: Position x du panneau
            y: Position y du panneau
            selected_symbol: Symbole actuellement sélectionné
            
        Returns:
            Rectangle du panneau
        """
        panel_width = 200
        panel_height = 120
        panel_rect = pygame.Rect(x, y, panel_width, panel_height)
        
        pygame.draw.rect(screen, MEMO_BG, panel_rect)
        pygame.draw.rect(screen, BLACK, panel_rect, 2)
        
        # Titre
        title_font = pygame.font.Font(None, 28)
        title = title_font.render("MODE MEMO", True, BLACK)
        screen.blit(title, (x + 45, y + 10))
        
        # Boutons pour chaque symbole
        button_size = 40
        button_y = y + 50
        buttons = []
        
        symbol_data = [
            (0, 'V', (200, 0, 0)),
            (1, '1', (100, 100, 100)),
            (2, '2', (0, 100, 200)),
            (3, '3', (200, 150, 0))
        ]
        
        for i, (symbol, text, color) in enumerate(symbol_data):
            button_x = x + 20 + i * 45
            button_rect = pygame.Rect(button_x, button_y, button_size, button_size)
            
            # Couleur de fond selon si sélectionné
            bg_color = (255, 255, 150) if symbol == selected_symbol else WHITE
            pygame.draw.rect(screen, bg_color, button_rect)
            pygame.draw.rect(screen, BLACK, button_rect, 2)
            
            # Texte du bouton
            btn_text = self.font.render(text, True, color)
            text_rect = btn_text.get_rect(center=button_rect.center)
            screen.blit(btn_text, text_rect)
            
            buttons.append((button_rect, symbol))
        
        return panel_rect
    
    def get_clicked_symbol(self, pos: Tuple[int, int], panel_rect: pygame.Rect) -> Optional[int]:
        """
        Détermine quel symbole a été cliqué dans le panneau.
        
        Args:
            pos: Position du clic (x, y)
            panel_rect: Rectangle du panneau de mémo
            
        Returns:
            Le symbole cliqué ou None
        """
        x, y = pos
        
        if not panel_rect.collidepoint(x, y):
            return None
        
        button_y = panel_rect.y + 50
        button_size = 40
        
        for i in range(4):
            button_x = panel_rect.x + 20 + i * 45
            button_rect = pygame.Rect(button_x, button_y, button_size, button_size)
            
            if button_rect.collidepoint(x, y):
                return i
        
        return None