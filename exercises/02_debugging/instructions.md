# Exercise 2: Debugging

## Objective
Learn how Claude Code can identify and fix bugs in existing code.

## The Challenge

The file `buggy_code.py` contains a data processing script with **6 intentional bugs**. Your task is to use Claude Code to find and fix all of them.

## Types of Bugs to Find

The code contains various common programming errors:

1. **Off-by-one error** - Incorrect loop bounds
2. **Type mismatch** - Wrong data type being used
3. **Logic error** - Incorrect conditional logic
4. **Missing return statement** - Function doesn't return expected value
5. **Variable name error** - Using wrong variable name
6. **Edge case not handled** - Missing validation for special cases

## What to Ask Claude Code

Try prompts like:

> "Review the code in buggy_code.py and identify all bugs. For each bug, explain what's wrong and how to fix it."

Or more specifically:

> "Find and fix all bugs in buggy_code.py. Look for off-by-one errors, type mismatches, logic errors, missing returns, variable mistakes, and unhandled edge cases."

## The Buggy Code

The script is supposed to:
- Load a list of numbers from a file
- Calculate statistics (sum, average, max, min)
- Filter numbers based on criteria
- Find numbers within a specific range
- Save results to a file

But it has bugs that prevent it from working correctly!

## Debugging Approach

1. **Read the code** - Understand what it's supposed to do
2. **Ask Claude to review** - Let Claude identify issues
3. **Understand each bug** - Ask Claude to explain why it's wrong
4. **Apply fixes** - Make the corrections
5. **Verify** - Test that the fixes work

## Tips

- Ask Claude to explain each bug in detail
- Learn why each bug occurs and how to prevent similar issues
- Consider asking Claude about potential edge cases
- Test the fixed code to ensure it works correctly

## Success Criteria

Your fixed code should:
- [ ] Load data correctly without errors
- [ ] Calculate accurate statistics
- [ ] Filter data as expected
- [ ] Handle edge cases (empty lists, invalid inputs)
- [ ] Use correct variable names throughout
- [ ] Return appropriate values from functions

## Reference Solution

After you've found and fixed all bugs, check out `fixed_code.py` to see the corrected version with explanatory comments.

## Time Estimate

**10 minutes** - Take your time to understand each bug!
