# Bounded agent workflow

```mermaid
flowchart TD
 U[Request] --> S[Load workflow state]
 S --> B{Budget available?}
 B -->|No| E[Stop or escalate]
 B -->|Yes| M[Model plans next action]
 M --> D{Action authorized?}
 D -->|No| E
 D -->|Yes| H{Approval required?}
 H -->|Yes| P[Human approval]
 P -->|Rejected| E
 P -->|Approved| X[Idempotent tool executor]
 H -->|No| X
 X --> C[Persist result and checkpoint]
 C --> F{Task complete?}
 F -->|Yes| O[Return result]
 F -->|No| S
```

## Discussion
Discuss repeated states, durable checkpoints, policy checks, approval and unknown side-effect outcomes.

## Practice
Explain the request path, failure modes, scaling bottlenecks, observability and security controls. State assumptions and trade-offs before proposing capacity targets.
