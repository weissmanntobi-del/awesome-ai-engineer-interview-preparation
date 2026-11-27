# Retry Client

## Requirements
Implement a synchronous retry wrapper. Retry only TransientError, at most attempts total, with delays base * 2**i. Inject sleep for deterministic tests. Propagate permanent errors.

## Exercise
Implement `starter.py` before studying `solution.py`. Run `python test_solution.py` from this directory. To test your implementation, change the import in the test file from `solution` to `starter`.

## Interview extension
Add jitter, deadlines and Retry-After handling.

Explain time and space complexity, failure behavior, and what would change in production. Timebox: 45–60 minutes.

## Additional Material 
For readers looking for additional AI engineering interview material, see the AI Engineer Interview Playbook : https://tobiweissmann.gumroad.com/l/dhzzi
