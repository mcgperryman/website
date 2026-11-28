"""Primary article experiment: uniform versus all 30 observed Classic counts.

Keep the supplied notebook's Python Random pack-generation algorithm, slot
probabilities, independent draws, and 196-card target. The original notebook
is a historical source; its imputation function and old results are not used.
Run generate_completion_cdf.py to save both samples, summaries, and figures.
The former, separate NumPy experiment is retained under results/archive/.
"""
import ast
import json
import math
from pathlib import Path
from random import Random

import numpy as np

ROOT = Path(__file__).resolve().parent


def load_classic_counts():
    source = json.loads((ROOT / "classic-collection-counts.json").read_text(encoding="utf-8"))
    counts = source["counts"]
    assert len(counts) == 30 and all(type(count) is int and count > 0 for count in counts.values())
    assert len(set(counts)) == 30
    assert sum(counts.values()) == source["classic_collection_hits"] == 1705
    assert source["tracked_packs"] == 16760
    return source


def classic_weights():
    """Estimated probabilities conditional on obtaining a Classic card."""
    source = load_classic_counts()
    weights = np.array(list(source["counts"].values()), dtype=float) / source["classic_collection_hits"]
    assert np.isclose(weights.sum(), 1) and (weights > 0).all()
    return weights


def load_notebook_model():
    """Read inspected definitions only; never execute notebook experiments.

    Cell 9's old counts and make_classic_weights are deliberately excluded.
    The CC pack adapter still consumes the same RNG draws as the notebook.
    """
    notebook = json.loads((ROOT / "simulation.ipynb").read_text(encoding="utf-8"))
    namespace = {"np": np, "Random": Random}
    for index in (0, 2, 9):
        tree = ast.parse("".join(notebook["cells"][index]["source"]))
        definitions = [node for node in tree.body if (
            index != 9 and isinstance(node, (ast.FunctionDef, ast.Assign))
        ) or (
            index == 9 and isinstance(node, ast.FunctionDef)
            and node.name in {"open_pack_cc_model", "simulate_one_collection_cc", "run_cc_model"}
        )]
        exec(compile(ast.Module(body=definitions, type_ignores=[]), f"simulation.ipynb:cell{index}", "exec"), namespace)
    assert sum(namespace["CARD_COUNTS"].values()) == 196
    assert namespace["CARD_COUNTS"]["Classic Collection"] == 30
    assert "make_classic_weights" not in namespace
    return namespace


def run_models(runs=2000):
    model = load_notebook_model()
    uniform = model["run_cc_model"](runs, classic_weights=None, seed=2026)
    nonuniform = model["run_cc_model"](runs, classic_weights=classic_weights(), seed=2027)
    return uniform, nonuniform


def summary(samples):
    n = len(samples)
    mean = float(np.mean(samples))
    variance = float(np.var(samples, ddof=1))
    sd = math.sqrt(variance)
    se = sd / math.sqrt(n)
    return {
        "runs": n,
        "mean": mean,
        "sample_variance": variance,
        "sample_standard_deviation": sd,
        "median": float(np.median(samples)),
        "p90": float(np.percentile(samples, 90, method="linear")),
        "standard_error_mean": se,
        "approximate_95_percent_mc_interval_for_mean": [mean - 1.96 * se, mean + 1.96 * se],
    }


def comparison(uniform, nonuniform):
    """Independent-stream normal intervals; percentages use the delta method."""
    u, v = summary(uniform), summary(nonuniform)
    difference = v["mean"] - u["mean"]
    se = math.hypot(u["standard_error_mean"], v["standard_error_mean"])
    interval = [difference - 1.96 * se, difference + 1.96 * se]
    percent = 100 * difference / u["mean"]
    percent_se = 100 * math.sqrt(
        v["standard_error_mean"] ** 2 / u["mean"] ** 2
        + v["mean"] ** 2 * u["standard_error_mean"] ** 2 / u["mean"] ** 4
    )
    return {
        "mean_difference_packs": difference,
        "standard_error_difference": se,
        "approximate_95_percent_mc_interval_for_difference": interval,
        "percent_increase": percent,
        "approximate_95_percent_mc_interval_for_percent_increase": [percent - 1.96 * percent_se, percent + 1.96 * percent_se],
        "normal_statistic_difference": difference / se,
        "difference_interval_excludes_zero": interval[0] > 0 or interval[1] < 0,
        "method": "Independent-stream normal approximation for the difference; first-order delta method for the percentage. Input frequencies are treated as fixed.",
    }


def empirical_cdf(samples):
    """Exact right-continuous empirical CDF, grouped only at tied observations."""
    values, counts = np.unique(samples, return_counts=True)
    fractions = np.cumsum(counts) / len(samples)
    assert (samples > 0).all() and np.all(np.diff(fractions) >= 0) and fractions[-1] == 1
    assert np.array_equal(np.searchsorted(np.sort(samples), values, side="right"), np.cumsum(counts))
    return np.r_[0, values], np.r_[0, fractions]


def count_diagnostics():
    source = load_classic_counts()
    expected = source["classic_collection_hits"] / 30
    statistic = sum((count - expected) ** 2 / expected for count in source["counts"].values())
    # Q(29/2, statistic/2), using the half-integer gamma recurrence.
    z = statistic / 2
    p_value = math.erfc(math.sqrt(z))
    for k in range(14):
        a = k + 0.5
        p_value += math.exp(a * math.log(z) - z - math.lgamma(a + 1))
    return {
        "cards": 30, "hits": 1705, "tracked_packs": 16760,
        "expected_count_under_uniformity": expected,
        "chi_squared": statistic, "degrees_of_freedom": 29,
        "asymptotic_p_value": p_value,
        "test_assumptions": "Independent hits sharing a categorical distribution; null probability 1/30 for each Classic card.",
    }
