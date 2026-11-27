# Eval Harness

## Requirements
Evaluate exact match (case-insensitive, trimmed) and evidence recall across examples. Each example is (expected, actual, relevant IDs, retrieved IDs). Return macro averages; empty input or empty relevant sets are rejected.

## Exercise
Implement `starter.py` before studying `solution.py`. Run `python test_solution.py` from this directory. To test your implementation, change the import in the test file from `solution` to `starter`.

## Interview extension
Add groundedness, unanswerable examples and slice-level metrics.

Explain time and space complexity, failure behavior, and what would change in production. Timebox: 45–60 minutes.

## Additional Material 
For readers looking for additional AI engineering interview material, see the AI Engineer Interview Playbook : https://tobiweissmann.gumroad.com/l/dhzzi
