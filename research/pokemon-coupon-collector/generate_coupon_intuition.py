"""Analytical illustration of waiting for a new coupon among 30 types.

Independent uniform draws with replacement; no simulation or empirical data.
Requires Matplotlib. Run with --dependency-directory if installed temporarily.
"""
import argparse
from pathlib import Path
import sys

parser = argparse.ArgumentParser()
parser.add_argument("--dependency-directory", type=Path)
args = parser.parse_args()
if args.dependency_directory:
    sys.path.insert(0, str(args.dependency_directory))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT.parents[1] / "src/assets/writing/pokemon-coupon-collector/coupon-intuition.png"


def main():
    n = 30
    stages = (0, 15, 29)
    waits = [n / (n - k) for k in range(n)]
    assert waits[0] == 1 and waits[15] == 2 and waits[-1] == 30
    assert all(right > left for left, right in zip(waits, waits[1:]))
    with plt.rc_context({"font.family": "sans-serif", "font.size": 11, "axes.spines.top": False, "axes.spines.right": False}):
        fig = plt.figure(figsize=(9, 7.3), layout="constrained")
        grid = fig.add_gridspec(2, 3, height_ratios=(1.3, 1.8))
        fig.suptitle("Why the last few coupons take longer", fontsize=17)
        positions = [(i % 6, -(i // 6)) for i in range(n)]
        for column, k in enumerate(stages):
            ax = fig.add_subplot(grid[0, column])
            ax.set_title(f"{k} of {n} types collected", fontsize=12, pad=12)
            for i, (x, y) in enumerate(positions):
                ax.scatter(x, y, s=65, facecolors="#111111" if i < k else "white", edgecolors="#111111", linewidths=0.9)
            probability = ("1", "1/2", "1/30")[column]
            missing = n - k
            ax.text(2.5, -5.05, f"{missing} still missing", ha="center", fontsize=11)
            ax.text(2.5, -6.15, f"Chance of a new type: {probability}", ha="center", fontsize=11)
            wait = int(waits[k])
            ax.text(2.5, -7.15, f"Mean wait: {wait} {'draw' if wait == 1 else 'draws'}", ha="center", fontsize=11, fontweight="bold")
            ax.set(xlim=(-0.8, 5.8), ylim=(-7.7, 0.8), aspect="equal")
            ax.axis("off")
        ax = fig.add_subplot(grid[1, :])
        ax.plot(range(n), waits, color="#111111", linewidth=1.7)
        ax.scatter(stages, [waits[k] for k in stages], color="#111111", s=30, zorder=3)
        ax.text(0.04, 0.85, r"$\Pr(\mathrm{new}\mid k)=(30-k)/30$" + "\n" + r"$\mathbb{E}[W_k]=30/(30-k)$", transform=ax.transAxes, fontsize=12, linespacing=1.8)
        ax.set(xlabel="Distinct coupon types already collected (k)", ylabel="Mean draws until the next new type", xlim=(-0.5, 29.5), ylim=(0, 32), xticks=[0, 5, 10, 15, 20, 25, 29], yticks=[1, 5, 10, 15, 20, 30])
        ax.grid(axis="y", color="#e5e5e5", linewidth=0.6)
        fig.supxlabel("Each dot is one coupon type: filled = collected, hollow = missing.\n30 equally likely types; independent draws with replacement. Exact expectations, not a simulated run.", fontsize=9, color="#555555")
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(OUTPUT, dpi=180)
        plt.close(fig)
    print(f"Saved analytical coupon collector figure: {OUTPUT}")


if __name__ == "__main__":
    main()
