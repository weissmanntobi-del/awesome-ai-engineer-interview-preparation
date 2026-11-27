import re

def retrieve(query: str, docs: list[tuple[str, str, str]], tenant: str, k: int = 3) -> list[str]:
    if k < 0:
        raise ValueError("negative k")
    tokens = set(re.findall(r"\w+", query.lower()))
    scored = []
    for doc_id, owner, content in docs:
        if owner == tenant:
            score = len(tokens & set(re.findall(r"\w+", content.lower())))
            if score:
                scored.append((-score, doc_id))
    return [doc_id for _, doc_id in sorted(scored)[:k]]
