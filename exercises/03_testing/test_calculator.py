"""
Comprehensive test suite for the Calculator class.

This test suite demonstrates best practices for testing including:
- Fixtures for setup
- Parametrized tests for multiple inputs
- Testing normal cases, edge cases, and error conditions
- Descriptive test names and documentation
"""

import pytest
import math
from calculator import Calculator


class TestCalculator:
    """Test suite for Calculator class."""

    @pytest.fixture
    def calculator(self):
        """Fixture to create a fresh calculator instance for each test."""
        return Calculator()

    # ========================================================================
    # Addition Tests
    # ========================================================================

    def test_add_positive_numbers(self, calculator):
        """Test addition of two positive integers."""
        assert calculator.add(2, 3) == 5

    def test_add_negative_numbers(self, calculator):
        """Test addition of two negative integers."""
        assert calculator.add(-2, -3) == -5

    def test_add_mixed_signs(self, calculator):
        """Test addition of positive and negative numbers."""
        assert calculator.add(5, -3) == 2
        assert calculator.add(-5, 3) == -2

    def test_add_with_zero(self, calculator):
        """Test addition with zero (identity property)."""
        assert calculator.add(5, 0) == 5
        assert calculator.add(0, 5) == 5
        assert calculator.add(0, 0) == 0

    def test_add_floats(self, calculator):
        """Test addition with floating-point numbers."""
        assert calculator.add(2.5, 3.7) == pytest.approx(6.2)

    @pytest.mark.parametrize("a,b,expected", [
        (1, 1, 2),
        (10, 20, 30),
        (-5, 5, 0),
        (0.1, 0.2, 0.3),
        (100, -50, 50),
    ])
    def test_add_parametrized(self, calculator, a, b, expected):
        """Test addition with various input combinations using parametrization."""
        assert calculator.add(a, b) == pytest.approx(expected)

    # ========================================================================
    # Subtraction Tests
    # ========================================================================

    def test_subtract_positive_numbers(self, calculator):
        """Test subtraction of two positive integers."""
        assert calculator.subtract(5, 3) == 2

    def test_subtract_negative_result(self, calculator):
        """Test subtraction resulting in negative number."""
        assert calculator.subtract(3, 5) == -2

    def test_subtract_negative_numbers(self, calculator):
        """Test subtraction with negative numbers."""
        assert calculator.subtract(-5, -3) == -2
        assert calculator.subtract(-3, -5) == 2

    def test_subtract_with_zero(self, calculator):
        """Test subtraction with zero."""
        assert calculator.subtract(5, 0) == 5
        assert calculator.subtract(0, 5) == -5

    @pytest.mark.parametrize("a,b,expected", [
        (10, 5, 5),
        (5, 10, -5),
        (0, 0, 0),
        (2.5, 1.3, 1.2),
        (-10, -5, -5),
    ])
    def test_subtract_parametrized(self, calculator, a, b, expected):
        """Test subtraction with various input combinations."""
        assert calculator.subtract(a, b) == pytest.approx(expected)

    # ========================================================================
    # Multiplication Tests
    # ========================================================================

    def test_multiply_positive_numbers(self, calculator):
        """Test multiplication of two positive integers."""
        assert calculator.multiply(3, 4) == 12

    def test_multiply_with_zero(self, calculator):
        """Test multiplication with zero."""
        assert calculator.multiply(5, 0) == 0
        assert calculator.multiply(0, 5) == 0

    def test_multiply_negative_numbers(self, calculator):
        """Test multiplication with negative numbers."""
        assert calculator.multiply(-3, 4) == -12
        assert calculator.multiply(-3, -4) == 12

    def test_multiply_floats(self, calculator):
        """Test multiplication with floating-point numbers."""
        assert calculator.multiply(2.5, 4) == 10.0

    @pytest.mark.parametrize("a,b,expected", [
        (2, 3, 6),
        (-2, 3, -6),
        (-2, -3, 6),
        (0, 100, 0),
        (1.5, 2, 3.0),
    ])
    def test_multiply_parametrized(self, calculator, a, b, expected):
        """Test multiplication with various input combinations."""
        assert calculator.multiply(a, b) == pytest.approx(expected)

    # ========================================================================
    # Division Tests
    # ========================================================================

    def test_divide_positive_numbers(self, calculator):
        """Test division of two positive integers."""
        assert calculator.divide(10, 2) == 5.0

    def test_divide_with_remainder(self, calculator):
        """Test division resulting in floating-point."""
        assert calculator.divide(10, 3) == pytest.approx(3.333333, rel=1e-5)

    def test_divide_negative_numbers(self, calculator):
        """Test division with negative numbers."""
        assert calculator.divide(-10, 2) == -5.0
        assert calculator.divide(-10, -2) == 5.0

    def test_divide_by_zero_raises_error(self, calculator):
        """Test that division by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calculator.divide(5, 0)

    def test_divide_zero_by_number(self, calculator):
        """Test division of zero by a number."""
        assert calculator.divide(0, 5) == 0.0

    @pytest.mark.parametrize("a,b,expected", [
        (10, 2, 5.0),
        (10, 5, 2.0),
        (7, 2, 3.5),
        (-10, 2, -5.0),
        (-10, -2, 5.0),
    ])
    def test_divide_parametrized(self, calculator, a, b, expected):
        """Test division with various input combinations."""
        assert calculator.divide(a, b) == pytest.approx(expected)

    # ========================================================================
    # Power Tests
    # ========================================================================

    def test_power_positive_exponent(self, calculator):
        """Test raising to positive power."""
        assert calculator.power(2, 3) == 8
        assert calculator.power(5, 2) == 25

    def test_power_zero_exponent(self, calculator):
        """Test raising to power of zero."""
        assert calculator.power(5, 0) == 1
        assert calculator.power(0, 0) == 1

    def test_power_negative_exponent(self, calculator):
        """Test raising to negative power."""
        assert calculator.power(2, -2) == 0.25
        assert calculator.power(10, -1) == 0.1

    def test_power_fractional_exponent(self, calculator):
        """Test raising to fractional power (roots)."""
        assert calculator.power(9, 0.5) == pytest.approx(3.0)
        assert calculator.power(8, 1/3) == pytest.approx(2.0)

    @pytest.mark.parametrize("base,exponent,expected", [
        (2, 3, 8),
        (3, 2, 9),
        (5, 0, 1),
        (2, -1, 0.5),
        (10, 2, 100),
    ])
    def test_power_parametrized(self, calculator, base, exponent, expected):
        """Test power with various input combinations."""
        assert calculator.power(base, exponent) == pytest.approx(expected)

    # ========================================================================
    # Square Root Tests
    # ========================================================================

    def test_square_root_perfect_square(self, calculator):
        """Test square root of perfect squares."""
        assert calculator.square_root(4) == 2.0
        assert calculator.square_root(9) == 3.0
        assert calculator.square_root(25) == 5.0

    def test_square_root_non_perfect_square(self, calculator):
        """Test square root of non-perfect squares."""
        assert calculator.square_root(2) == pytest.approx(math.sqrt(2))
        assert calculator.square_root(10) == pytest.approx(math.sqrt(10))

    def test_square_root_zero(self, calculator):
        """Test square root of zero."""
        assert calculator.square_root(0) == 0.0

    def test_square_root_negative_raises_error(self, calculator):
        """Test that square root of negative number raises ValueError."""
        with pytest.raises(ValueError, match="Cannot calculate square root of negative number"):
            calculator.square_root(-1)

    def test_square_root_large_number(self, calculator):
        """Test square root of large numbers."""
        assert calculator.square_root(1000000) == 1000.0

    @pytest.mark.parametrize("n,expected", [
        (0, 0),
        (1, 1),
        (4, 2),
        (9, 3),
        (16, 4),
        (100, 10),
    ])
    def test_square_root_parametrized(self, calculator, n, expected):
        """Test square root with various inputs."""
        assert calculator.square_root(n) == pytest.approx(expected)

    # ========================================================================
    # Absolute Value Tests
    # ========================================================================

    def test_absolute_positive_number(self, calculator):
        """Test absolute value of positive number."""
        assert calculator.absolute(5) == 5

    def test_absolute_negative_number(self, calculator):
        """Test absolute value of negative number."""
        assert calculator.absolute(-5) == 5

    def test_absolute_zero(self, calculator):
        """Test absolute value of zero."""
        assert calculator.absolute(0) == 0

    @pytest.mark.parametrize("n,expected", [
        (5, 5),
        (-5, 5),
        (0, 0),
        (3.14, 3.14),
        (-3.14, 3.14),
    ])
    def test_absolute_parametrized(self, calculator, n, expected):
        """Test absolute value with various inputs."""
        assert calculator.absolute(n) == pytest.approx(expected)

    # ========================================================================
    # Modulo Tests
    # ========================================================================

    def test_modulo_positive_numbers(self, calculator):
        """Test modulo with positive numbers."""
        assert calculator.modulo(10, 3) == 1
        assert calculator.modulo(17, 5) == 2

    def test_modulo_exact_division(self, calculator):
        """Test modulo when dividend is evenly divisible."""
        assert calculator.modulo(10, 5) == 0

    def test_modulo_with_negative(self, calculator):
        """Test modulo with negative numbers."""
        # Python's modulo behavior with negatives
        assert calculator.modulo(-10, 3) == 2
        assert calculator.modulo(10, -3) == -2

    def test_modulo_by_zero_raises_error(self, calculator):
        """Test that modulo by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot perform modulo with zero divisor"):
            calculator.modulo(5, 0)

    @pytest.mark.parametrize("a,b,expected", [
        (10, 3, 1),
        (17, 5, 2),
        (20, 4, 0),
        (7, 7, 0),
        (5, 10, 5),
    ])
    def test_modulo_parametrized(self, calculator, a, b, expected):
        """Test modulo with various input combinations."""
        assert calculator.modulo(a, b) == expected


# ========================================================================
# Integration Tests
# ========================================================================

class TestCalculatorIntegration:
    """Integration tests for combined operations."""

    @pytest.fixture
    def calculator(self):
        """Fixture to create a calculator instance."""
        return Calculator()

    def test_complex_calculation(self, calculator):
        """Test a complex calculation combining multiple operations."""
        # (5 + 3) * 2 / 4 = 4
        result = calculator.add(5, 3)
        result = calculator.multiply(result, 2)
        result = calculator.divide(result, 4)
        assert result == 4.0

    def test_pythagorean_theorem(self, calculator):
        """Test calculating hypotenuse using Pythagorean theorem."""
        # a^2 + b^2 = c^2, where a=3, b=4, c=5
        a_squared = calculator.power(3, 2)
        b_squared = calculator.power(4, 2)
        sum_squares = calculator.add(a_squared, b_squared)
        hypotenuse = calculator.square_root(sum_squares)
        assert hypotenuse == pytest.approx(5.0)

    def test_quadratic_mean(self, calculator):
        """Test calculating quadratic mean (RMS) of numbers."""
        # RMS of [3, 4] = sqrt((3^2 + 4^2) / 2) = sqrt(12.5) ≈ 3.536
        a_sq = calculator.power(3, 2)
        b_sq = calculator.power(4, 2)
        sum_sq = calculator.add(a_sq, b_sq)
        mean = calculator.divide(sum_sq, 2)
        rms = calculator.square_root(mean)
        assert rms == pytest.approx(3.5355339, rel=1e-5)


if __name__ == "__main__":
    # Run tests with pytest
    pytest.main([__file__, "-v", "--tb=short"])
