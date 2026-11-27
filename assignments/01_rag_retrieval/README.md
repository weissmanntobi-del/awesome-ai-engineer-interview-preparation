# Rag Retrieval

## Requirements
Implement tenant-scoped lexical retrieval with deterministic ranking. Return IDs with positive token overlap, highest overlap first, ties by ID. Reject negative k. This is a lexical baseline, not semantic RAG.

## Exercise
Implement `starter.py` before studying `solution.py`. Run `python test_solution.py` from this directory. To test your implementation, change the import in the test file from `solution` to `starter`.

## Interview extension
Use an inverted index and enforce document-level ACLs.

Explain time and space complexity, failure behavior, and what would change in production. Timebox: 45–60 minutes.

## Additional Material 
For readers looking for additional AI engineering interview material, see the AI Engineer Interview Playbook : https://tobiweissmann.gumroad.com/l/dhzzi
