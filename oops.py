
import random


class Hangman:

    def __init__(self):
        # List of words
        words = [
            "CASA",
            "CARRO",
            "MONO",
            "PYTHON",
            "DJANGO",
            "LOGIC",
            "UNITTESTING"
        ]

        # Select a random word
        self.word_to_guess = random.choice(words)

        # Initialize game attributes
        self.failed_attempts = 0
        self.max_attempts = 6

        # Create progress list
        self.game_progress = ["_"] * len(self.word_to_guess)

        # Store already guessed letters
        self.guessed_letters = []

    # Find indexes of a letter in the word
    def find_indexes(self, letter):
        indexes = []

        for i in range(len(self.word_to_guess)):
            if self.word_to_guess[i] == letter:
                indexes.append(i)

        return indexes

    # Check whether input is invalid
    def is_invalid_letter(self, input):
        return len(input) != 1 or not input.isalpha()

    # Display hangman drawing
    def print_game_status(self):

        stages = [
            """
             -----
             |   |
                 |
                 |
                 |
            =========
            """,
            """
             -----
             |   |
             O   |
                 |
                 |
            =========
            """,
            """
             -----
             |   |
             O   |
             |   |
                 |
            =========
            """,
            """
             -----
             |   |
             O   |
            /|   |
                 |
            =========
            """,
            """
             -----
             |   |
             O   |
            /|\\  |
                 |
            =========
            """,
            """
             -----
             |   |
             O   |
            /|\\  |
            /    |
            =========
            """,
            """
             -----
             |   |
             O   |
            /|\\  |
            / \\  |
            =========
            """
        ]

        print(stages[self.failed_attempts])

        print("Word:", " ".join(self.game_progress))

        print("Attempts left:",
              self.max_attempts - self.failed_attempts)

        print("Guessed letters:", self.guessed_letters)

    # Update correctly guessed letters
    def update_progress(self, letter, indexes):

        for index in indexes:
            self.game_progress[index] = letter

    # Get input from user
    def get_user_input(self):

        letter = input("Please type a letter: ").upper()

        return letter

    # Main game function
    def play(self):

        print("================================")
        print("       WELCOME TO HANGMAN")
        print("================================")

        while self.failed_attempts < self.max_attempts:

            self.print_game_status()

            letter = self.get_user_input()

            # Validate input
            if self.is_invalid_letter(letter):
                print("Invalid input! Please enter one letter.")
                continue

            # Check repeated letters
            if letter in self.guessed_letters:
                print("You already guessed that letter!")
                continue

            self.guessed_letters.append(letter)

            # Find letter positions
            indexes = self.find_indexes(letter)

            if indexes:
                print("Correct guess!")
                self.update_progress(letter, indexes)

            else:
                print("Wrong guess!")
                self.failed_attempts += 1

            # Check winning condition
            if "_" not in self.game_progress:
                self.print_game_status()
                print("Congratulations! You guessed the word!")
                print("You Win!")
                return

        # Losing condition
        self.print_game_status()

        print("\nGame Over!")
        print("The correct word was:", self.word_to_guess)


# Create object and start game
game = Hangman()
game.play()
