# Secure enterprise RAG

```mermaid
flowchart LR
 U[User] --> A[API and authentication]
 A --> R[ACL filtered retrieval]
 R --> V[(Versioned document index)]
 R --> K[Reranker]
 K --> P[Prompt assembly]
 P --> M[Model]
 M --> G[Evidence and output checks]
 G --> U
 A --> T[Redacted telemetry]
 G --> T
```

## Discussion
Discuss tenant isolation, retrieval recall, citations, abstention and index rollback. Ingestion must assign trusted tenant metadata; authorization is enforced outside the model.

## Practice
Explain the request path, failure modes, scaling bottlenecks, observability and security controls. State assumptions and trade-offs before proposing capacity targets.
