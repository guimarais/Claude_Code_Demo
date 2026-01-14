"""
Student Grade Report Generator

This module provides functionality to process student grade data and generate
comprehensive reports including individual student performance and class statistics.
"""

from typing import List, Dict, Tuple

# Grade boundaries as named constants
GRADE_A_MIN = 90
GRADE_B_MIN = 80
GRADE_C_MIN = 70
GRADE_D_MIN = 60
GRADE_F_MIN = 0

# Type alias for clarity
StudentData = Dict[str, any]


def calculate_average(grades: List[float]) -> float:
    """
    Calculate the average of a list of grades.

    Args:
        grades: List of numeric grade values

    Returns:
        The arithmetic mean of the grades

    Raises:
        ValueError: If the grades list is empty
    """
    if not grades:
        raise ValueError("Cannot calculate average of empty grade list")

    total = sum(grades)
    return total / len(grades)


def find_min_max(grades: List[float]) -> Tuple[float, float]:
    """
    Find the minimum and maximum values in a list of grades.

    Args:
        grades: List of numeric grade values

    Returns:
        Tuple of (minimum_grade, maximum_grade)

    Raises:
        ValueError: If the grades list is empty
    """
    if not grades:
        raise ValueError("Cannot find min/max of empty grade list")

    return min(grades), max(grades)


def count_grades_in_range(grades: List[float], min_grade: float, max_grade: float) -> int:
    """
    Count how many grades fall within a specified range (inclusive of min, exclusive of max).

    Args:
        grades: List of numeric grade values
        min_grade: Minimum grade (inclusive)
        max_grade: Maximum grade (exclusive, except for top grade)

    Returns:
        Count of grades in the specified range
    """
    # Special handling for the top grade (A) to include 100
    if min_grade == GRADE_A_MIN:
        return sum(1 for grade in grades if grade >= min_grade)
    return sum(1 for grade in grades if min_grade <= grade < max_grade)


def get_letter_grade(average: float) -> str:
    """
    Convert a numeric grade average to a letter grade.

    Args:
        average: Numeric grade average

    Returns:
        Letter grade (A, B, C, D, or F)
    """
    if average >= GRADE_A_MIN:
        return 'A'
    elif average >= GRADE_B_MIN:
        return 'B'
    elif average >= GRADE_C_MIN:
        return 'C'
    elif average >= GRADE_D_MIN:
        return 'D'
    else:
        return 'F'


def print_section_header(title: str, width: int = 50) -> None:
    """
    Print a formatted section header.

    Args:
        title: The header title text
        width: Width of the header line (default: 50)
    """
    print("=" * width)
    print(title)
    print("=" * width)
    print()


def print_student_report(student: StudentData) -> None:
    """
    Print an individual student's grade report.

    Args:
        student: Dictionary containing student name and grades

    Raises:
        KeyError: If required keys are missing from student data
        ValueError: If grades list is empty
    """
    name = student.get('name')
    grades = student.get('grades')

    if not name or grades is None:
        raise KeyError("Student data must contain 'name' and 'grades'")

    if not grades:
        raise ValueError(f"Student {name} has no grades")

    print(f"Student: {name}")
    print(f"Grades: {grades}")

    average = calculate_average(grades)
    print(f"Average: {average:.2f}")

    letter_grade = get_letter_grade(average)
    print(f"Letter Grade: {letter_grade}")
    print()


def collect_all_grades(students: List[StudentData]) -> List[float]:
    """
    Collect all grades from all students into a single list.

    Args:
        students: List of student data dictionaries

    Returns:
        Flattened list of all grades
    """
    all_grades = []
    for student in students:
        all_grades.extend(student.get('grades', []))
    return all_grades


def calculate_grade_distribution(grades: List[float]) -> Dict[str, int]:
    """
    Calculate the distribution of letter grades.

    Args:
        grades: List of all grade values

    Returns:
        Dictionary mapping letter grades to counts
    """
    return {
        'A': count_grades_in_range(grades, GRADE_A_MIN, 101),
        'B': count_grades_in_range(grades, GRADE_B_MIN, GRADE_A_MIN),
        'C': count_grades_in_range(grades, GRADE_C_MIN, GRADE_B_MIN),
        'D': count_grades_in_range(grades, GRADE_D_MIN, GRADE_C_MIN),
        'F': count_grades_in_range(grades, GRADE_F_MIN, GRADE_D_MIN),
    }


def print_grade_distribution(distribution: Dict[str, int], total_grades: int) -> None:
    """
    Print grade distribution with counts and percentages.

    Args:
        distribution: Dictionary mapping letter grades to counts
        total_grades: Total number of grades

    Raises:
        ValueError: If total_grades is zero
    """
    if total_grades == 0:
        raise ValueError("Cannot calculate distribution with zero grades")

    print("Grade Distribution:")
    for letter_grade in ['A', 'B', 'C', 'D', 'F']:
        count = distribution[letter_grade]
        grade_range = get_grade_range_text(letter_grade)
        print(f"{letter_grade} {grade_range}: {count} students")

    print("\nPercentage Distribution:")
    for letter_grade in ['A', 'B', 'C', 'D', 'F']:
        count = distribution[letter_grade]
        percentage = (count / total_grades) * 100
        print(f"{letter_grade}: {percentage:.1f}%")


def get_grade_range_text(letter_grade: str) -> str:
    """
    Get the numeric range text for a letter grade.

    Args:
        letter_grade: The letter grade (A, B, C, D, or F)

    Returns:
        String representation of the grade range
    """
    ranges = {
        'A': '(90-100)',
        'B': '(80-89)',
        'C': '(70-79)',
        'D': '(60-69)',
        'F': '(0-59)',
    }
    return ranges.get(letter_grade, '')


def print_class_statistics(students: List[StudentData]) -> None:
    """
    Print comprehensive class statistics.

    Args:
        students: List of student data dictionaries

    Raises:
        ValueError: If students list is empty or contains no grades
    """
    if not students:
        raise ValueError("Cannot generate statistics for empty student list")

    all_grades = collect_all_grades(students)

    if not all_grades:
        raise ValueError("No grades found in student data")

    print_section_header("Class Statistics")

    class_average = calculate_average(all_grades)
    print(f"Class Average: {class_average:.2f}")

    min_grade, max_grade = find_min_max(all_grades)
    print(f"Lowest Grade: {min_grade}")
    print(f"Highest Grade: {max_grade}")
    print()

    distribution = calculate_grade_distribution(all_grades)
    print_grade_distribution(distribution, len(all_grades))


def generate_grade_report(students: List[StudentData]) -> None:
    """
    Generate a complete grade report for a list of students.

    This function prints individual student reports followed by
    class-wide statistics including average, distribution, and percentages.

    Args:
        students: List of dictionaries, each containing 'name' and 'grades'

    Raises:
        ValueError: If students list is empty or invalid
        KeyError: If student data is missing required fields

    Example:
        >>> students = [
        ...     {"name": "Alice", "grades": [90, 95, 88]},
        ...     {"name": "Bob", "grades": [75, 80, 78]}
        ... ]
        >>> generate_grade_report(students)
    """
    if not students:
        raise ValueError("Cannot generate report for empty student list")

    # Print individual student reports
    print_section_header("Student Grade Report")

    for student in students:
        print_student_report(student)

    # Print class statistics
    print_class_statistics(students)


def main() -> None:
    """Main entry point for the grade report generator."""
    # Sample student data
    student_data = [
        {"name": "Alice Johnson", "grades": [95, 87, 92, 88, 90]},
        {"name": "Bob Smith", "grades": [78, 82, 75, 80, 79]},
        {"name": "Charlie Brown", "grades": [65, 70, 68, 72, 69]},
        {"name": "Diana Prince", "grades": [92, 95, 88, 91, 94]},
        {"name": "Eve Wilson", "grades": [55, 58, 62, 60, 59]},
    ]

    try:
        generate_grade_report(student_data)
    except (ValueError, KeyError) as error:
        print(f"Error generating report: {error}")
        raise


if __name__ == "__main__":
    main()
