# Claude Code Capabilities Demo

Welcome to the interactive tutorial showcasing Claude Code's powerful capabilities for software development!

## What is Claude Code?

Claude Code is Anthropic's official CLI tool that brings Claude's AI capabilities directly to your development workflow. It can help with:

- **Code Generation**: Create new functions, classes, and modules from natural language descriptions
- **Debugging**: Identify and fix bugs in existing code
- **Testing**: Write comprehensive test suites
- **Refactoring**: Improve code quality and structure
- **Code Understanding**: Explain complex codebases and provide insights

## About This Demo

This interactive tutorial guides you through four hands-on exercises that demonstrate Claude Code's key capabilities:

1. **Code Generation** - Build a CSV data processor from scratch
2. **Debugging** - Find and fix intentional bugs in data processing code
3. **Testing** - Write comprehensive pytest tests for a calculator
4. **Refactoring** - Transform messy code into clean, maintainable code

Each exercise includes:
- Clear instructions on what to ask Claude Code
- Sample code to work with
- Reference solutions for comparison
- Step-by-step guidance

## Prerequisites

- **Python 3.10 or higher**
- **uv** - Fast Python package installer and resolver ([installation guide](https://docs.astral.sh/uv/getting-started/installation/))
- **Claude Code CLI** installed and configured
- Basic understanding of Python programming

## Setup Instructions

1. **Clone or navigate to this directory:**
   ```bash
   cd claude_code_demo
   ```

2. **Install uv (if not already installed):**
   ```bash
   # On macOS and Linux:
   curl -LsSf https://astral.sh/uv/install.sh | sh

   # On Windows:
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

   # Or using pip:
   pip install uv
   ```

3. **Sync dependencies and create virtual environment:**
   ```bash
   uv sync
   ```

   This command automatically:
   - Creates a virtual environment (`.venv`)
   - Installs all project dependencies from `pyproject.toml`
   - Generates a `uv.lock` file for reproducible installs

4. **Verify Claude Code is installed:**
   ```bash
   claude --version
   ```

## Running the Tutorial

Start the interactive tutorial:

```bash
uv run python tutorial.py
```

Or activate the virtual environment first:

```bash
# On macOS and Linux:
source .venv/bin/activate

# On Windows:
.venv\Scripts\activate

# Then run:
python tutorial.py
```

The tutorial will guide you through each exercise step-by-step. Follow the on-screen instructions and use Claude Code to complete the tasks.

## Tutorial Structure

```
claude_code_demo/
├── tutorial.py              # Main interactive tutorial script
├── exercises/
│   ├── 01_code_generation/  # Exercise 1: Generate new code
│   ├── 02_debugging/        # Exercise 2: Find and fix bugs
│   ├── 03_testing/          # Exercise 3: Write tests
│   └── 04_refactoring/      # Exercise 4: Improve code quality
└── utils/
    └── validator.py         # Helper utilities
```

## Tips for Using Claude Code

1. **Be specific**: The more detailed your request, the better the results
2. **Iterate**: Start with a basic request, then refine
3. **Review**: Always review generated code before using it
4. **Ask questions**: Claude Code can explain its decisions and alternatives

## What You'll Learn

By completing this tutorial, you'll learn how to:

- Generate production-ready code from natural language descriptions
- Identify and fix various types of bugs efficiently
- Create comprehensive test suites with pytest
- Refactor code following Python best practices
- Leverage Claude Code effectively in your development workflow

## Exercise Overview

### Exercise 1: Code Generation
**Duration**: ~10 minutes

Learn how to generate a complete CSV data processor with proper error handling, type hints, and documentation.

### Exercise 2: Debugging
**Duration**: ~10 minutes

Practice finding and fixing common bugs including off-by-one errors, type mismatches, and logic errors.

### Exercise 3: Testing
**Duration**: ~15 minutes

Write comprehensive unit tests covering normal cases, edge cases, and error conditions.

### Exercise 4: Refactoring
**Duration**: ~15 minutes

Transform poorly written code into clean, maintainable code following Python best practices.

## Getting Help

- Run `uv run python tutorial.py --help` for command-line options
- Each exercise includes detailed instructions in `instructions.md`
- Reference solutions are provided in each exercise directory

## Additional uv Commands

Here are some useful uv commands for managing this project:

```bash
# Add a new dependency
uv add package-name

# Add a development dependency
uv add --dev package-name

# Remove a dependency
uv remove package-name

# Update all dependencies
uv lock --upgrade

# Run a script without activating the virtual environment
uv run python script.py

# Install the project in editable mode
uv pip install -e .
```

## Feedback and Contributions

This demo is designed to showcase Claude Code's capabilities. If you have suggestions for improvements or additional exercises, please share your feedback!

## License

This demo is provided as-is for educational purposes.

---

Ready to get started? Run `uv run python tutorial.py` and let's explore what Claude Code can do!
