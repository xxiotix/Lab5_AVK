import numpy as np

def heaps_law(tokens: list[str]) -> list[dict]:
    step = 1000
    seen = set()
    results = []

    for i, token in enumerate(tokens, start=1):
        seen.add(token)
        if i % step == 0:
            results.append({"n": i, "v": len(seen)})

    if not results or results[-1]["n"] != len(tokens):
        results.append({"n": len(tokens), "v": len(seen)})

    return results

def heaps_check(results: list[dict]) -> dict:
    ns = np.array([r["n"] for r in results])
    vs = np.array([r["v"] for r in results])

    slope, intercept = np.polyfit(np.log(ns), np.log(vs), 1)
    K = np.exp(intercept)
    return {"beta": round(slope, 3), "K": round(K, 3)}