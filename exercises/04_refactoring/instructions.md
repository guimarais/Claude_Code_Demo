# Exercise 4: Refactoring

## Objective
Learn how Claude Code can improve code quality by refactoring poorly written code to follow Python best practices.

## The Challenge

The file `messy_code.py` contains working code that processes student grades and generates a report. However, it has numerous code quality issues that make it hard to read, maintain, and extend.

## Code Quality Issues

The messy code suffers from:

1. **Poor naming** - Unclear variable names (x, y, data1, temp)
2. **Long functions** - Functions doing too many things
3. **No type hints** - Missing type annotations
4. **No documentation** - Missing docstrings
5. **Code duplication** - Repeated logic (DRY violation)
6. **Magic values** - Hard-coded numbers without explanation
7. **No error handling** - Missing validation and exception handling
8. **Poor structure** - Lack of separation of concerns

## What to Ask Claude Code

Try prompts like:

> "Refactor messy_code.py following Python best practices. Improve variable names, add type hints and docstrings, extract functions for single responsibilities, remove code duplication, replace magic values with named constants, and add proper error handling."

Or break it down:

> "Review messy_code.py and identify all code quality issues. Then refactor it step by step: 1) improve naming, 2) add type hints, 3) add documentation, 4) extract functions, 5) remove duplication, 6) add error handling."

## Refactoring Goals

Transform the code to:

### 1. Descriptive Naming
- Use clear, meaningful variable and function names
- Follow Python naming conventions (snake_case)
- Avoid abbreviations unless well-known

### 2. Type Hints
- Add type hints to all function parameters
- Add return type annotations
- Use appropriate types (List, Dict, Optional, etc.)

### 3. Documentation
- Add module-level docstring
- Add class docstrings
- Add function/method docstrings with Args, Returns, Raises
- Include usage examples where helpful

### 4. Single Responsibility
- Each function should do one thing well
- Extract helper functions from long functions
- Separate concerns (data loading, processing, formatting, output)

### 5. DRY Principle
- Eliminate code duplication
- Extract repeated logic into reusable functions
- Use loops or data structures instead of repetition

### 6. Named Constants
- Replace magic numbers with named constants
- Use UPPER_CASE for constants
- Add comments explaining the values

### 7. Error Handling
- Validate inputs
- Handle edge cases (empty data, invalid values)
- Raise appropriate exceptions with clear messages
- Use try-except where appropriate

### 8. Better Structure
- Organize code logically
- Group related functionality
- Consider using classes for state management
- Follow Python conventions

## Example Transformations

### Before (Messy):
```python
def p(d):
    x = 0
    for i in d:
        x = x + i
    return x / len(d)
```

### After (Clean):
```python
def calculate_average(numbers: List[float]) -> float:
    """
    Calculate the average of a list of numbers.

    Args:
        numbers: List of numeric values

    Returns:
        The arithmetic mean of the numbers

    Raises:
        ValueError: If the list is empty
    """
    if not numbers:
        raise ValueError("Cannot calculate average of empty list")

    total = sum(numbers)
    return total / len(numbers)
```

## Testing Your Refactoring

After refactoring:
1. Ensure the code still produces the same output
2. Run the code with various inputs
3. Check that error cases are handled
4. Verify all functions have proper documentation

## Success Criteria

Your refactored code should:
- [ ] Use clear, descriptive names throughout
- [ ] Include comprehensive type hints
- [ ] Have docstrings for all functions/classes
- [ ] Follow single responsibility principle
- [ ] Eliminate all code duplication
- [ ] Replace magic values with named constants
- [ ] Include proper error handling
- [ ] Be easier to read and understand
- [ ] Produce the same correct results

## Reference Solution

After completing your refactoring, check out `refactored_code.py` to see a reference implementation and compare approaches.

## Tips

- Refactor incrementally (one improvement at a time)
- Test after each change to ensure nothing breaks
- Ask Claude to explain the reasoning behind refactoring choices
- Consider maintainability - would another developer understand this code?
- Focus on readability - code is read more than it's written

## Time Estimate

**15 minutes** - Good refactoring takes thought and care!

## Learning Outcomes

By completing this exercise, you'll learn:
- How to identify code smells
- Python best practices and conventions
- The importance of readable, maintainable code
- How Claude Code can assist with improving code quality
- Patterns for writing better code from the start
