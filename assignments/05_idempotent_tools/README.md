# Idempotent Tools

## Requirements
Implement an in-memory sequential tool executor. Cache successful results by tenant and key; reject reuse with a different JSON payload. Failed calls are not cached. This is not a durable or concurrent exactly-once guarantee.

## Exercise
Implement `starter.py` before studying `solution.py`. Run `python test_solution.py` from this directory. To test your implementation, change the import in the test file from `solution` to `starter`.

## Interview extension
Use a durable atomic claim, downstream idempotency and reconciliation.

Explain time and space complexity, failure behavior, and what would change in production. Timebox: 45–60 minutes.

## Additional Material 
For readers looking for additional AI engineering interview material, see the AI Engineer Interview Playbook : https://tobiweissmann.gumroad.com/l/dhzzi
