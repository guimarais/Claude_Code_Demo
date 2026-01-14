# Exercise 3: Testing

## Objective
Learn how Claude Code can write comprehensive test suites using pytest.

## The Challenge

The file `calculator.py` contains a `Calculator` class with various mathematical operations. Your task is to write a complete test suite that covers all functionality, edge cases, and error conditions.

## The Calculator Class

The calculator provides these methods:
- `add(a, b)` - Addition
- `subtract(a, b)` - Subtraction
- `multiply(a, b)` - Multiplication
- `divide(a, b)` - Division (with error handling)
- `power(base, exponent)` - Exponentiation
- `square_root(n)` - Square root (with error handling)

## What to Test

Your test suite should cover:

### 1. Normal Cases
- Basic arithmetic operations with positive numbers
- Operations with negative numbers
- Operations with zero
- Operations with floating-point numbers

### 2. Edge Cases
- Division by zero (should raise ValueError)
- Square root of negative number (should raise ValueError)
- Very large numbers
- Very small numbers (close to zero)

### 3. Type Handling
- Integer inputs
- Float inputs
- Mixed integer and float inputs

## What to Ask Claude Code

Try prompts like:

> "Write comprehensive pytest tests for the Calculator class in calculator.py. Include tests for normal cases, edge cases, and error conditions. Use parametrized tests where appropriate and include fixtures for setup."

Or be more specific:

> "Create a test suite for calculator.py that covers: 1) all basic operations with various inputs, 2) error cases like division by zero and negative square roots, 3) parametrized tests for multiple test cases, 4) proper test organization with descriptive names."

## Testing Best Practices

Your tests should:
- Use descriptive test names that explain what's being tested
- Be independent (no test should depend on another)
- Test one thing at a time
- Use pytest fixtures for common setup
- Use parametrized tests for testing multiple inputs
- Test both success and failure cases
- Include assertions with meaningful messages

## Example Test Structure

```python
import pytest
from calculator import Calculator

class TestCalculator:
    """Test suite for Calculator class."""

    @pytest.fixture
    def calculator(self):
        """Fixture to create a calculator instance."""
        return Calculator()

    def test_add_positive_numbers(self, calculator):
        """Test addition of two positive numbers."""
        assert calculator.add(2, 3) == 5

    @pytest.mark.parametrize("a,b,expected", [
        (2, 3, 5),
        (-2, 3, 1),
        (0, 0, 0),
    ])
    def test_add_various_inputs(self, calculator, a, b, expected):
        """Test addition with various input combinations."""
        assert calculator.add(a, b) == expected
```

## Running Tests

After writing your tests, run them with:

```bash
pytest test_calculator.py -v
```

For coverage report:
```bash
pytest test_calculator.py --cov=calculator --cov-report=term-missing
```

## Success Criteria

Your test suite should:
- [ ] Test all calculator methods
- [ ] Cover normal operation cases
- [ ] Cover edge cases (zeros, negatives, large numbers)
- [ ] Test error conditions (division by zero, negative square root)
- [ ] Use pytest fixtures appropriately
- [ ] Use parametrized tests for multiple similar cases
- [ ] Have descriptive test names
- [ ] Achieve high code coverage (>90%)
- [ ] All tests pass

## Reference Solution

After writing your tests, check out `test_calculator.py` to see a comprehensive reference implementation.

## Tips

- Start with simple tests, then add complexity
- Think about what could go wrong
- Ask Claude to explain pytest features if you're unsure
- Run tests frequently to ensure they work
- Aim for clear, readable tests

## Time Estimate

**15 minutes** - Testing is important, take your time!
