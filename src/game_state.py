"""Gestion de l'état du jeu."""

from typing import List, Tuple, Set
import numpy as np
from .constants import ROWS, COLS, MODE_NORMAL, MODE_MEMO, MAX_COINS
from .memo import MemoSystem


class GameState:
    """Représente l'état complet d'une partie de Voltorb Flip."""
    
    def __init__(self):
        """Initialise l'état du jeu."""
        self.level = 1
        self.total_coins = 0
        self.voltorb_board = None
        self.revealed = [[False for _ in range(COLS)] for _ in range(ROWS)]
        self.discovered_cells: Set[Tuple[int, int]] = set()
        self.running_count = 1
        self.game_mode = MODE_NORMAL
        self.memo_system = MemoSystem(ROWS, COLS)
        self.selected_memo_symbol = None
        self.consecutive_wins = 0
        self.cards_flipped_this_round = 0
        
    def reset_board(self, voltorb_board: np.ndarray) -> None:
        """
        Réinitialise le plateau pour une nouvelle partie.
        
        Args:
            voltorb_board: Nouveau plateau de jeu
        """
        self.voltorb_board = voltorb_board
        self.revealed = [[False for _ in range(COLS)] for _ in range(ROWS)]
        self.discovered_cells.clear()
        self.running_count = 1
        self.memo_system.reset()
        self.cards_flipped_this_round = 0
    
    def reveal_cell(self, row: int, col: int) -> bool:
        """
        Révèle une case du plateau.
        
        Args:
            row: Ligne de la case
            col: Colonne de la case
            
        Returns:
            True si la case a été révélée, False sinon
        """
        if (row, col) in self.discovered_cells:
            return False
        
        if row > 0 and col > 0 and row < ROWS and col < COLS:
            self.revealed[row][col] = True
            cell_value = self.voltorb_board[row-1, col-1]
            self.running_count *= cell_value
            self.discovered_cells.add((row, col))
            self.memo_system.clear_cell(row, col)
            
            # Compte les cartes multiplicatrices retournées
            if cell_value > 0:
                self.cards_flipped_this_round += 1
            
            return True
        return False
    
    def toggle_game_mode(self) -> None:
        """Bascule entre mode normal et mode mémo."""
        if self.game_mode == MODE_NORMAL:
            self.game_mode = MODE_MEMO
            self.selected_memo_symbol = 0  # Voltorb par défaut
        else:
            self.game_mode = MODE_NORMAL
            self.selected_memo_symbol = None
    
    def add_memo(self, row: int, col: int) -> None:
        """
        Ajoute un symbole de mémo sur une case.
        
        Args:
            row: Ligne de la case
            col: Colonne de la case
        """
        if self.game_mode == MODE_MEMO and self.selected_memo_symbol is not None:
            if (row, col) not in self.discovered_cells:
                if row > 0 and col > 0 and row < ROWS and col < COLS:
                    self.memo_system.toggle_symbol(row, col, self.selected_memo_symbol)
    
    def check_win_condition(self, target_coins: int) -> str:
        """
        Vérifie si la partie est gagnée ou perdue.
        
        Args:
            target_coins: Nombre de coins cible pour gagner
            
        Returns:
            'win', 'lose', ou 'continue'
        """
        if self.running_count == target_coins:
            return 'win'
        elif self.running_count == 0:
            return 'lose'
        return 'continue'
    
    def handle_win(self) -> None:
        """Gère une victoire."""
        self.total_coins += self.running_count
        self.consecutive_wins += 1
        
        # Vérification pour atteindre le niveau 8
        if (self.consecutive_wins >= 5 and 
            self.cards_flipped_this_round >= 8 and 
            self.level == 7):
            self.level = 8
        else:
            self.level = min(self.level + 1, 8)
        
        # Vérification du plafond de coins
        if self.total_coins >= MAX_COINS:
            self.total_coins = MAX_COINS
    
    def handle_loss(self) -> None:
        """Gère une défaite."""
        # Régression de niveau selon le nombre de cartes retournées
        self.level = max(1, min(self.level, self.cards_flipped_this_round))
        self.consecutive_wins = 0
    
    def quit_round(self) -> None:
        """Le joueur quitte la partie en cours."""
        self.total_coins += self.running_count
        # Régression de niveau (compte comme une perte)
        self.level = max(1, min(self.level, self.cards_flipped_this_round))
        self.consecutive_wins = 0
        
        if self.total_coins >= MAX_COINS:
            self.total_coins = MAX_COINS
    
    def is_cell_revealed(self, row: int, col: int) -> bool:
        """
        Vérifie si une case est révélée.
        
        Args:
            row: Ligne de la case
            col: Colonne de la case
            
        Returns:
            True si la case est révélée
        """
        return (row, col) in self.discovered_cells