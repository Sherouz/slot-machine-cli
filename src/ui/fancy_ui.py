# src/ui/fancy_ui.py

import time
from rich.console import Console
from rich.table import Table
from rich.live import Live
from src.config import ROWS, COLS, SYMBOLS

   
# ======= Console Manager =======
class ConsoleManager:
    def __init__(self):
        """
        Initialize the ConsoleManager.
        Sets up a Rich Console instance for printing messages and tables.
        """
        self.console = Console()


    # ----- Print a styled message to the console -----
    def print_msg(self, msg, style=""):
        """
        Print a styled message to the console.
        Accepts a text message and optional Rich style.
        """
        self.console.print(msg, style=style)


    # ----- Print a table object to the console -----
    def print_table(self, table):
        """
        Print a Rich Table to the console.
        Handles rendering of table objects for the UI.
        """
        self.console.print(table)

 
# ======= Grid Display =======
class GridDisplay:
    def __init__(self, console_mgr: ConsoleManager):
        """
        Initialize GridDisplay with a ConsoleManager.
        Responsible for displaying the slot grid and animations.
        """
        self.console_mgr = console_mgr


    # ----- Display the slot machine grid -----
    def show_grid(self, grid, winning_lines=None):
        """
        Display the slot machine grid in the console.
        Highlights any winning lines if provided.
        """
        table = Table(show_header=False, box=None)
        for _ in range(COLS):
            table.add_column(justify="center")
        for r in range(ROWS):
            row_data = []
            for c in range(COLS):
                symbol = grid[r][c]
                highlight = False
                if winning_lines:
                    for line in winning_lines:
                        if f"Row {r+1}" in line or f"Column {c+1}" in line or "Diagonal" in line:
                            highlight = True
                            break
                row_data.append(f"[bold green]{symbol}[/bold green]" if highlight else symbol)
            table.add_row(*row_data)
        self.console_mgr.print_table(table)

    
    # ----- Animate the slot machine spin -----
    def animate_spin(self, final_grid):
        """
        Animate the slot machine spinning effect.
        Updates the grid step-by-step to simulate motion.
        """
        symbols = list(SYMBOLS.keys())
        display = [[symbols[0] for _ in range(COLS)] for _ in range(ROWS)]

        with Live(console=self.console_mgr.console, refresh_per_second=10) as live:
            for step in range(8):
                for r in range(ROWS):
                    for c in range(COLS):
                        display[r][c] = final_grid[r][c] if step > c*2 else symbols[c % len(symbols)]
                table = Table(show_header=False, box=None)
                for _ in range(COLS):
                    table.add_column(justify="center")
                for r in range(ROWS):
                    table.add_row(*display[r])
                live.update(table)
                time.sleep(0.15)


# ======= Game Messages =======
class GameMessages:
    def __init__(self, console_mgr: ConsoleManager):
        """
        Initialize GameMessages with a ConsoleManager.
        Handles all game-related messages like wins, losses, and balance.
        """
        self.console_mgr = console_mgr


    # ----- Display the game header -----
    def display_header(self):
        """
        Display the game header and symbol information.
        Prints the welcome message and the list of available symbols.
        """
        self.console_mgr.print_msg("\n" + "="*10 + " SLOT MACHINE " + "="*10, style="bold yellow")
        self.console_mgr.print_msg("Welcome to Slots 🎰", style="bold magenta")
        self.console_mgr.print_msg("Symbols: 🍒 🍋 🍉 🔔 ⭐ 7️⃣  💎", style="bold cyan")


    # ----- Show player's current balance -----
    def display_balance(self, balance):
        """
        Show the player's current balance in the console.
        Prints the balance in green for emphasis.
        """
        self.console_mgr.print_msg(f"\nCurrent balance: ${balance}", style="bold green")


    # ----- Display win message -----
    def display_win(self, payout, winning_lines):
        """
        Display win message and details of winning lines.
        Highlights winning lines and shows total payout.
        """
        self.console_mgr.print_msg("You won! 🤑", style="bold green")
        for line in winning_lines:
            self.console_mgr.print_msg(line, style="bold yellow")
        self.console_mgr.print_msg(f"Total win: ${payout}", style="bold cyan")


    # ----- Display loss message -----
    def display_loss(self):
        """
        Display a message when no winning lines occur.
        Clearly informs the player that this round had no wins.
        """
        self.console_mgr.print_msg("No winning lines this round 💀", style="bold red")


    # ----- Display game over message -----
    def display_game_over(self, balance):
        """
        Display game over message with final balance.
        Prints a decorative separator before and after the message.
        """
        self.console_mgr.print_msg("-"*50, style="bold magenta")
        self.console_mgr.print_msg(f"🎰 Game over! Final balance: ${balance}", style="bold green")
        self.console_mgr.print_msg("-"*50 + "\n", style="bold magenta")
