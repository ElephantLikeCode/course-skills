"""Fit and evaluate a small classifier from scratch on deterministic synthetic data."""
import json

TRAIN = [(-2, 0), (-1, 0), (0, 0), (1, 1), (2, 1), (3, 1)]
V2 = [(-2, 0), (0, 0), (1, 1), (2, 0), (3, 1)]


def score(rows, threshold):
    return sum(int(x >= threshold) == truth for x, truth in rows)


def fit(rows):
    candidates = range(min(x for x, _ in rows), max(x for x, _ in rows) + 2)
    return min(candidates, key=lambda t: (-score(rows, t), t))


if __name__ == "__main__":
    threshold = fit(TRAIN)
    hits = score(V2, threshold)
    print(json.dumps({"split": "V2", "fit_rows": len(TRAIN), "threshold": threshold,
                      "correct": hits, "total": len(V2), "accuracy": hits / len(V2)}))
