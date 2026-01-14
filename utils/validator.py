"""
Validation utilities for the Claude Code demo.

This module provides helper functions for validating the demo setup
and checking exercise completion.
"""

import sys
from pathlib import Path
from typing import List, Tuple


def check_python_version() -> Tuple[bool, str]:
    """
    Check if the Python version meets requirements.

    Returns:
        Tuple of (is_valid, message)
    """
    version = sys.version_info
    required_major = 3
    required_minor = 8

    if version.major < required_major or (version.major == required_major and version.minor < required_minor):
        return False, f"Python {required_major}.{required_minor}+ required, found {version.major}.{version.minor}"

    return True, f"Python {version.major}.{version.minor}.{version.micro}"


def check_file_exists(filepath: str) -> Tuple[bool, str]:
    """
    Check if a file exists at the specified path.

    Args:
        filepath: Path to the file to check

    Returns:
        Tuple of (exists, message)
    """
    path = Path(filepath)
    if path.exists():
        return True, f"Found: {filepath}"
    return False, f"Missing: {filepath}"


def check_exercise_files(exercise_dir: str, required_files: List[str]) -> Tuple[bool, List[str]]:
    """
    Check if all required files exist for an exercise.

    Args:
        exercise_dir: Path to the exercise directory
        required_files: List of required filenames

    Returns:
        Tuple of (all_exist, list_of_missing_files)
    """
    base_path = Path(exercise_dir)
    missing = []

    for filename in required_files:
        file_path = base_path / filename
        if not file_path.exists():
            missing.append(str(file_path))

    return len(missing) == 0, missing


def validate_demo_structure() -> Tuple[bool, List[str]]:
    """
    Validate that the demo has the correct directory structure.

    Returns:
        Tuple of (is_valid, list_of_issues)
    """
    issues = []

    # Check main files
    main_files = [
        'README.md',
        'requirements.txt',
        'tutorial.py',
    ]

    for filename in main_files:
        exists, msg = check_file_exists(filename)
        if not exists:
            issues.append(msg)

    # Check exercise directories
    exercises = [
        'exercises/01_code_generation',
        'exercises/02_debugging',
        'exercises/03_testing',
        'exercises/04_refactoring',
    ]

    for exercise in exercises:
        if not Path(exercise).exists():
            issues.append(f"Missing directory: {exercise}")

    return len(issues) == 0, issues


def check_dependencies() -> Tuple[bool, List[str]]:
    """
    Check if required Python packages are installed.

    Returns:
        Tuple of (all_installed, list_of_missing_packages)
    """
    required_packages = ['pytest', 'colorama']
    missing = []

    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)

    return len(missing) == 0, missing


def run_validation() -> bool:
    """
    Run all validation checks and print results.

    Returns:
        True if all checks pass, False otherwise
    """
    print("Claude Code Demo - Validation Check")
    print("=" * 50)
    print()

    all_passed = True

    # Check Python version
    print("Checking Python version...")
    valid, msg = check_python_version()
    print(f"  {'✓' if valid else '✗'} {msg}")
    if not valid:
        all_passed = False
    print()

    # Check demo structure
    print("Checking demo structure...")
    valid, issues = validate_demo_structure()
    if valid:
        print("  ✓ All required files and directories present")
    else:
        print("  ✗ Issues found:")
        for issue in issues:
            print(f"    - {issue}")
        all_passed = False
    print()

    # Check dependencies
    print("Checking dependencies...")
    valid, missing = check_dependencies()
    if valid:
        print("  ✓ All required packages installed")
    else:
        print("  ✗ Missing packages:")
        for package in missing:
            print(f"    - {package}")
        print("\n  Run: pip install -r requirements.txt")
        all_passed = False
    print()

    # Summary
    print("=" * 50)
    if all_passed:
        print("✓ All checks passed! Ready to run the tutorial.")
        print("\nRun: python tutorial.py")
    else:
        print("✗ Some checks failed. Please fix the issues above.")

    return all_passed


if __name__ == "__main__":
    success = run_validation()
    sys.exit(0 if success else 1)
