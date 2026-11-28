"""Replot baseline convergence with a tighter y-axis from saved samples."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

parser = argparse.ArgumentParser()
parser.add_argument("--dependency-directory", type=Path)
args = parser.parse_args()
if args.dependency_directory:
    sys.path.insert(0, str(args.dependency_directory))

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
samples = ROOT / "results/completion-times.csv"
provenance = json.loads((ROOT / "results/completion-cdf-provenance.json").read_text())
assert hashlib.sha256(samples.read_bytes()).hexdigest() == provenance["samples_sha256"]
data = np.genfromtxt(samples, delimiter=",", names=True, dtype=int)
values = data["uniform_seed2026"].astype(float)
assert len(values) == 2000 and np.isclose(values.mean(), 1194.72)
n = np.arange(1, len(values) + 1)
running_mean = np.cumsum(values) / n
running_variance = np.full(len(values), np.nan)
running_variance[1:] = (np.cumsum(values**2)[1:] - n[1:] * running_mean[1:]**2) / (n[1:] - 1)
half_width = 1.96 * np.sqrt(running_variance / n)

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(n, running_mean, label="Running mean")
ax.fill_between(n, running_mean - half_width, running_mean + half_width, alpha=0.2, label="Approx. 95% CI for mean")
ax.set(xlabel="Number of simulations", ylabel="Expected packs", title="Monte Carlo convergence", ylim=(1100, 1300))
ax.legend()
fig.tight_layout()
output = ROOT.parents[1] / "src/assets/writing/pokemon-coupon-collector/convergence-confidence-zoom.png"
fig.savefig(output, dpi=200)
plt.close(fig)
print(f"Saved convergence plot with y-axis 1100–1300 from all {len(values)} unchanged samples.")
