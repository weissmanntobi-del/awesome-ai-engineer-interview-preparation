# Awesome AI Engineer Interview Preparation

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/) ![Practice](https://img.shields.io/badge/Interview%20questions-30-blue) ![Assignments](https://img.shields.io/badge/Python%20assignments-5-blue)

A free, hands-on preparation resource for AI Engineers, Applied AI Engineers and Forward Deployed Engineers. Learn to build, evaluate, debug and design reliable AI applications — not just memorize terminology.

## Start here

- [14-day preparation roadmap](roadmap/14-day-plan.md)
- [30 interview questions](questions/README.md) and [sample answers](questions/answers.md)
- Five Python exercises with starter code, reference implementations and tests:

| Assignment | Skills |
|---|---|
| [Tenant-scoped retrieval](assignments/01_rag_retrieval/) | Retrieval, isolation, ranking |
| [Retry client](assignments/02_retry_client/) | Error handling, backoff |
| [Bounded agent loop](assignments/03_agent_loop/) | State, termination |
| [Evaluation harness](assignments/04_eval_harness/) | Exact match, recall |
| [Idempotent tools](assignments/05_idempotent_tools/) | Deduplication, side effects |

## System design

- [Secure enterprise RAG](system-design/rag.md)
- [Bounded agent workflow](system-design/agent.md)
- [Multi-provider inference gateway](system-design/gateway.md)

## Run the assignments

Requires Python 3.10 or newer. No API keys, GPU or third-party dependencies are needed.

```bash
python run_tests.py
```

Each assignment has a README, starter, reference solution and runnable tests. Try the starter first. The solutions use local deterministic simulations; they are not production implementations or live model integrations.

## Further preparation (optional)

For readers looking for additional AI engineering interview material, see the [AI Engineer Interview Playbook](https://tobiweissmann.gumroad.com/l/dhzzi). The free exercises above are complete and do not require a purchase.

## Contributions

See [CONTRIBUTING.md](CONTRIBUTING.md). These are original practice exercises, not leaked or verified interview questions from any employer. No employer affiliation is implied.
