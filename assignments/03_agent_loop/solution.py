def run_agent(initial: str, step, budget: int) -> tuple[str, int]:
    if budget < 0:
        raise ValueError("negative budget")
    state = initial
    seen = set()
    for i in range(budget):
        if state in seen:
            return "loop", i
        seen.add(state)
        state = step(state)
        if state is None:
            return "done", i + 1
        if state in seen:
            return "loop", i + 1
    return "budget", budget
