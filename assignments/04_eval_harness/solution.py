def evaluate(rows: list[tuple[str, str, set[str], set[str]]]) -> dict[str, float]:
    if not rows or any(not relevant for _, _, relevant, _ in rows):
        raise ValueError("evaluation requires labeled examples")
    matches = sum(expected.strip().casefold() == actual.strip().casefold() for expected, actual, _, _ in rows)
    recall = sum(len(relevant & retrieved) / len(relevant) for _, _, relevant, retrieved in rows)
    return {"exact_match": matches / len(rows), "recall": recall / len(rows)}
