# Number Guessing Game

A simple, interactive number guessing game built with Python following standard coding practices.

## Game Overview

The player tries to identify a randomly selected secret number within a range (1-100) with a maximum of 7 attempts. The game provides feedback ("too high" or "too low") to help narrow down the possibilities.

## Features

- ✅ Random number generation
- ✅ Input validation and error handling
- ✅ Attempt counter with feedback
- ✅ Play again functionality
- ✅ User-friendly interface with emoji feedback
- ✅ Well-documented code with docstrings
- ✅ Type hints for better code clarity
- ✅ Unit tests included

## Requirements

- Python 3.6 or higher

## How to Run

### Play the Game

```bash
python number_guessing_game.py
```

### Run Tests

```bash
python -m unittest test_number_guessing_game.py -v
```

Or simply:

```bash
python test_number_guessing_game.py
```

## Code Structure

### Main Files

- **number_guessing_game.py**: Main game file with all game logic
- **test_number_guessing_game.py**: Unit tests for game functions

### Key Functions

- `get_secret_number()`: Generates a random number between 1-100
- `get_player_guess()`: Handles player input with validation
- `provide_feedback()`: Compares guess against secret number
- `play_game()`: Main game loop
- `main()`: Entry point with replay functionality

## Standard Coding Practices Implemented

1. **PEP 8 Compliance**: Follows Python style guidelines
2. **Docstrings**: Comprehensive documentation for all functions
3. **Type Hints**: Clear parameter and return type annotations
4. **Constants**: Magic numbers defined as named constants
5. **Error Handling**: Input validation with try-except blocks
6. **Main Guard**: Proper `if __name__ == "__main__"` pattern
7. **DRY Principle**: Reusable functions to avoid code duplication
8. **Separation of Concerns**: Distinct functions for different tasks
9. **Unit Tests**: Comprehensive test coverage for core functions
10. **Comments**: Clear explanations where needed

## Game Difficulty

- **Number Range**: 1-100 (100 possibilities)
- **Attempts**: 7 attempts (optimal: ~6-7 with binary search strategy)

## Example Gameplay

```
============================================================
Welcome to the Number Guessing Game!
============================================================
I'm thinking of a number between 1 and 100.
You have 7 attempts to guess it.

[Attempt 1/7] Guess a number between 1 and 100: 50
Your guess is too low!
You have 6 attempt(s) remaining.

[Attempt 2/7] Guess a number between 1 and 100: 75
Your guess is too high!
You have 5 attempt(s) remaining.

[Attempt 3/7] Guess a number between 1 and 100: 62
Your guess is too low!
You have 4 attempt(s) remaining.

[Attempt 4/7] Guess a number between 1 and 100: 68
Your guess is too high!
You have 3 attempt(s) remaining.

[Attempt 5/7] Guess a number between 1 and 100: 65
🎉 Congratulations! You guessed the number 65!
You solved it in 5 attempt(s)!

Do you want to play again? (yes/no): no

Thanks for playing! Goodbye!
```

## License

Free to use and modify.
