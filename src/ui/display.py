# src/ui/display.py
# Simple terminal display for slot machine

import time
from src.config import ROWS, COLS

# ----- Display the game header in terminal -----
def display_header():
    """
    Display the welcome header for the slot machine.
    Shows available symbols and a decorative separator.
    """
    print("\n" + "="*20 + " SLOT MACHINE " + "="*20)
    print("Welcome to Slots 🎰")
    print("Symbols: 🍒 🍉 🍋 🔔 ⭐")
    print("="*54)


# ----- Show player's current balance -----
def display_balance(balance):
    """
    Print the current balance to the terminal.
    Helps the player track funds before spinning.
    """
    print(f"\nCurrent balance: ${balance}")


# ----- Display the slot machine grid -----
def display_grid(grid):
    """
    Print the current state of the slot grid.
    Shows rows and columns with symbols.
    """
    print("\n-------------")
    for row in grid:
        print(" | ".join(row))
        print("-------------")
    print()


# ----- Show winning lines and payout -----
def display_win(payout, winning_lines):
    """
    Print winning message and details of winning lines.
    Highlights each winning line and total payout.
    """
    print("You won! 🤑")
    for line in winning_lines:
        print(line)
    print(f"Total win: ${payout}")


# ----- Display loss message -----
def display_loss():
    """
    Print a message when no winning lines occur.
    Lets the player know this round resulted in no win.
    """
    print("No winning lines this round 💀")


# ----- Display game over message -----
def display_game_over(balance):
    """
    Print the game over message with final balance.
    Adds decorative separators for clarity.
    """
    print("-"*50)
    print(f"🎰 Game over! Final balance: ${balance}")
    print("-"*50 + "\n")


# ----- Animate spinning of the slot machine -----
def animate_spin(grid):
    """
    Animate the slot machine spin column by column.
    Updates grid progressively to simulate motion.
    """
    display = [[" "]*COLS for _ in range(ROWS)]
    print("\n-------------")
    for col in range(COLS):
        for row in range(ROWS):
            display[row][col] = grid[row][col]
        for r in display:
            print(" | ".join(r))
        print("-------------\n")
        time.sleep(0.5)
