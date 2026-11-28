"""Audit saved article results independently using only Python's stdlib."""
from bisect import bisect_right
import csv
import hashlib
import json
import math
from pathlib import Path
import re
import statistics
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parents[1]
RESULTS = ROOT / "results"


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def close(actual, expected):
    assert math.isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-9), (actual, expected)


def main():
    source = json.loads((ROOT / "classic-collection-counts.json").read_text(encoding="utf-8"))
    counts = source["counts"]
    assert len(counts) == 30 and sum(counts.values()) == 1705
    assert all(type(n) is int and n > 0 for n in counts.values())
    current = read_csv(RESULTS / "completion-times.csv")
    uniform = [int(row["uniform_seed2026"]) for row in current]
    nonuniform = [int(row["nonuniform_seed2027"]) for row in current]
    assert len(uniform) == len(nonuniform) == 2000
    assert all(x >= math.ceil(196 / 6) for x in uniform + nonuniform)
    historical = read_csv(RESULTS / "archive/imputed-completion-times.csv")
    preliminary = read_csv(RESULTS / "full-count-completion-times.csv")
    assert uniform == [int(row["uniform_seed2026"]) for row in historical]
    assert nonuniform == [int(row["full_counts_seed2027"]) for row in preliminary]

    report = json.loads((RESULTS / "comparison-summary.json").read_text(encoding="utf-8"))
    assert report == json.loads((PROJECT / "src/content/writing/pokemon-coupon-collector-results.json").read_text(encoding="utf-8"))
    assert report["classic_counts"] == [{"card": name, "count": count} for name, count in counts.items()]
    for name, values in (("uniform", uniform), ("nonuniform", nonuniform)):
        mean, variance = statistics.mean(values), statistics.variance(values)
        sd = math.sqrt(variance)
        se = sd / math.sqrt(len(values))
        checked = report[name]
        assert checked["runs"] == len(values)
        for field, expected in (("mean", mean), ("sample_variance", variance),
                                ("sample_standard_deviation", sd), ("standard_error_mean", se),
                                ("median", statistics.median(values)),
                                ("p90", statistics.quantiles(values, n=10, method="inclusive")[8])):
            close(checked[field], expected)
        for actual, expected in zip(checked["approximate_95_percent_mc_interval_for_mean"], [mean - 1.96 * se, mean + 1.96 * se]):
            close(actual, expected)
    difference = statistics.mean(nonuniform) - statistics.mean(uniform)
    se = math.sqrt(statistics.variance(uniform) / 2000 + statistics.variance(nonuniform) / 2000)
    percent = difference / statistics.mean(uniform) * 100
    comp = report["comparison"]
    close(comp["mean_difference_packs"], difference)
    close(comp["percent_increase"], percent)
    for actual, expected in zip(comp["approximate_95_percent_mc_interval_for_difference"], [difference - 1.96 * se, difference + 1.96 * se]):
        close(actual, expected)
    percent_se = 100 * math.sqrt(statistics.variance(nonuniform) / 2000 / statistics.mean(uniform) ** 2
                                + statistics.mean(nonuniform) ** 2 * statistics.variance(uniform) / 2000 / statistics.mean(uniform) ** 4)
    for actual, expected in zip(comp["approximate_95_percent_mc_interval_for_percent_increase"], [percent - 1.96 * percent_se, percent + 1.96 * percent_se]):
        close(actual, expected)
    assert comp["approximate_95_percent_mc_interval_for_difference"][0] > 0
    expected_count = 1705 / 30
    close(report["count_diagnostics"]["chi_squared"], sum((n - expected_count) ** 2 / expected_count for n in counts.values()))
    assert report["assumptions"]["classic_collection_rarity_probability"] == 0.1015

    cdf = read_csv(RESULTS / "completion-ecdf.csv")
    assert [int(row["packs_opened"]) for row in cdf] == sorted({0, *uniform, *nonuniform})
    for values, key in ((uniform, "uniform_cdf"), (nonuniform, "nonuniform_cdf")):
        ordered = sorted(values)
        for row in cdf:
            close(float(row[key]), bisect_right(ordered, int(row["packs_opened"])) / 2000)
        assert float(cdf[0][key]) == 0 and float(cdf[-1][key]) == 1

    histogram = read_csv(RESULTS / "comparison-histogram.csv")
    assert len(histogram) == 40
    edges = [float(row["bin_left"]) for row in histogram] + [float(histogram[-1]["bin_right"])]
    assert all(float(row["bin_right"]) == edges[i + 1] for i, row in enumerate(histogram))
    assert edges[0] <= min(uniform + nonuniform) and edges[-1] >= max(uniform + nonuniform)
    for values, prefix in ((uniform, "uniform"), (nonuniform, "nonuniform")):
        bins = [0] * 40
        for value in values:
            bins[min(bisect_right(edges, value) - 1, 39)] += 1
        assert bins == [int(row[f"{prefix}_count"]) for row in histogram]
        for i, row in enumerate(histogram):
            close(float(row[f"{prefix}_density"]), bins[i] / (2000 * (edges[i + 1] - edges[i])))
        close(sum(float(row[f"{prefix}_density"]) * (edges[i + 1] - edges[i]) for i, row in enumerate(histogram)), 1)

    provenance = json.loads((RESULTS / "completion-cdf-provenance.json").read_text(encoding="utf-8"))
    files = {RESULTS / "completion-times.csv": provenance["samples_sha256"],
             ROOT / "simulation.ipynb": provenance["notebook_sha256"],
             ROOT / "classic-collection-counts.json": provenance["counts_sha256"],
             ROOT / "pokemon_nonuniform_experiment.py": provenance["simulation_code_sha256"],
             ROOT / "generate_completion_cdf.py": provenance["plot_code_sha256"]}
    assets = PROJECT / "src/assets/writing/pokemon-coupon-collector"
    files.update({assets / name: value for name, value in provenance["figure_sha256"].items()})
    files.update({assets / name: value for name, value in provenance["unchanged_baseline_figures_sha256"].items()})
    files.update({RESULTS / name: value for name, value in provenance["plot_data_sha256"].items()})
    for path, expected in files.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, path
    for stem in ("completion-cdf", "model-comparison"):
        for suffix in ("", "-mobile"):
            svg = ET.parse(assets / f"{stem}{suffix}.svg")
            assert "Nonuniform model (all 30 counts)" in " ".join(svg.getroot().itertext())

    article = (PROJECT / "src/content/writing/pokemon-coupon-collector.md").read_text(encoding="utf-8")
    protected = article[article.index("## The Classical Coupon Collector Problem"):article.index("## Monte Carlo")]
    assert hashlib.sha256(protected.encode()).hexdigest() == "f403989961bc300b6d64a23edf02b843cd25e9367886e2e0c919e4dbfc9e4b46"
    assert article.count("```math") == 61
    assert not re.search(r"6\.45|1,27[12]|1271\.8|partially nonuniform|partial.data|imput", article, re.I)
    for name in ("uniform", "nonuniform"):
        stats = report[name]
        for field, places in (("mean", 2), ("sample_standard_deviation", 2), ("sample_variance", 1), ("median", 1), ("p90", 1)):
            assert f"{stats[field]:,.{places}f}" in article
        assert "–".join(f"{x:,.2f}" for x in stats["approximate_95_percent_mc_interval_for_mean"]) in article
    assert f"{percent:.2f}%" in article and f"{difference:.2f} packs" in article
    for field, suffix in (("approximate_95_percent_mc_interval_for_difference", ""), ("approximate_95_percent_mc_interval_for_percent_increase", "%")):
        assert "–".join(f"{x:.2f}{suffix}" for x in comp[field]) in article
    print("PASS: counts, both saved samples, all moments/quantiles/intervals, exact ECDFs, common-bin histogram densities, figure hashes, source hashes, article values, and unchanged derivation/baseline figures.")


if __name__ == "__main__":
    main()
