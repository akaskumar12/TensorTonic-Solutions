def precision_recall_at_k(recommended: list, relevant: list, k: int) -> list[float]:
    top_k = recommended[:k]

    rel = set(relevant)

    hits  = len(set(top_k) & rel)

    precision = hits / k if k > 0 else 0.0

    recall = hits / len(rel) if rel else 0.0

    return [precision, recall]