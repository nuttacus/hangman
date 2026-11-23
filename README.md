# Hangman (Terminal Edition)

The classic word-guessing game in Python, played in the terminal with ASCII art.

```
     +---+
     |   |
     O   |
    /|\  |
    /    |
         |
   =========
```

## How to play

The program picks a random word from a list. Guess one letter at a time. You have 6 wrong guesses before the hangman is complete. Guess every letter and you win. You can play again at the end of each round.

## Features

- Seven ASCII stages that update with each wrong guess.
- Input validation: exactly one character, letters only, and no repeated guesses.
- A masked word (`_ y _ h _ n`), the letters guessed so far, and the lives left, shown after every turn.
- Replay prompt at the end of each round.

## Run it

```
python hangman.py
```

Needs Python 3.8 or newer. No packages to install.

## What I learned

Using sets to track guesses, splitting a game into functions (`choose_word`, `get_valid_guess`, `display_state`, `play_round`), and validating user input in a loop.

## Next steps

- Load the word list from a file and add difficulty levels.
- Add tests for the input validation.

Built by Chloe.
