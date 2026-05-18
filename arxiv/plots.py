import numpy as np
import matplotlib.pyplot as plt


def plot_zipf(results: list[dict], slope: float, title: str = "Закон Ципфа") -> None:
    ranks = np.array([r["rank"] for r in results])
    freqs = np.array([r["frequency"] for r in results])

    intercept = np.mean(np.log(freqs) - slope * np.log(ranks))
    fit_line = np.exp(intercept + slope * np.log(ranks))

    plt.figure(figsize=(9, 5))
    plt.scatter(ranks, freqs, s=5, alpha=0.4, color="steelblue", label="слова")
    plt.plot(ranks, fit_line, color="crimson", linewidth=1.5,
             label=f"регресія (slope={slope})")

    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("Ранг (log)")
    plt.ylabel("Частота (log)")
    plt.title(title)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"plots/zipf_{'clean' if 'очищ' in title.lower() else 'raw'}.png", dpi=150)
    plt.show()


def plot_heaps(results: list[dict], beta: float, K: float, title: str = "Закон Хіпса") -> None:
    ns = np.array([r["n"] for r in results])
    vs = np.array([r["v"] for r in results])

    fit_line = K * np.power(ns, beta)

    plt.figure(figsize=(9, 5))
    plt.scatter(ns, vs, s=5, alpha=0.4, color="seagreen", label="дані")
    plt.plot(ns, fit_line, color="crimson", linewidth=1.5,
             label=f"V = {K:.1f} · N^{beta}")

    plt.xlabel("Об'єм тексту N")
    plt.ylabel("Розмір словника V")
    plt.title(title)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"plots/heaps_{'clean' if 'очищ' in title.lower() else 'raw'}.png", dpi=150)
    plt.show()