"""
Data Processor - BUGGY VERSION
This code has 6 intentional bugs. Can you find them all?
"""


def load_numbers(filename):
    """Load numbers from a file, one per line."""
    numbers = []
    with open(filename, 'r') as f:
        for line in f:
            numbers.append(line.strip())  # BUG #1: Should convert to int/float
    return numbers


def calculate_statistics(numbers):
    """Calculate sum, average, max, and min of a list of numbers."""
    total = sum(numbers)
    count = len(numbers)
    average = total / count  # BUG #2: No edge case handling for empty list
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
        if num % 2 == 1:  # BUG #3: Logic error - checking for odd instead of even
            result.append(num)
    return result


def get_numbers_in_range(numbers, start, end):
    """Get all numbers within a range (inclusive)."""
    result = []
    # BUG #4: Off-by-one error - should use <= for inclusive range
    for i in range(len(numbers)):
        if numbers[i] >= start and numbers[i] < end:
            result.append(numbers[i])
    # BUG #5: Missing return statement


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

    # BUG #6: Variable name error - using wrong variable name
    print(f"Total numbers: {len(datas)}")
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

    # Process the data - this will fail due to bugs!
    try:
        result = process_data('test_numbers.txt')
        print("Success!")
    except Exception as e:
        print(f"Error: {e}")
        print("There are bugs in the code!")
