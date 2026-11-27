# Agent Loop

## Requirements
Execute a deterministic step function until it returns None (success), repeats a state (loop), or exhausts the budget. States are hashable strings. Return status and number of calls.

## Exercise
Implement `starter.py` before studying `solution.py`. Run `python test_solution.py` from this directory. To test your implementation, change the import in the test file from `solution` to `starter`.

## Interview extension
Add durable checkpoints and human approval before side effects.

Explain time and space complexity, failure behavior, and what would change in production. Timebox: 45–60 minutes.

## Additional Material 
For readers looking for additional AI engineering interview material, see the AI Engineer Interview Playbook : https://tobiweissmann.gumroad.com/l/dhzzi
