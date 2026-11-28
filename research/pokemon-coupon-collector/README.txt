CURRENT ARTICLE EXPERIMENT

The current comparison uses all 30 counts in classic-collection-counts.json.
Each conditional Classic Collection weight is count / 1705. The overall
Classic rarity probability stays at 0.1015; all other pack assumptions match
the supplied notebook. The 196-card target excludes the three RGB Mews.

pokemon_nonuniform_experiment.py is the current simulation/statistics module.
It selectively loads the notebook's pack generator and CC sampling adapter,
excluding historical counts and the imputation function. It uses Python's
random.Random, preserving the baseline algorithm and RNG consumption.

Regenerate both models and every affected figure (requires numpy/matplotlib):
  python research/pokemon-coupon-collector/generate_completion_cdf.py

Replot the hash-verified saved results without rerunning the simulations:
  python research/pokemon-coupon-collector/generate_completion_cdf.py --from-saved-results

Independently audit the saved statistics/plot data using only the stdlib:
  python research/pokemon-coupon-collector/validate_article_results.py

An optional --dependency-directory PATH may point to an existing installation
of NumPy/Matplotlib. No website dependencies are required for generation.

The experiment uses 2000 collections per model, seeds 2026 (uniform) and
2027 (nonuniform), with Classic card indexes in the JSON table's order.
The full baseline sample is checked against the archived reproduction;
the nonuniform sample is checked against the preliminary full-count review.

CURRENT OUTPUTS

results/completion-times.csv: both models' 2000 individual completion times.
results/comparison-summary.json: recomputed means, unbiased sample variances,
SDs, medians, linear-interpolated 90th percentiles, MC intervals, difference,
percentage increase and count-test diagnostics. A generated copy under
src/content/writing/pokemon-coupon-collector-results.json supplies the page's
key findings and compact, complete count table.
results/completion-ecdf.csv: both exact empirical CDFs at every shared knot.
results/comparison-histogram.csv: common edges, counts and normalised densities.
results/completion-cdf-provenance.json: source/code/sample/figure hashes,
environment, seeds, method, and unchanged baseline-figure hashes.

Current affected assets are completion-cdf and model-comparison, in desktop
and mobile PNG/SVG forms under src/assets/writing/pokemon-coupon-collector/.
The baseline histogram and convergence assets remain byte-for-byte unchanged.
export_article_assets.py restores only baseline notebook figures and cannot
overwrite the current comparison with a historical notebook chart.

UNCERTAINTY

Intervals for means and their independent-stream difference use a normal
approximation. The percentage interval uses the first-order delta method.
They condition on estimated input frequencies and do not include input,
manufacturing/collation, or source-selection uncertainty. Percentiles use
NumPy's linear interpolation; no percentile confidence intervals are claimed.
The density-normalised histograms visualise a discrete sample and are not
exact theoretical PDFs. Empirical CDFs use right-continuous steps, no smoothing.

HISTORICAL MATERIALS (NOT CURRENT ARTICLE RESULTS)

The supplied simulation.ipynb is retained unchanged as the original research
record. Its cell 9/10 nonuniform code and saved output use the former partial
table and must not be presented as the current full-count model. Only its
selected model definitions are reused by the current simulation module.

results/archive/ holds the old imputed samples, provenance, comparison image,
and the separate original NumPy experiment. Their old values and terminology
are intentional historical records, not inputs to current nonuniform results.

review_classic_counts.py, results/classic-counts-review.json, and
results/full-count-completion-times.csv reproduce the preliminary review.
The review script reads archived imputed samples for its historical contrast.
The current article's authoritative statistics are comparison-summary.json.

The article is now included in production builds and listed on /writing.
Its metadata and route are shared between development and production.
No research code/notebook is made available through a download link, and
no deployment is performed by these scripts.
