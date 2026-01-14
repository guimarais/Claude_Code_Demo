#!/usr/bin/env python3
"""
Claude Code Capabilities Demo - Interactive Tutorial
"""

import sys
import os
from pathlib import Path
from colorama import init, Fore, Style

# Initialize colorama for cross-platform colored output
init(autoreset=True)


class Tutorial:
    """Main tutorial class that manages the interactive walkthrough."""

    def __init__(self):
        self.exercises = [
            {
                'number': 1,
                'name': 'Code Generation',
                'directory': 'exercises/01_code_generation',
                'description': 'Learn how Claude Code can generate new code from scratch'
            },
            {
                'number': 2,
                'name': 'Debugging',
                'directory': 'exercises/02_debugging',
                'description': 'Discover how Claude Code identifies and fixes bugs'
            },
            {
                'number': 3,
                'name': 'Testing',
                'directory': 'exercises/03_testing',
                'description': 'See how Claude Code writes comprehensive test suites'
            },
            {
                'number': 4,
                'name': 'Refactoring',
                'directory': 'exercises/04_refactoring',
                'description': 'Watch Claude Code improve code quality and structure'
            }
        ]
        self.current_exercise = 0

    def print_header(self, text: str):
        """Print a formatted header."""
        print(f"\n{Fore.CYAN}{'=' * 70}")
        print(f"{Fore.CYAN}{text.center(70)}")
        print(f"{Fore.CYAN}{'=' * 70}{Style.RESET_ALL}\n")

    def print_section(self, text: str):
        """Print a section header."""
        print(f"\n{Fore.YELLOW}{'─' * 70}")
        print(f"{Fore.YELLOW}{text}")
        print(f"{Fore.YELLOW}{'─' * 70}{Style.RESET_ALL}\n")

    def print_info(self, text: str):
        """Print informational text."""
        print(f"{Fore.GREEN}{text}{Style.RESET_ALL}")

    def print_prompt(self, text: str):
        """Print a prompt for Claude Code."""
        print(f"\n{Fore.MAGENTA}💡 Claude Code Prompt:{Style.RESET_ALL}")
        print(f"{Fore.WHITE}   \"{text}\"{Style.RESET_ALL}\n")

    def wait_for_user(self):
        """Wait for user to press Enter to continue."""
        input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

    def show_welcome(self):
        """Display welcome message and introduction."""
        self.print_header("CLAUDE CODE CAPABILITIES DEMO")

        print("Welcome to the interactive Claude Code tutorial!")
        print("\nThis hands-on tutorial will guide you through four exercises that")
        print("demonstrate Claude Code's powerful capabilities for software development.\n")

        print(f"{Fore.GREEN}What you'll learn:{Style.RESET_ALL}")
        for ex in self.exercises:
            print(f"  {ex['number']}. {Fore.CYAN}{ex['name']}{Style.RESET_ALL}: {ex['description']}")

        print(f"\n{Fore.YELLOW}How it works:{Style.RESET_ALL}")
        print("  • Each exercise includes clear instructions")
        print("  • You'll be shown specific prompts to give Claude Code")
        print("  • Work through the exercise at your own pace")
        print("  • Compare your results with reference solutions")

        print(f"\n{Fore.YELLOW}Prerequisites:{Style.RESET_ALL}")
        print("  • Claude Code CLI installed and configured")
        print("  • Basic Python knowledge")
        print("  • A curious mind!")

        self.wait_for_user()

    def show_exercise_intro(self, exercise: dict):
        """Show introduction for a specific exercise."""
        self.print_header(f"EXERCISE {exercise['number']}: {exercise['name'].upper()}")

        print(f"{Fore.CYAN}{exercise['description']}{Style.RESET_ALL}\n")

        # Read and display the instructions
        instructions_path = Path(exercise['directory']) / 'instructions.md'
        if instructions_path.exists():
            print(f"{Fore.GREEN}Reading instructions from: {instructions_path}{Style.RESET_ALL}\n")
            with open(instructions_path, 'r') as f:
                content = f.read()
                print(content)
        else:
            print(f"{Fore.RED}Warning: Instructions file not found at {instructions_path}{Style.RESET_ALL}")

        self.wait_for_user()

    def show_exercise_summary(self, exercise: dict):
        """Show summary after completing an exercise."""
        self.print_section(f"Exercise {exercise['number']} Complete!")

        print(f"{Fore.GREEN}Great job!{Style.RESET_ALL} You've completed the {exercise['name']} exercise.\n")

        # Show reference solution location
        solution_files = list(Path(exercise['directory']).glob('*solution*.py')) + \
                        list(Path(exercise['directory']).glob('*fixed*.py')) + \
                        list(Path(exercise['directory']).glob('*refactored*.py'))

        if solution_files:
            print(f"{Fore.YELLOW}Reference solution available at:{Style.RESET_ALL}")
            for file in solution_files:
                print(f"  • {file}")
            print("\nCompare your implementation with the reference to see different approaches.")

        self.wait_for_user()

    def run_exercise_1(self):
        """Exercise 1: Code Generation."""
        exercise = self.exercises[0]
        self.show_exercise_intro(exercise)

        self.print_section("Your Task")
        self.print_prompt("Create a CSV data processor that can load, filter, transform, and save CSV data. Include proper type hints, error handling, and documentation.")

        print(f"{Fore.YELLOW}Suggested approach:{Style.RESET_ALL}")
        print("  1. Ask Claude Code to create the CSVProcessor class")
        print("  2. Request methods for loading, filtering, and transforming data")
        print("  3. Add error handling for file operations")
        print("  4. Include comprehensive docstrings")

        print(f"\n{Fore.CYAN}💻 Open Claude Code and try the prompt above!{Style.RESET_ALL}")
        print(f"{Fore.CYAN}   Work in: {exercise['directory']}/{Style.RESET_ALL}")

        self.wait_for_user()
        self.show_exercise_summary(exercise)

    def run_exercise_2(self):
        """Exercise 2: Debugging."""
        exercise = self.exercises[1]
        self.show_exercise_intro(exercise)

        self.print_section("Your Task")
        buggy_file = Path(exercise['directory']) / 'buggy_code.py'

        print(f"A buggy Python file is located at: {Fore.CYAN}{buggy_file}{Style.RESET_ALL}")
        print("It contains several intentional bugs. Let's find and fix them!\n")

        self.print_prompt(f"Review the file at {buggy_file} and identify all bugs. Then fix each bug and explain what was wrong.")

        print(f"{Fore.YELLOW}What to look for:{Style.RESET_ALL}")
        print("  • Off-by-one errors")
        print("  • Type mismatches")
        print("  • Logic errors")
        print("  • Missing return statements")
        print("  • Variable name mistakes")
        print("  • Edge cases not handled")

        print(f"\n{Fore.CYAN}💻 Open Claude Code and try the prompt above!{Style.RESET_ALL}")

        self.wait_for_user()
        self.show_exercise_summary(exercise)

    def run_exercise_3(self):
        """Exercise 3: Testing."""
        exercise = self.exercises[2]
        self.show_exercise_intro(exercise)

        self.print_section("Your Task")
        calc_file = Path(exercise['directory']) / 'calculator.py'
        test_file = Path(exercise['directory']) / 'test_calculator.py'

        print(f"A Calculator class is located at: {Fore.CYAN}{calc_file}{Style.RESET_ALL}")
        print("You'll write comprehensive tests for it.\n")

        self.print_prompt(f"Write comprehensive pytest tests for the Calculator class in {calc_file}. Include tests for normal cases, edge cases, and error conditions. Use parametrized tests where appropriate.")

        print(f"{Fore.YELLOW}Test coverage should include:{Style.RESET_ALL}")
        print("  • Basic arithmetic operations")
        print("  • Edge cases (division by zero, etc.)")
        print("  • Error handling")
        print("  • Parametrized tests for multiple inputs")

        print(f"\n{Fore.CYAN}💻 Open Claude Code and try the prompt above!{Style.RESET_ALL}")
        print(f"{Fore.CYAN}   After writing tests, run: pytest {test_file}{Style.RESET_ALL}")

        self.wait_for_user()
        self.show_exercise_summary(exercise)

    def run_exercise_4(self):
        """Exercise 4: Refactoring."""
        exercise = self.exercises[3]
        self.show_exercise_intro(exercise)

        self.print_section("Your Task")
        messy_file = Path(exercise['directory']) / 'messy_code.py'

        print(f"A poorly written Python file is located at: {Fore.CYAN}{messy_file}{Style.RESET_ALL}")
        print("It works, but has many code quality issues. Let's improve it!\n")

        self.print_prompt(f"Refactor {messy_file} following Python best practices. Improve variable names, add type hints and docstrings, extract functions, remove duplication, and add proper error handling.")

        print(f"{Fore.YELLOW}Refactoring goals:{Style.RESET_ALL}")
        print("  • Use descriptive variable names")
        print("  • Add type hints and docstrings")
        print("  • Extract functions for single responsibilities")
        print("  • Remove code duplication (DRY principle)")
        print("  • Replace magic values with named constants")
        print("  • Add proper error handling")

        print(f"\n{Fore.CYAN}💻 Open Claude Code and try the prompt above!{Style.RESET_ALL}")

        self.wait_for_user()
        self.show_exercise_summary(exercise)

    def show_conclusion(self):
        """Display conclusion and next steps."""
        self.print_header("CONGRATULATIONS!")

        print("You've completed all four exercises in the Claude Code tutorial!\n")

        print(f"{Fore.GREEN}What you've learned:{Style.RESET_ALL}")
        print("  ✓ Generate production-ready code from natural language")
        print("  ✓ Identify and fix various types of bugs")
        print("  ✓ Write comprehensive test suites")
        print("  ✓ Refactor code following best practices")

        print(f"\n{Fore.YELLOW}Next steps:{Style.RESET_ALL}")
        print("  • Try using Claude Code on your own projects")
        print("  • Experiment with more complex prompts")
        print("  • Explore other Claude Code capabilities")
        print("  • Share this demo with your team")

        print(f"\n{Fore.CYAN}Remember:{Style.RESET_ALL}")
        print("  • Be specific in your requests")
        print("  • Iterate and refine")
        print("  • Always review generated code")
        print("  • Ask Claude Code to explain its decisions")

        print(f"\n{Fore.MAGENTA}Thank you for trying Claude Code!{Style.RESET_ALL}")
        print(f"{Fore.MAGENTA}Visit https://claude.ai for more information.{Style.RESET_ALL}\n")

    def run(self):
        """Main tutorial flow."""
        try:
            self.show_welcome()

            # Run each exercise
            self.run_exercise_1()
            self.run_exercise_2()
            self.run_exercise_3()
            self.run_exercise_4()

            self.show_conclusion()

        except KeyboardInterrupt:
            print(f"\n\n{Fore.YELLOW}Tutorial interrupted. You can resume anytime by running this script again.{Style.RESET_ALL}")
            sys.exit(0)
        except Exception as e:
            print(f"\n{Fore.RED}An error occurred: {e}{Style.RESET_ALL}")
            sys.exit(1)


def main():
    """Entry point for the tutorial."""
    if len(sys.argv) > 1 and sys.argv[1] in ['--help', '-h']:
        print("Claude Code Capabilities Demo")
        print("\nUsage: python tutorial.py")
        print("\nThis interactive tutorial guides you through Claude Code's capabilities.")
        print("Simply run the script and follow the on-screen instructions.")
        sys.exit(0)

    tutorial = Tutorial()
    tutorial.run()


if __name__ == "__main__":
    main()
