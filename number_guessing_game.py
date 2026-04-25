"""
Number Guessing Game

A simple interactive game where a player tries to identify a randomly
selected secret number within a specified range (1-100) with limited attempts.
The game provides feedback to help narrow down the possibilities.
"""

import random
from typing import Tuple


# Constants
MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 7


def get_secret_number() -> int:
    """
    Generate a random secret number within the specified range.

    Returns:
        int: A random number between MIN_NUMBER and MAX_NUMBER (inclusive).
    """
    return random.randint(MIN_NUMBER, MAX_NUMBER)


def get_player_guess(attempt: int, max_attempts: int) -> int:
    """
    Prompt the player to enter their guess.

    Args:
        attempt: Current attempt number.
        max_attempts: Total number of allowed attempts.

    Returns:
        int: The player's guess.

    Raises:
        ValueError: If the input is not a valid integer within the range.
    """
    while True:
        try:
            user_input = input(
                f"\n[Attempt {attempt}/{max_attempts}] "
                f"Guess a number between {MIN_NUMBER} and {MAX_NUMBER}: "
            ).strip()

            guess = int(user_input)

            if MIN_NUMBER <= guess <= MAX_NUMBER:
                return guess
            else:
                print(
                    f"Please enter a number between {MIN_NUMBER} and {MAX_NUMBER}."
                )
        except ValueError:
            print("Invalid input! Please enter a valid integer.")


def provide_feedback(guess: int, secret: int) -> str:
    """
    Provide feedback on the guess compared to the secret number.

    Feedback is based on proximity to the secret number:
    - "Correct!": Exact match (distance = 0)
    - "Very Close": Distance 1-2
    - "Close": Distance 3-10
    - "Low": Distance 11-25 and guess is below secret
    - "High": Distance 11-25 and guess is above secret
    - "Too Low": Distance 26+ and guess is below secret
    - "Too High": Distance 26+ and guess is above secret

    Args:
        guess: The player's guess.
        secret: The secret number to guess.

    Returns:
        str: Feedback message based on proximity to the secret number.
    """
    if guess == secret:
        return "Correct!"

    distance = abs(guess - secret)
    is_below = guess < secret

    if distance <= 2:
        return "Very Close"
    elif distance <= 10:
        return "Close"
    elif distance <= 25:
        return "Low" if is_below else "High"
    else:
        return "Too Low" if is_below else "Too High"


def play_game() -> None:
    """
    Main game loop that handles the number guessing game.

    The game continues until the player guesses correctly or runs out of attempts.
    """
    print("=" * 60)
    print("Welcome to the Number Guessing Game!")
    print("=" * 60)
    print(f"I'm thinking of a number between {MIN_NUMBER} and {MAX_NUMBER}.")
    print(f"You have {MAX_ATTEMPTS} attempts to guess it.\n")

    secret_number = get_secret_number()
    attempts = 0

    while attempts < MAX_ATTEMPTS:
        attempts += 1
        guess = get_player_guess(attempts, MAX_ATTEMPTS)

        feedback = provide_feedback(guess, secret_number)

        if feedback == "Correct!":
            print(f"\n🎉 Congratulations! You guessed the number {secret_number}!")
            print(f"You solved it in {attempts} attempt(s)!")
            return

        remaining_attempts = MAX_ATTEMPTS - attempts
        print(f"Your guess is {feedback}!")
        if remaining_attempts > 0:
            print(f"You have {remaining_attempts} attempt(s) remaining.")

    # Game over - player ran out of attempts
    print(f"\n😔 Game Over! The secret number was {secret_number}.")
    print(f"Better luck next time!")


def main() -> None:
    """
    Entry point for the application.

    Handles the main game loop and allows the player to play multiple games.
    """
    while True:
        play_game()

        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if play_again not in ["yes", "y"]:
            print("\nThanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    main()
