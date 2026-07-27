import random

# stored the ASCII art for the hangman graphics in a list, where each index corresponds to the number of attempts left. The first index (0) represents the final state of the hangman when the player has lost, and the last index (6) represents the initial state with no parts of the hangman drawn yet.

HANGMAN_PICS = [
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
      |
      |
      |
      |
=========
"""
]


def play_hangman():
    words = ['python', 'developer', 'algorithm', 'function', 'variable', 'keyboard']
    secret_word = random.choice(words)
    guessed_letters = set()
    attempts_left = 6

    print("Welcome to Python Hangman!")

    while attempts_left > 0:
        # Draw the graphics by using attempts_left as the list index
        print(HANGMAN_PICS[attempts_left])

        display = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "

        print(f"Word: {display}")
        print(f"Attempts left: {attempts_left}")

        if guessed_letters:
            print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")

        if "_" not in display:
            print(f"\n🎉 Congratulations! You guessed the word: {secret_word}")
            return

        guess = input("\nGuess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("\n⚠️ Please enter a single valid letter.")
            continue
        if guess in guessed_letters:
            print("\n⚠️ You already guessed that letter!")
            continue

        guessed_letters.add(guess)
        if guess in secret_word:
            print("\nGood guess!")
        else:
            print("\nOops! That letter is not in the word.")
            attempts_left -= 1

    # Print the final doomed graphic (index 0)
    print(HANGMAN_PICS[0])
    print(f"\nGame Over! The word was: {secret_word}")


if __name__ == "__main__":
    play_hangman()