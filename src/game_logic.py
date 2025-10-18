# src/game_logic.py

import random
from src.config import SYMBOLS, ROWS, COLS

# ======= Slot machine core logic =======
class SlotMachine:
    """
    Handles slot machine operations and rules.
    Spins the grid and calculates winnings.
    Encapsulates the game's core logic.
    """
    def __init__(self):
        """
        Initialize SlotMachine with configuration values.
        Sets rows, columns, and available symbols.
        Prepares object for spinning and checking wins.
        """
        self.rows = ROWS
        self.cols = COLS
        self.symbols = list(SYMBOLS.keys())
    
    
    # ----- Spin the slot grid -----
    def spin_grid(self):
        """
        Generate a random grid for the slot machine.
        Returns a list of lists representing rows and columns.
        Each cell contains a random symbol from available symbols.
        """
        return [[random.choice(self.symbols) for _ in range(self.cols)] for _ in range(self.rows)]
    

    # ----- Check for winning lines -----
    def check_wins(self, grid, bet):
        """
        Evaluate the grid for any horizontal, vertical, or diagonal wins.
        Calculates total payout based on matching symbols.
        Returns total payout and a list of winning line descriptions.
        """
        total_payout = 0
        winning_lines = []

        # Horizontal
        for i, row in enumerate(grid):
            if row[0] == row[1] == row[2]:
                symbol = row[0]
                payout = bet * SYMBOLS[symbol]
                total_payout += payout
                winning_lines.append(f"Row {i+1} ({symbol}) -> +${payout}")

        # Vertical
        for col in range(self.cols):
            if grid[0][col] == grid[1][col] == grid[2][col]:
                symbol = grid[0][col]
                payout = bet * SYMBOLS[symbol]
                total_payout += payout
                winning_lines.append(f"Column {col+1} ({symbol}) -> +${payout}")

        # Diagonals
        if grid[0][0] == grid[1][1] == grid[2][2]:
            symbol = grid[0][0]
            payout = bet * SYMBOLS[symbol]
            total_payout += payout
            winning_lines.append(f"Diagonal ↘ ({symbol}) -> +${payout}")

        if grid[0][2] == grid[1][1] == grid[2][0]:
            symbol = grid[0][2]
            payout = bet * SYMBOLS[symbol]
            total_payout += payout
            winning_lines.append(f"Diagonal ↙ ({symbol}) -> +${payout}")

        return total_payout, winning_lines
