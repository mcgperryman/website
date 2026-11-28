"""Review the complete 30-card table without changing the article or notebook.

Reuse the notebook's pack generator with full observed conditional weights.
Keep the original rarity rates, sample count, and nonuniform seed. Historical
uniform and imputed-model samples are hash-checked and retained unchanged.
Requires the same NumPy installation as generate_completion_cdf.py.
"""
import argparse
import ast
import hashlib
import json
import math
from pathlib import Path
from random import Random
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--dependency-directory", type=Path)
args = parser.parse_args()
if args.dependency_directory:
    sys.path.insert(0, str(args.dependency_directory))

import numpy as np

ROOT = Path(__file__).resolve().parent


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def summarise(samples):
    mean = float(np.mean(samples))
    sd = float(np.std(samples, ddof=1))
    half_width = 1.96 * sd / math.sqrt(len(samples))
    return {
        "runs": len(samples),
        "mean": mean,
        "sample_standard_deviation": sd,
        "median": float(np.median(samples)),
        "p90": float(np.percentile(samples, 90)),
        "approximate_95_percent_mc_interval_for_mean": [mean - half_width, mean + half_width],
    }


def main():
    counts_path = ROOT / "classic-collection-counts.json"
    source = json.loads(counts_path.read_text(encoding="utf-8"))
    counts = source["counts"]
    assert len(counts) == 30
    assert all(type(count) is int and count > 0 for count in counts.values())
    assert sum(counts.values()) == source["classic_collection_hits"] == 1705
    weights = np.array(list(counts.values()), dtype=float) / 1705
    assert np.isclose(weights.sum(), 1)

    notebook_path = ROOT / "simulation.ipynb"
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    namespace = {"np": np, "Random": Random}
    for index in (0, 2, 9):
        tree = ast.parse("".join(notebook["cells"][index]["source"]))
        definitions = [node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.Assign))]
        exec(compile(ast.Module(body=definitions, type_ignores=[]), f"simulation.ipynb:cell{index}", "exec"), namespace)
    previous_counts = namespace["OBSERVED_CC_COUNTS"]
    assert len(previous_counts) == 11 and sum(previous_counts.values()) == 668
    assert all(counts[name] == count for name, count in previous_counts.items())
    newly_recorded = {name: count for name, count in counts.items() if name not in previous_counts}
    assert len(newly_recorded) == 19 and sum(newly_recorded.values()) == 1037

    historical_path = ROOT / "results/archive/imputed-completion-times.csv"
    historical_provenance = json.loads((ROOT / "results/archive/imputed-completion-cdf-provenance.json").read_text(encoding="utf-8"))
    assert sha256(historical_path) == historical_provenance["samples_sha256"]
    assert sha256(notebook_path) == historical_provenance["notebook_sha256"]
    historical = np.genfromtxt(historical_path, delimiter=",", names=True, dtype=int)
    uniform = historical["uniform_seed2026"]
    partial = historical["partial_seed2027"]
    assert len(uniform) == len(partial) == 2000
    assert np.isclose(uniform.mean(), 1194.72, rtol=0, atol=1e-9)
    assert np.isclose(partial.mean(), 1271.8085, rtol=0, atol=1e-9)

    print("Verified all 30 counts: 1,705 hits; no imputation required.", flush=True)
    print("Running 2,000 full-count collections using notebook definitions, seed 2027...", flush=True)
    full = namespace["run_cc_model"](2000, classic_weights=weights, seed=2027)
    assert len(full) == 2000 and (full >= 1).all()
    output = ROOT / "results/full-count-completion-times.csv"
    np.savetxt(output, full, delimiter=",", fmt="%d", header="full_counts_seed2027", comments="")

    expected = 1705 / 30
    chi_squared = sum((count - expected) ** 2 / expected for count in counts.values())
    # Chi-square survival for df=29: Q(14.5, x/2), using the exact half-integer
    # incomplete-gamma recurrence starting at Q(0.5, z)=erfc(sqrt(z)).
    z = chi_squared / 2
    p_value = math.erfc(math.sqrt(z))
    for k in range(14):
        a = k + 0.5
        p_value += math.exp(a * math.log(z) - z - math.lgamma(a + 1))

    report = {
        "source_url": source["source_url"],
        "counts_sha256": sha256(counts_path),
        "notebook_sha256": sha256(notebook_path),
        "historical_samples_sha256": sha256(historical_path),
        "full_count_samples_sha256": sha256(output),
        "model": {
            "target_cards": 196,
            "excluded": "Three RGB Mews",
            "classic_collection_slot_probability": 0.1015,
            "conditional_classic_weights": "Each of all 30 recorded counts divided by 1705; no imputation",
            "card_index_order": list(counts),
            "definition_cells_zero_based": [0, 2, 9],
            "seed": 2027,
            "other_rarity_probabilities": "Unchanged notebook assumptions",
            "uncertainty_note": "MC intervals condition on estimated weights; they exclude uncertainty in the input frequencies and collation assumptions.",
        },
        "count_review": {
            "cards": len(counts),
            "hits": sum(counts.values()),
            "tracked_packs": source["tracked_packs"],
            "expected_hits_per_card_under_uniformity": expected,
            "chi_squared": chi_squared,
            "degrees_of_freedom": 29,
            "asymptotic_p_value": p_value,
            "test_assumptions": "Independent Classic Collection hits with the same categorical distribution; uniform null fixed at 1/30 per card.",
            "previously_imputed_cards": newly_recorded,
            "previous_imputed_count_per_card": 1037 / 19,
        },
        "uniform_historical": summarise(uniform),
        "partial_historical": summarise(partial),
        "full_counts": summarise(full),
        "full_vs_uniform": {
            "mean_difference_packs": float(full.mean() - uniform.mean()),
            "percent_increase": float((full.mean() / uniform.mean() - 1) * 100),
        },
        "python": sys.version,
        "numpy": np.__version__,
        "article_updated": False,
        "original_notebook_modified": False,
    }
    report_path = ROOT / "results/classic-counts-review.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: report[key] for key in ("count_review", "uniform_historical", "partial_historical", "full_counts", "full_vs_uniform")}, indent=2))
    print(f"Review saved to {report_path}")


if __name__ == "__main__":
    main()
