"""
Calculator Module

A simple calculator class for basic mathematical operations.
This module is designed to be tested comprehensively.
"""

import math
from typing import Union

Number = Union[int, float]


class Calculator:
    """
    A calculator class that performs basic mathematical operations.

    This class provides methods for common arithmetic operations with
    proper error handling for edge cases.
    """

    def add(self, a: Number, b: Number) -> Number:
        """
        Add two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Sum of a and b
        """
        return a + b

    def subtract(self, a: Number, b: Number) -> Number:
        """
        Subtract b from a.

        Args:
            a: Number to subtract from
            b: Number to subtract

        Returns:
            Difference of a and b
        """
        return a - b

    def multiply(self, a: Number, b: Number) -> Number:
        """
        Multiply two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Product of a and b
        """
        return a * b

    def divide(self, a: Number, b: Number) -> float:
        """
        Divide a by b.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            Result of a divided by b

        Raises:
            ValueError: If b is zero (division by zero)
        """
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    def power(self, base: Number, exponent: Number) -> Number:
        """
        Raise base to the power of exponent.

        Args:
            base: The base number
            exponent: The exponent

        Returns:
            base raised to the power of exponent
        """
        return base ** exponent

    def square_root(self, n: Number) -> float:
        """
        Calculate the square root of n.

        Args:
            n: Number to find square root of

        Returns:
            Square root of n

        Raises:
            ValueError: If n is negative
        """
        if n < 0:
            raise ValueError("Cannot calculate square root of negative number")
        return math.sqrt(n)

    def absolute(self, n: Number) -> Number:
        """
        Get the absolute value of n.

        Args:
            n: Input number

        Returns:
            Absolute value of n
        """
        return abs(n)

    def modulo(self, a: Number, b: Number) -> Number:
        """
        Calculate a modulo b.

        Args:
            a: Dividend
            b: Divisor

        Returns:
            Remainder of a divided by b

        Raises:
            ValueError: If b is zero
        """
        if b == 0:
            raise ValueError("Cannot perform modulo with zero divisor")
        return a % b


if __name__ == "__main__":
    # Quick demonstration
    calc = Calculator()

    print("Calculator Demo:")
    print(f"5 + 3 = {calc.add(5, 3)}")
    print(f"5 - 3 = {calc.subtract(5, 3)}")
    print(f"5 * 3 = {calc.multiply(5, 3)}")
    print(f"5 / 3 = {calc.divide(5, 3)}")
    print(f"5 ** 3 = {calc.power(5, 3)}")
    print(f"√25 = {calc.square_root(25)}")
    print(f"|-5| = {calc.absolute(-5)}")
    print(f"17 % 5 = {calc.modulo(17, 5)}")

    # Error cases
    try:
        calc.divide(5, 0)
    except ValueError as e:
        print(f"Error: {e}")

    try:
        calc.square_root(-1)
    except ValueError as e:
        print(f"Error: {e}")
