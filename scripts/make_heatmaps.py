"""Generate heatmaps from results/results.csv for report figures."""

from __future__ import annotations

from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd

matplotlib.use("Agg")


def main() -> None:
    results_path = Path("results/results.csv")
    if not results_path.exists():
        raise SystemExit("results/results.csv not found. Run the tournament first.")

    df = pd.read_csv(results_path)
    metrics = {
        "p1_mean": "Mean payoff (player 1)",
        "p1_coop_rate": "Cooperation rate (player 1)",
    }

    out_dir = Path("results")
    out_dir.mkdir(exist_ok=True)

    for col, title in metrics.items():
        pivot = df.pivot(index="strategy1", columns="strategy2", values=col)
        fig, ax = plt.subplots(figsize=(6, 5))
        cax = ax.imshow(pivot.values, cmap="viridis", aspect="auto")
        ax.set_xticks(range(len(pivot.columns)))
        ax.set_yticks(range(len(pivot.index)))
        ax.set_xticklabels(pivot.columns, rotation=45, ha="right")
        ax.set_yticklabels(pivot.index)
        ax.set_title(title)
        fig.colorbar(cax, ax=ax, fraction=0.046, pad=0.04)

        for i in range(pivot.shape[0]):
            for j in range(pivot.shape[1]):
                ax.text(
                    j,
                    i,
                    f"{pivot.values[i, j]:.2f}",
                    ha="center",
                    va="center",
                    color="white",
                    fontsize=7,
                )

        outfile = out_dir / f"heatmap_{col}.png"
        plt.tight_layout()
        fig.savefig(outfile, dpi=200)
        plt.close(fig)
        print(f"Saved {outfile}")


if __name__ == "__main__":
    main()
