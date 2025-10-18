# src/input_handlers.py

# ======= Handles player input for the slot machine =======
class InputHandler:
    def __init__(self):
        pass


    # ----- Prompt user for a valid bet -----
    def get_valid_bet(self, balance):
        """
        Prompt the player to enter a valid bet amount.
        Ensures input is a positive number within balance.
        """
        while True:
            bet = input("Place your bet amount: ")
            if not bet.isdigit():
                print("Enter a number\n")
                continue
            bet = int(bet)
            if bet > balance:
                print("Insufficient funds\n")
                continue
            if bet <= 0:
                print("Bet must be greater than 0\n")
                continue
            return bet


    # ----- Ask player if they want to continue -----
    def ask_play_again(self):
        """
        Prompt the player to continue or quit the game.
        Accepts only 'Y' or 'N' (case-insensitive).
        """
        while True:
            choice = input("Do you want to spin again? (Y/N): ").strip().upper()
            if choice in ['Y','N']:
                return choice
            print("Enter Y or N only.\n")
