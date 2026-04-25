"""
Unit tests for the Number Guessing Game

Tests the core game functions to ensure they work correctly.
"""

import unittest
from unittest.mock import patch
from number_guessing_game import (
    get_secret_number,
    provide_feedback,
    MIN_NUMBER,
    MAX_NUMBER,
)


class TestNumberGuessingGame(unittest.TestCase):
    """Test cases for the number guessing game functions."""

    def test_secret_number_in_range(self) -> None:
        """Test that the secret number is within the specified range."""
        for _ in range(100):  # Test multiple times for randomness
            secret = get_secret_number()
            self.assertGreaterEqual(secret, MIN_NUMBER)
            self.assertLessEqual(secret, MAX_NUMBER)

    def test_feedback_correct(self) -> None:
        """Test feedback when guess is correct."""
        feedback = provide_feedback(50, 50)
        self.assertEqual(feedback, "Correct!")

    def test_feedback_very_close(self) -> None:
        """Test feedback when guess is within 1-2 of the secret."""
        feedback = provide_feedback(50, 51)
        self.assertEqual(feedback, "Very Close")
        feedback = provide_feedback(50, 48)
        self.assertEqual(feedback, "Very Close")
        feedback = provide_feedback(50, 52)
        self.assertEqual(feedback, "Very Close")

    def test_feedback_close(self) -> None:
        """Test feedback when guess is within 3-10 of the secret."""
        feedback = provide_feedback(50, 55)
        self.assertEqual(feedback, "Close")
        feedback = provide_feedback(50, 45)
        self.assertEqual(feedback, "Close")
        feedback = provide_feedback(50, 60)
        self.assertEqual(feedback, "Close")

    def test_feedback_low(self) -> None:
        """Test feedback when guess is 11-25 below the secret."""
        feedback = provide_feedback(25, 50)
        self.assertEqual(feedback, "Low")
        feedback = provide_feedback(30, 50)
        self.assertEqual(feedback, "Low")

    def test_feedback_high(self) -> None:
        """Test feedback when guess is 11-25 above the secret."""
        feedback = provide_feedback(75, 50)
        self.assertEqual(feedback, "High")
        feedback = provide_feedback(70, 50)
        self.assertEqual(feedback, "High")

    def test_feedback_too_low(self) -> None:
        """Test feedback when guess is 26+ below the secret."""
        feedback = provide_feedback(10, 50)
        self.assertEqual(feedback, "Too Low")
        feedback = provide_feedback(1, 100)
        self.assertEqual(feedback, "Too Low")

    def test_feedback_too_high(self) -> None:
        """Test feedback when guess is 26+ above the secret."""
        feedback = provide_feedback(90, 50)
        self.assertEqual(feedback, "Too High")
        feedback = provide_feedback(100, 1)
        self.assertEqual(feedback, "Too High")

    def test_feedback_boundaries(self) -> None:
        """Test feedback at the exact boundaries between proximity levels."""
        # Boundary between Very Close and Close (distance 2 vs 3)
        feedback = provide_feedback(50, 52)
        self.assertEqual(feedback, "Very Close")
        feedback = provide_feedback(50, 53)
        self.assertEqual(feedback, "Close")

        # Boundary between Close and Low (distance 10 vs 11)
        feedback = provide_feedback(40, 50)
        self.assertEqual(feedback, "Close")
        feedback = provide_feedback(39, 50)
        self.assertEqual(feedback, "Low")

        # Boundary between Low and Too Low (distance 25 vs 26)
        feedback = provide_feedback(25, 50)
        self.assertEqual(feedback, "Low")
        feedback = provide_feedback(24, 50)
        self.assertEqual(feedback, "Too Low")


if __name__ == "__main__":
    unittest.main()
