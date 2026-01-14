"""
Data Processor - FIXED VERSION
All bugs have been identified and corrected with explanatory comments.
"""


def load_numbers(filename):
    """Load numbers from a file, one per line."""
    numbers = []
    with open(filename, 'r') as f:
        for line in f:
            # FIX #1: Convert string to integer
            # Original bug: line.strip() returns a string, but we need integers
            # for mathematical operations
            numbers.append(int(line.strip()))
    return numbers


def calculate_statistics(numbers):
    """Calculate sum, average, max, and min of a list of numbers."""
    # FIX #2: Handle edge case of empty list
    # Original bug: Division by zero if the list is empty
    # Also, max() and min() fail on empty lists
    if not numbers:
        return {
            'sum': 0,
            'average': 0,
            'max': None,
            'min': None
        }

    total = sum(numbers)
    count = len(numbers)
    average = total / count
    maximum = max(numbers)
    minimum = min(numbers)

    return {
        'sum': total,
        'average': average,
        'max': maximum,
        'min': minimum
    }


def filter_even_numbers(numbers):
    """Return only even numbers from the list."""
    result = []
    for num in numbers:
        # FIX #3: Correct logic error - check for even (% 2 == 0), not odd
        # Original bug: Was checking num % 2 == 1, which selects odd numbers
        if num % 2 == 0:
            result.append(num)
    return result


def get_numbers_in_range(numbers, start, end):
    """Get all numbers within a range (inclusive)."""
    result = []
    # FIX #4: Use <= for inclusive range on both ends
    # Original bug: Used < end, making the range exclusive on the upper bound
    for i in range(len(numbers)):
        if numbers[i] >= start and numbers[i] <= end:
            result.append(numbers[i])

    # FIX #5: Add missing return statement
    # Original bug: Function was not returning the result
    return result


def process_data(filename):
    """Main processing function."""
    # Load data
    data = load_numbers(filename)

    # Calculate stats
    stats = calculate_statistics(data)

    # Filter evens
    evens = filter_even_numbers(data)

    # Get numbers in range 10-50
    range_numbers = get_numbers_in_range(data, 10, 50)

    # FIX #6: Use correct variable name 'data' instead of 'datas'
    # Original bug: Variable 'datas' doesn't exist, causing NameError
    print(f"Total numbers: {len(data)}")
    print(f"Statistics: {stats}")
    print(f"Even numbers: {evens}")
    print(f"Numbers in range [10, 50]: {range_numbers}")

    return {
        'stats': stats,
        'evens': evens,
        'range_numbers': range_numbers
    }


if __name__ == "__main__":
    # Create a test file
    with open('test_numbers.txt', 'w') as f:
        f.write('5\n10\n15\n20\n25\n30\n35\n40\n45\n50\n')

    # Process the data - now it works correctly!
    try:
        result = process_data('test_numbers.txt')
        print("\nSuccess! All bugs have been fixed.")

        # Verify the results
        print("\nVerification:")
        print(f"  - Even numbers: {result['evens']}")  # Should be [10, 20, 30, 40, 50]
        print(f"  - Numbers in [10, 50]: {result['range_numbers']}")  # Should include all numbers from 10 to 50
        print(f"  - Sum: {result['stats']['sum']}")  # Should be 275
        print(f"  - Average: {result['stats']['average']}")  # Should be 27.5

    except Exception as e:
        print(f"Error: {e}")


"""
SUMMARY OF BUGS FIXED:

1. TYPE MISMATCH: Converting strings to integers when loading from file
   - Impact: Would cause TypeError in mathematical operations

2. EDGE CASE: Handling empty list in calculate_statistics
   - Impact: Would cause ZeroDivisionError and ValueError

3. LOGIC ERROR: Checking for even numbers (% 2 == 0) instead of odd
   - Impact: Returns wrong results (odd numbers instead of even)

4. OFF-BY-ONE ERROR: Using <= for inclusive range on both bounds
   - Impact: Excludes the end value from the range

5. MISSING RETURN: Added return statement to get_numbers_in_range
   - Impact: Function returns None instead of the result list

6. VARIABLE NAME: Using correct variable name 'data' instead of 'datas'
   - Impact: NameError - variable doesn't exist

All these are common bugs that Claude Code can help identify and fix!
"""
