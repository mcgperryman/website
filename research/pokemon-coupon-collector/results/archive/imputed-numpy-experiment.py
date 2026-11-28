"""Model comparison for the Pokemon 30th Celebration 196-card completion experiment.

Baseline rates: user-provided TCGplayer rarity rates. All card draws uniformly
random within each rarity except optional nonuniform Classic Collection.

Card-level Classic Collection observations: an Oct 2026 community tally,
16,760 packs, 1,705 classic hits. 11 card counts are accessible from a
published summary. The other 19 counts are NOT known individually and are
allocated equal residual weight. Thus the nonuniform scenario is a
PARTIAL-DATA SENSITIVITY TEST, not a reconstruction of the full original data.
"""
import numpy as np

COUNTS = {
    "Common": 68, "IR": 18, "Classic": 30, "Rare": 18, "RR": 12,
    "SIR": 10, "Futuristic": 2, "Pikachu": 30, "Energy": 8,
}

OBSERVED_CLASSIC_COUNTS = {
    "Pikachu": 81,
    "Dark Tyranitar": 77,
    "Uxie": 77,
    "Delcatty": 75,
    "Metagross": 74,
    "Misty": 68,
    "Charizard": 49,
    "Pikachu & Zekrom": 47,
    "N": 43,
    "Raikou": 40,
    "Solgaleo": 37,
}
CC_HITS = 1705
CC_PACKS = 16760


def classic_weights_partial_data():
    """11 published card counts + 19 equal weights making up the residual."""
    n_unobserved = 30 - len(OBSERVED_CLASSIC_COUNTS)
    residual = CC_HITS - sum(OBSERVED_CLASSIC_COUNTS.values())
    counts = np.array(list(OBSERVED_CLASSIC_COUNTS.values()) +
                      [residual / n_unobserved] * n_unobserved, dtype=float)
    assert len(counts) == 30 and np.isclose(counts.sum(), CC_HITS)
    return counts / counts.sum()


def simulate_master_sets(n_sims, classic_weights=None, seed=2026):
    """Vectorised pack-by-pack simulation of independent slot draws.

    Returns: final completion times and the last-to-complete rarity per run.
    """
    rng = np.random.default_rng(seed)
    if classic_weights is None:
        classic_weights = np.ones(30) / 30
    classic_weights = np.asarray(classic_weights)
    assert np.isclose(classic_weights.sum(), 1)

    owned = {r: np.zeros((n_sims, n), dtype=bool)
             for r, n in COUNTS.items()}
    remaining = np.full(n_sims, sum(COUNTS.values()), dtype=np.int16)
    completion = np.zeros(n_sims, dtype=np.int32)
    last_rarity = np.full(n_sims, "", dtype="<U12")

    def draw(rarity, rows, card_index, t):
        if not len(rows):
            return
        has = owned[rarity][rows, card_index]
        fresh_rows = rows[~has]
        fresh_idx = card_index[~has]
        owned[rarity][fresh_rows, fresh_idx] = True
        remaining[fresh_rows] -= 1
        finishing = fresh_rows[remaining[fresh_rows] == 0]
        if len(finishing):
            completion[finishing] = t
            last_rarity[finishing] = rarity

    t = 0
    while np.any(remaining):
        t += 1
        rows = np.flatnonzero(remaining > 0)
        n = len(rows)
        # First 2 common slots
        draw("Common", rows, rng.integers(68, size=n), t)
        draw("Common", rows, rng.integers(68, size=n), t)
        # Slot 3
        u = rng.random(n)
        is_common = u < 0.7013
        is_ir = (u >= 0.7013) & (u < 0.8985)
        is_cc = u >= 0.8985
        draw("Common", rows[is_common], rng.integers(68, size=is_common.sum()), t)
        draw("IR", rows[is_ir], rng.integers(18, size=is_ir.sum()), t)
        draw("Classic", rows[is_cc], rng.choice(30, size=is_cc.sum(), p=classic_weights), t)
        # Slot 4
        u = rng.random(n)
        for rarity, mask, k in (
            ("Rare", u < 0.7327, 18),
            ("RR", (u >= 0.7327) & (u < 0.9429), 12),
            ("SIR", (u >= 0.9429) & (u < 0.9917), 10),
            ("Futuristic", u >= 0.9917, 2),
        ):
            draw(rarity, rows[mask], rng.integers(k, size=mask.sum()), t)
        # Guaranteed slots
        draw("Pikachu", rows, rng.integers(30, size=n), t)
        draw("Energy", rows, rng.integers(8, size=n), t)
    return completion, last_rarity


def summary(data):
    n = len(data)
    sd = data.std(ddof=1)
    return dict(n=n, mean=data.mean(), sd=sd,
                mc_ci=(data.mean()-1.96*sd/np.sqrt(n),
                       data.mean()+1.96*sd/np.sqrt(n)),
                median=np.median(data), p90=np.percentile(data, 90))


def main():
    M = 10000
    uniform, uniform_last = simulate_master_sets(M, seed=2026)
    partial, partial_last = simulate_master_sets(M, classic_weights_partial_data(), seed=2027)
    for name, times, last in [("Uniform", uniform, uniform_last),
                              ("Partial empirical weights", partial, partial_last)]:
        print(name, summary(times))
        vals, counts = np.unique(last, return_counts=True)
        print("Last-to-complete rarity", dict(zip(vals, (counts/M).round(4))))
    print("Difference in sample means", partial.mean() - uniform.mean())
    print("Weights", classic_weights_partial_data())

    # Plot displayed separately in notebook / saved as supporting illustration
    import matplotlib.pyplot as plt
    plt.figure(figsize=(9,5))
    plt.hist(uniform, bins=np.arange(300, 3601, 80), density=True,
             alpha=0.45, label=f"Uniform — mean {uniform.mean():.0f}")
    plt.hist(partial, bins=np.arange(300, 3601, 80), density=True,
             alpha=0.45, label=f"Partial-data weights — mean {partial.mean():.0f}")
    plt.xlabel("Packs to complete 196-card target")
    plt.ylabel("Estimated density")
    plt.title("Model sensitivity: nonuniform Classic Collection")
    plt.legend()
    plt.tight_layout()
    plt.savefig('/mnt/data/pokemon_nonuniform_comparison.png',dpi=160)

if __name__ == '__main__':
    main()
