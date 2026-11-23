"""Hangman Game"""

import random  # random.choice() will select a random word each round

WORDS = [
    "python",
    "challenge",
    "programming",
    "developer",
    "function",
    "variable",
    "iteration",
    "condition",
    "algorithm"
    "ASCII"
]

# ASCII art for hangman states (0 to 6 wrong guesses)
HANGMAN_PICS = [
    r"""
     +---+
     |   |
         |
         |
         |
         |
   =========""",
    r"""
     +---+
     |   |
     O   |   <-- Head
         |
         |
         |
   =========""",
    r"""
     +---+
     |   |
     O   |
     |   |   <-- Body
         |
         |
   =========""",
    r"""
     +---+
     |   |
     O   |
    /|   |   <-- One arm + body
         |
         |
   =========""",
    r"""
     +---+
     |   |
     O   |
    /|\  |   <-- Both arms + body
         |
         |
   =========""",
    r"""
     +---+
     |   |
     O   |
    /|\  |
    /    |   <-- One leg
         |
   =========""",
    r"""
     +---+
     |   |
     O   |
    /|\  |
    / \  |   <-- Both legs
         |
   =========""",
]


def choose_word():
    """Pick a secret word at random for the round."""
    return random.choice(WORDS)


def display_state(answer, guessed_letters, lives_left):
    """
    shows the current state of the game:
    - the art based on wrong guesses left
    - the word with spaces concealed/revealed
    - letters guessed so far
    """

    # Reveal letters that have been guessed, underscore for others
    hidden = " ".join(
        [ch if ch in guessed_letters else "_" for ch in answer])

    # Number of wrong guesses taken = total lives (6) - lives left
    wrong_letter = 6 - lives_left

    print(HANGMAN_PICS[wrong_letter])  # visual state of the hangman
    print(f"\nWord:   {hidden}")

    print(f"Guessed: {' '.join(sorted(guessed_letters))
                      if guessed_letters else '(none)'}"
          )  # line split for avoiding errors
    print(f"Lives left: {lives_left}\n")


def get_valid_guess(guessed_letters):
    """
    Prompt the user for a letter guess until they provide a valid one:
      - single character input
      - alphabetic character
      - not a number
      - not guessed before
    Returns the lowercase letter to avoid errors if user inputs uppercase.
    """
    while True:
        guess = input("Enter a letter: ").strip().lower()

        if len(guess) != 1:
            print("Please enter exactly one letter.\n")
            continue
        if not guess.isalpha():
            print("Please enter a valid alphabetic letter (a-z).\n")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter. Try a different one.\n")
            continue

        return guess


def play_round():
    """Play a single round of Hangman with 6 lives."""
    answer = choose_word()
    guessed_letters = set()      # Track all letters guessed (correct + wrong)
    correct_letters = set()      # Track only correct letters (check win)
    lives_left = 6       # Start with 6 guesses

    # Win condition: all unique letters guessed
    unique_letters = set(answer)

    print("\n=== HANGMAN — Terminal Edition ===")
    display_state(answer, guessed_letters, lives_left)

#  main game loop
    while True:
        guess = get_valid_guess(guessed_letters)
        # Record the guess so we can prevent repeats
        guessed_letters.add(guess)

        if guess in unique_letters:
            # correct guess
            correct_letters.add(guess)
            print(f"Good guess! '{guess}' is in the word.\n")
        else:
            # lost life due to wrong guess
            lives_left -= 1
            print(f"Sorry, '{guess}' is not in the word.\n")

        # shows updated state after each guess
        display_state(answer, guessed_letters, lives_left)

        # conditions to end the round
        if correct_letters == unique_letters:
            print("🎉 You Win! You guessed the word correctly!")
            print(f"The word was: {answer}\n")
            break

        if lives_left == 0:
            print("💀 Game Over! You ran out of lives.")
            print(f"The word was: {answer}\n")
            break


def main():
    """Run the Hangman game; offer replay in the terminal."""
    while True:
        play_round()
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing Hangman! Goodbye.")
            break


if __name__ == "__main__":
    main()
