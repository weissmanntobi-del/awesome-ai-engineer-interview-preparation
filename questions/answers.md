# Sample answers

## 1. Why does attention become expensive with long prompts?

Full self-attention computes pairwise token interactions, typically O(n²) compute during prefill. KV caching avoids recomputing past keys and values during decoding but consumes memory. Consider chunking, efficient attention and context limits.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 2. Temperature versus top-p?

Temperature rescales logits; top-p restricts sampling to a probability mass. Lower temperature often improves consistency but does not guarantee correctness. Tune against task-specific evals.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 3. When would you choose fine-tuning over RAG?

Use RAG for changing or private knowledge and citations; fine-tuning for behavior, style or task adaptation. Combine when needed and compare held-out accuracy, cost and latency.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 4. What is the difference between prefill and decoding?

Prefill processes prompt tokens in parallel; decoding generates tokens sequentially using cached KV states. Measure time to first token separately from inter-token latency.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 5. How do you manage context windows?

Budget system, user, retrieved and output tokens separately; truncate or summarize low-priority history and preserve provenance. Test long-context degradation.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 6. How would you chunk enterprise documents?

Preserve semantic boundaries, headings and metadata; tune overlap and size with retrieval recall and answer accuracy. Handle tables and versioning explicitly.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 7. When is hybrid search useful?

Dense search handles semantic similarity while lexical search captures exact identifiers. Fuse ranks, optionally rerank, and measure recall@k and latency.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 8. How do you prevent cross-tenant retrieval?

Derive tenant identity from authenticated context, enforce ACL filters before retrieval, partition caches and test adversarial cross-tenant requests.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 9. How do you diagnose hallucinations in RAG?

Separate retrieval misses, irrelevant context and generation errors. Inspect evidence, measure retrieval recall and groundedness, and enable abstention when evidence is weak.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 10. How do you update an index without downtime?

Build a versioned index, validate completeness and retrieval quality, atomically switch an alias, and retain the previous version for rollback.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 11. When is a workflow preferable to an agent?

Choose deterministic workflows for stable steps and predictable control; use agents for open-ended decisions. Bound tools, time and cost in either case.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 12. How do you prevent infinite tool loops?

Set step and time budgets, detect repeated state/action pairs, and terminate or escalate on no progress. Log each transition.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 13. How do you safely execute side-effecting tools?

Validate arguments, enforce authorization server-side, require approval for sensitive actions, and use durable idempotency keys and reconciliation.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 14. What should agent checkpoints contain?

Persist workflow ID, state, step, tool results and pending actions with versioning. Resume without replaying completed side effects.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 15. How do you handle untrusted tool output?

Treat tool results as data rather than instructions, constrain permissions, validate structured outputs and require policy checks before actions.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 16. How would you build a RAG evaluation dataset?

Sample realistic queries including unanswerable and adversarial cases; annotate evidence and expected answers, split by document or topic, and track regressions.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 17. What are limitations of LLM-as-judge?

Judges can exhibit position, verbosity and model-family bias. Calibrate against human labels, randomize order, and report agreement and uncertainty.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 18. How do you evaluate an agent?

Measure task success, tool correctness, policy violations, steps, cost and latency; replay deterministic fixtures and use sandboxed end-to-end scenarios.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 19. What is a release gate for a new model?

Define quality and safety thresholds before testing; compare on held-out slices and latency/cost budgets, then canary with rollback criteria.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 20. How do you detect production quality drift?

Monitor input distribution, sampled human feedback, abstention, retrieval and task outcomes. Compare against a baseline and investigate by slice.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 21. How do you handle provider 429 responses?

Respect Retry-After where present, use bounded exponential backoff with jitter and admission control. Avoid retry storms and unsafe repeated side effects.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 22. How do you design model fallback?

Route only on eligible failures to compatible providers, preserving policy and deadlines. Validate output contracts and track quality and cost separately.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 23. How do you reduce inference cost?

Measure tokens and cost per successful task, shorten prompts, cache safely, route simple tasks to smaller models and batch when latency permits.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 24. How do you measure streaming latency?

Record request start, first token, inter-token intervals and completion. Report percentile distributions, cancellations and timeout rates.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 25. What should an AI trace contain?

Correlation ID, model/version, retrieval and tool spans, timing, token usage and error category. Redact sensitive content and control access and retention.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 26. How do you mitigate prompt injection?

Separate trusted instructions from untrusted content, enforce tool permissions outside the model, validate outputs and test indirect injection. No prompt alone guarantees safety.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 27. How do you implement bounded concurrency?

Use a semaphore or worker pool with a bounded queue, deadlines and cancellation. Track queue time and avoid creating unbounded pending work.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 28. How do you protect sensitive data in logs?

Minimize fields, redact secrets and PII, restrict access, set retention and test redaction. Avoid logging raw prompts by default.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 29. Why is idempotency important in AI workflows?

Retries can duplicate external effects. Store a scoped key and request fingerprint atomically, replay the prior result, reject conflicting payloads and reconcile unknown outcomes.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.

## 30. How would you debug rising p95 latency?

Segment by model, tenant and request size; inspect queue, retrieval, prefill and decoding spans. Reproduce the bottleneck, mitigate and verify against the baseline.

**Follow-up:** Explain a concrete failure mode and how you would test or measure your proposed solution.
