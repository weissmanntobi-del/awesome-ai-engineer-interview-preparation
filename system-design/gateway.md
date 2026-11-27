# Multi-provider inference gateway

```mermaid
flowchart LR
 U[Clients] --> A[Authentication and quotas]
 A --> Q[Admission control]
 Q --> R[Model router]
 R --> P[Primary provider]
 R --> F[Fallback provider]
 P --> S[Streaming response]
 F --> S
 S --> U
 R --> T[Metrics and cost ledger]
 S --> T
```

## Discussion
Discuss deadlines, rate limits, fallback compatibility, time to first token, cost attribution and circuit breakers. Do not silently restart a partially delivered stream.

## Practice
Explain the request path, failure modes, scaling bottlenecks, observability and security controls. State assumptions and trade-offs before proposing capacity targets.
