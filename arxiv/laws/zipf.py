from collections import Counter
import numpy as np

def zipf_first_law(tokens: list[str]) -> list[dict]:
    freq = Counter(tokens)
    ranked = sorted(freq.items(), key=lambda x: x[1], reverse=True)

    results = []
    for rank, (word, frequency) in enumerate(ranked, start=1):
        results.append({
            "rank": rank,
            "word": word,
            "frequency": frequency,
            "f_r": frequency * rank,
        })

    return results

def zipf_check(results: list[dict]) -> dict:
    ranks = np.array([r["rank"] for r in results])
    freqs = np.array([r["frequency"] for r in results])

    slope, intercept = np.polyfit(np.log(ranks), np.log(freqs), 1)
    return {"slope": round(slope, 3), "intercept": round(intercept, 3)}