# cli.py

import time
from src.config import START_BALANCE
from src.game_logic import SlotMachine
from src.input_handlers import InputHandler
from src.ui.fancy_ui import ConsoleManager, GridDisplay, GameMessages


# ======= Main game loop runner =======
def run_slot_machine():
    """
    Initialize and run the slot machine game loop.
    Handles balance, spins, and user interaction.
    Orchestrates console display, input, and game logic.
    """

    # ----- Initialize objects -----
    console_mgr = ConsoleManager()
    grid_display = GridDisplay(console_mgr)
    messages = GameMessages(console_mgr)
    input_handler = InputHandler()
    slot_machine = SlotMachine()

    messages.display_header()

    while True:
        balance = START_BALANCE if 'balance' not in locals() else balance

        if balance <= 0:
            break

        messages.display_balance(balance)
        bet = input_handler.get_valid_bet(balance)
        balance -= bet

        console_mgr.print_msg("Spinning...\n")
        time.sleep(1)

        # Spin and animate the grid
        grid = slot_machine.spin_grid()
        grid_display.animate_spin(grid)

        # Check wins and update balance
        payout, wins = slot_machine.check_wins(grid, bet)
        if payout > 0:
            messages.display_win(payout, wins)
        else:
            messages.display_loss()
        balance += payout

        # Ask player to continue or exit
        if input_handler.ask_play_again() == 'N':
            break

    messages.display_game_over(balance)
