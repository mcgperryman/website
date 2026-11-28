"""Run the complete-count article comparison and regenerate affected figures.

The baseline is reproduced and compared observation-for-observation against
the archived notebook reproduction. Original notebook/baseline figures stay
unchanged. --from-saved-results verifies hashes and replots without simulation.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--dependency-directory", type=Path)
parser.add_argument("--from-saved-results", action="store_true")
args = parser.parse_args()
if args.dependency_directory:
    sys.path.insert(0, str(args.dependency_directory))

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator, PercentFormatter
from pokemon_nonuniform_experiment import (
    ROOT, comparison, count_diagnostics, empirical_cdf, load_classic_counts,
    run_models, summary,
)

RESULTS = ROOT / "results"
ASSETS = ROOT.parents[1] / "src/assets/writing/pokemon-coupon-collector"
SAMPLES = RESULTS / "completion-times.csv"
PROVENANCE = RESULTS / "completion-cdf-provenance.json"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def figure_style(mobile):
    return plt.rc_context({
        "font.family": "sans-serif",
        "font.sans-serif": ["Inter", "Arial", "DejaVu Sans"],
        "font.size": 12 if mobile else 13,
        "axes.labelsize": 13 if mobile else 15,
        "xtick.labelsize": 11 if mobile else 13,
        "ytick.labelsize": 11 if mobile else 13,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": "#999999", "axes.linewidth": 0.7,
        "path.simplify": False, "svg.fonttype": "none",
    })


def finish_axes(ax, mobile):
    ax.tick_params(axis="both", pad=7, length=3, color="#999999")
    ax.xaxis.set_major_locator(MaxNLocator(nbins=4 if mobile else 6, integer=True))
    ax.xaxis.labelpad = 8 if mobile else 12
    ax.yaxis.labelpad = 8 if mobile else 12
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#e5e5e5", linewidth=0.7)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.34 if mobile else -0.19),
              ncol=1 if mobile else 2, frameon=False,
              fontsize=11 if mobile else 13, handlelength=3, columnspacing=2, borderaxespad=0)


def save_figure(fig, name, mobile):
    stem = f"{name}{'-mobile' if mobile else ''}"
    fig.savefig(ASSETS / f"{stem}.png", dpi=300, transparent=True)
    fig.savefig(ASSETS / f"{stem}.svg", transparent=True)
    plt.close(fig)


def plot_cdf(uniform, nonuniform, *, mobile=False):
    """Render exact empirical steps; no smoothing, fitted CDF or extrapolation."""
    with figure_style(mobile):
        fig, ax = plt.subplots(figsize=(5.4, 3.4) if mobile else (9.6, 6), layout="constrained")
        for data, label, color, style in (
            (uniform, "Uniform model", "#111111", "-"),
            (nonuniform, "Nonuniform model (all 30 counts)", "#666666", "--"),
        ):
            x, y = empirical_cdf(data)
            ax.step(x, y, where="post", label=label, color=color, linestyle=style, linewidth=2.3)
            assert np.array_equal(y, np.searchsorted(np.sort(data), x, side="right") / len(data))
        ax.set(xlabel="Packs opened", ylabel="Probability of completion (%)",
               xlim=(0, max(uniform.max(), nonuniform.max())), ylim=(-0.005, 1.015), yticks=np.linspace(0, 1, 6))
        ax.yaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
        finish_axes(ax, mobile)
        save_figure(fig, "completion-cdf", mobile)


def histogram_data(uniform, nonuniform):
    edges = np.histogram_bin_edges(np.concatenate([uniform, nonuniform]), bins=40)
    u_counts, _ = np.histogram(uniform, bins=edges)
    v_counts, _ = np.histogram(nonuniform, bins=edges)
    assert u_counts.sum() == v_counts.sum() == 2000
    u_density = u_counts / (len(uniform) * np.diff(edges))
    v_density = v_counts / (len(nonuniform) * np.diff(edges))
    assert np.isclose(np.sum(u_density * np.diff(edges)), 1)
    assert np.isclose(np.sum(v_density * np.diff(edges)), 1)
    return edges, u_counts, v_counts, u_density, v_density


def plot_comparison(uniform, nonuniform, *, mobile=False):
    edges, _, _, u_density, v_density = histogram_data(uniform, nonuniform)
    with figure_style(mobile):
        fig, ax = plt.subplots(figsize=(5.4, 3.4) if mobile else (9.6, 6), layout="constrained")
        for data, expected, label, color, style in (
            (uniform, u_density, "Uniform model", "#111111", "-"),
            (nonuniform, v_density, "Nonuniform model (all 30 counts)", "#666666", "--"),
        ):
            plotted, used_edges, _ = ax.hist(data, bins=edges, density=True, histtype="step",
                                            label=label, color=color, linestyle=style, linewidth=2.1)
            assert np.array_equal(used_edges, edges) and np.allclose(plotted, expected, rtol=1e-12, atol=0)
        ax.set(xlabel="Packs to complete 196-card collection", ylabel="Empirical density (per pack)",
               xlim=(0, edges[-1]), ylim=(0, None))
        if mobile:
            ax.tick_params(axis="y", labelsize=10)
        finish_axes(ax, mobile)
        save_figure(fig, "model-comparison", mobile)


def save_plot_data(uniform, nonuniform):
    knots = np.unique(np.r_[0, uniform, nonuniform])
    cdfs = [np.searchsorted(np.sort(data), knots, side="right") / len(data) for data in (uniform, nonuniform)]
    np.savetxt(RESULTS / "completion-ecdf.csv", np.column_stack((knots, *cdfs)), delimiter=",",
               header="packs_opened,uniform_cdf,nonuniform_cdf", fmt=["%d", "%.17g", "%.17g"], comments="")
    edges, u_counts, v_counts, u_density, v_density = histogram_data(uniform, nonuniform)
    np.savetxt(RESULTS / "comparison-histogram.csv",
               np.column_stack((edges[:-1], edges[1:], u_counts, v_counts, u_density, v_density)),
               delimiter=",", header="bin_left,bin_right,uniform_count,nonuniform_count,uniform_density,nonuniform_density",
               fmt=["%.17g", "%.17g", "%d", "%d", "%.17g", "%.17g"], comments="")


def main():
    source = load_classic_counts()
    historical = RESULTS / "archive/imputed-completion-times.csv"
    historical_provenance = json.loads((RESULTS / "archive/imputed-completion-cdf-provenance.json").read_text(encoding="utf-8"))
    assert sha256(historical) == historical_provenance["samples_sha256"]
    assert sha256(ROOT / "simulation.ipynb") == historical_provenance["notebook_sha256"]
    original_uniform = np.genfromtxt(historical, delimiter=",", names=True, dtype=int)["uniform_seed2026"]
    if args.from_saved_results:
        saved = json.loads(PROVENANCE.read_text(encoding="utf-8"))
        assert saved["model"] == "complete-30-card-observed-frequencies"
        assert sha256(SAMPLES) == saved["samples_sha256"]
        assert sha256(ROOT / "classic-collection-counts.json") == saved["counts_sha256"]
        data = np.genfromtxt(SAMPLES, delimiter=",", names=True, dtype=int)
        uniform, nonuniform = data["uniform_seed2026"], data["nonuniform_seed2027"]
    else:
        print("Running 2,000 collections per model: uniform seed 2026; full-count seed 2027...", flush=True)
        uniform, nonuniform = run_models(2000)
    assert len(uniform) == len(nonuniform) == 2000
    assert np.array_equal(uniform, original_uniform), "Baseline RNG methodology or observations changed"
    preliminary = np.loadtxt(RESULTS / "full-count-completion-times.csv", skiprows=1, dtype=int)
    assert np.array_equal(nonuniform, preliminary), "Complete-count run differs from the documented preliminary run"
    assert (uniform > 0).all() and (nonuniform > 0).all()
    ASSETS.mkdir(parents=True, exist_ok=True)
    np.savetxt(SAMPLES, np.column_stack((uniform, nonuniform)), delimiter=",", fmt="%d",
               header="uniform_seed2026,nonuniform_seed2027", comments="")

    results = {
        "model": "complete-30-card-observed-frequencies",
        "seeds": {"uniform": 2026, "nonuniform": 2027},
        "assumptions": {"target_cards": 196, "excluded_rgb_mews": 3,
                        "classic_collection_rarity_probability": 0.1015,
                        "within_classic_probabilities": "Each observed count / 1705; all 30 cards",
                        "independence": "Independent slots and packs, as in the original notebook",
                        "percentile_method": "NumPy linear interpolation",
                        "uncertainty": "Monte Carlo intervals condition on the estimated input frequencies"},
        "uniform": summary(uniform), "nonuniform": summary(nonuniform),
        "comparison": comparison(uniform, nonuniform),
        "count_diagnostics": count_diagnostics(),
        "classic_counts": [{"card": card, "count": count} for card, count in source["counts"].items()],
    }
    if args.from_saved_results:
        assert results == json.loads((RESULTS / "comparison-summary.json").read_text(encoding="utf-8"))
    write_json(RESULTS / "comparison-summary.json", results)
    write_json(ROOT.parents[1] / "src/content/writing/pokemon-coupon-collector-results.json", results)
    save_plot_data(uniform, nonuniform)
    for mobile in (False, True):
        plot_cdf(uniform, nonuniform, mobile=mobile)
        plot_comparison(uniform, nonuniform, mobile=mobile)

    figures = [ASSETS / f"{stem}{suffix}.{extension}" for stem in ("completion-cdf", "model-comparison")
               for suffix in ("", "-mobile") for extension in ("png", "svg")]
    unchanged = {name: sha256(ASSETS / name) for name in (
        "baseline-histogram.png", "convergence-confidence.png", "convergence-confidence-zoom.png")}
    assert unchanged == {
        "baseline-histogram.png": "86b7466900ed8556b4a343c7ba98d311b4bd747e1bcbcf31c42291faefda830c",
        "convergence-confidence.png": "e76e4366f54f07c0ba7dd27afcbf0f1af9ddcfeb16011fd17bb5d61fbde1a665",
        "convergence-confidence-zoom.png": "d9fed128a3cb48eee8fa59a2dd2590b31b4cbda854dc1afc604cf298e3ed4789",
    }, "Baseline-only figures changed"
    provenance = {
        "model": results["model"], "notebook_sha256": sha256(ROOT / "simulation.ipynb"),
        "counts_sha256": sha256(ROOT / "classic-collection-counts.json"),
        "simulation_code_sha256": sha256(ROOT / "pokemon_nonuniform_experiment.py"),
        "plot_code_sha256": sha256(Path(__file__)),
        "definition_cells_zero_based": [0, 2, 9],
        "excluded_historical_definitions": ["OBSERVED_CC_COUNTS", "make_classic_weights"],
        "runs_per_model": 2000, "seeds": results["seeds"],
        "means": {"uniform": results["uniform"]["mean"], "nonuniform": results["nonuniform"]["mean"]},
        "baseline_matches_all_archived_observations": True,
        "nonuniform_matches_all_preliminary_observations": True,
        "samples_sha256": sha256(SAMPLES),
        "plot_data_sha256": {name: sha256(RESULTS / name) for name in ("completion-ecdf.csv", "comparison-histogram.csv")},
        "figure_sha256": {path.name: sha256(path) for path in figures},
        "unchanged_baseline_figures_sha256": unchanged,
        "python": sys.version, "numpy": np.__version__, "matplotlib": matplotlib.__version__,
        "cdf": "Exact right-continuous empirical CDF: count(T <= p) / 2000; no smoothing or extrapolation",
        "histogram": "40 common bins spanning both samples; counts / (2000 * bin width); each area is 1",
        "presentation": {"desktop_aspect_ratio": 1.6, "png_dpi": 300, "path_simplification": False},
    }
    write_json(PROVENANCE, provenance)
    manifest_path = ROOT / "article-assets-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["figures"] = [item for item in manifest["figures"] if item["file"] != "model-comparison.png"]
    manifest["generated_figures"] = {"generator": "generate_completion_cdf.py", "samples_sha256": sha256(SAMPLES),
                                    "files_sha256": provenance["figure_sha256"]}
    write_json(manifest_path, manifest)
    print(json.dumps({key: results[key] for key in ("uniform", "nonuniform", "comparison", "count_diagnostics")}, indent=2))
    print("Saved both samples, recalculated statistics, exact ECDFs, shared-bin histograms, and desktop/mobile figures.")


if __name__ == "__main__":
    main()
