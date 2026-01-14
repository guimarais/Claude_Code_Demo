# Exercise 1: Code Generation

## Objective
Learn how Claude Code can generate complete, production-ready code from natural language descriptions.

## The Challenge

You need to create a **CSV Data Processor** that can:

1. Load CSV files into memory
2. Filter rows based on conditions
3. Transform data (e.g., convert types, calculate new columns)
4. Save processed data back to CSV

## Requirements

Your CSV processor should include:

### Core Functionality
- `CSVProcessor` class with the following methods:
  - `load(filepath: str)` - Load a CSV file
  - `filter(condition: callable)` - Filter rows based on a condition function
  - `transform(column: str, func: callable)` - Apply transformation to a column
  - `save(filepath: str)` - Save processed data to CSV

### Quality Requirements
- **Type hints** for all methods and parameters
- **Docstrings** explaining each method
- **Error handling** for file operations and data processing
- **Data validation** to ensure data integrity

## Example Usage

After implementation, your code should work like this:

```python
# Load data
processor = CSVProcessor()
processor.load('data.csv')

# Filter rows where age > 18
processor.filter(lambda row: int(row['age']) > 18)

# Transform names to uppercase
processor.transform('name', str.upper)

# Save results
processor.save('output.csv')
```

## What to Ask Claude Code

Try prompts like:

> "Create a CSVProcessor class that can load CSV files, filter rows based on conditions, transform columns using functions, and save the results. Include proper type hints, comprehensive docstrings, and error handling for file operations."

## Tips

- Be specific about requirements (type hints, error handling, etc.)
- You can iterate by asking Claude to add features incrementally
- Ask Claude to explain design decisions if you're curious

## Success Criteria

Your implementation should:
- [ ] Load and parse CSV files correctly
- [ ] Filter data based on user-defined conditions
- [ ] Transform data in specified columns
- [ ] Save processed data back to CSV format
- [ ] Handle errors gracefully (file not found, malformed CSV, etc.)
- [ ] Include comprehensive type hints and documentation

## Reference Solution

After you've completed your implementation, check out `solution.py` in this directory to see a reference implementation and compare approaches.

## Time Estimate

**10 minutes** - Feel free to take your time and experiment!
