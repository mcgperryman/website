# Herd Routes: author review after case-study revision

## Evidence and scope

The current page uses the owner's original brief and expanded revision brief. The attachment directory and repository were checked; neither the research PDF, supplementary presentation, numerical code, nor original research figure assets was available. The resume PDF is unrelated and was not used. This is not an independent review of the paper.

Primary source still required: *Further investigation of a viable Herd Routes system for pedestrian safety*, Matthew C.G. Perryman and Georgia Katsaros, Monash University, 2025. Supplementary source: *Advancing the Herd Routes System Through Explorations in Ergodic Control Theory*.

No research document was uploaded to an external service, copied to public assets, linked for download, or deployed. Public-facing editorial notes have been removed; unresolved checks are recorded here.

## Mathematical development

The page reproduces the supplied delayed observation, augmented DDE, delay decomposition, deterministic sampled recurrence, lag-controller equation, and logit relationship. Interpretations are limited to these equations. Coefficient definitions for Phi, Gamma, H0, and H1 are not invented.

### Explicit history ordering

The new history lift is derived algebraically from the recurrence in the revision brief, rather than transcribed from the unavailable Equations 3.7–3.8. For a sampled state of dimension n:

- Set z_j(k) = x_a(k-j), for j = 0,...,m+1.
- Stack these m+2 blocks: z has dimension n(m+2).
- The first transition block is Phi z_0 + H0 z_m + H1 z_(m+1).
- Blocks j = 1,...,m+1 shift z_(j-1) into position j.
- B_tau has Gamma in its first block and zeros below it.
- A_tau therefore has n(m+2) rows and columns; if the reference has dimension q, B_tau has n(m+2) rows and q columns.
- At m = 0, Phi and H0 multiply the same current coordinate and must be added, while H1 multiplies the previous sample. The displayed block-action definition handles this without duplicating coordinates.

This is a consistent, potentially nonminimal lift of the supplied deterministic recurrence, not a claim that the original paper's matrix has been checked or corrected. At zero fractional delay, redundant history can remain if a coefficient vanishes. Compare this ordering, block count, and time indexing with Equations 3.7–3.8 before describing any discrepancy as an author correction.

### Remaining checks

- Confirm the meanings and dimensions of the continuous-time plant, controller, and filter states and the stochastic forcing terms. The page does not invent their component matrices or probability laws.
- Verify sampling/hold assumptions, fractional-delay coefficient definitions, and how stochastic forcing is handled when the deterministic sampled relation is extracted.
- Verify the simulation's population size, heterogeneous logistic coefficients, fixed delay, sampling interval, reference trajectory, initial conditions, and noise distributions. These values are omitted because they are not supplied.
- Confirm (alpha, beta, kappa) = (0.9, 0.9, 0.06) and the interpretation of pi-star against Section 3.5. These values are currently transcribed from the owner's expanded brief.
- Confirm the delayed-error sign, indexing, and filter convention. The page describes delayed participation error but does not invent an explicit error formula.
- The spectral-radius condition establishes homogeneous discrete linear stability. Bounded stochastic sample paths, bounded moments, convergence in distribution, invariant measures, and ergodicity are distinct claims; no implication between all of these is asserted.

## Empirical findings

The revised public page transcribes these approximate metrics from the owner's expanded brief:

| Metric | Stated preference | Revealed preference |
| --- | --- | --- |
| Accuracy | 64% | 80.8% |
| AUC | 0.70 | Not supplied |
| MCC | 0.29 | 0.51 |
| Reported positive-class precision | Not supplied | 39.3% |
| Reported positive-class sensitivity | Not supplied | 86.8% |

The positive-class convention is not available. The page deliberately labels precision and sensitivity as **reported positive-class** metrics and does not call them acceptance-class metrics. Confirm the actual encoded class, confusion matrix, sample split, threshold, evaluation protocol, and rounding before publication; relabel the rows with the explicit outcome once known. Do not equate sensitivity with the probability of accepting a detour.

Also verify:

- Survey: 1,291 valid participants, hypothetical route choices varying incentives, route distance, and environmental conditions.
- Field test: 291 valid participants at Clayton, approximately 250-metre detour, $0.10–$5 incentives.
- Sample composition, exclusions, significance tests, important fitted covariates, and whether any held-out validation occurred. No unsupported claims about variable importance or significance are displayed.
- The apparent inconsistency between the reported logit equation and a later probability-scale equation. Numerical coefficients, fitted probability curves, and a purported correction remain omitted.

## Figures and permissions

### Included

An original inline SVG schematic in `FeedbackSchematic`, in `src/pages/projects/herd-routes.tsx`, depicts only the documented reference/comparison, controller, shared incentive, stochastic agents, aggregate output, and observation-filter loop. It is attributed to the architecture of Woodburn et al. (2024) and expressly labelled as a new drawing, not the paper's original figure. It contains no numerical data. Its caption and accessible description explain the loop. It represents the original architecture, not a detailed delayed-system realization.

### Still required

| Asset | Intended placement | Checks before inclusion |
| --- | --- | --- |
| Original architecture diagram, if preferred | Research problem | Correct figure attribution and website-use permission |
| Section 3.5 / Figures 2–3: output, reference, incentive, and regulation error | Numerical investigation | Exact panel mapping, delay and parameter values, legible axes/units/legends, permission |
| Initial-condition trajectories and steady-state incentive distribution | Numerical investigation | Original data/exports, initial conditions, burn-in/window, caption and permission |
| Variance or spectral-analysis panels | Numerical investigation, if relevant | Exact method, axes, interpretation, and permission |
| Incentive-versus-acceptance probability curves | Behavioural investigation | Verified coefficients and link function, outcome coding, covariate settings, permission |

No original research plots are included because neither assets nor reuse permission was supplied. Do not fabricate plots or crop entire PDF pages. Prefer original high-resolution exports or reproducible figures from verified research code. Add semantic figure/caption elements near the relevant analysis; preserve axes, units, legends, source attribution, and distinguish numerical observations from proof.

## Other author checks

Confirm presentation title, display names, joint attribution, award wording, references, and the future directions against the paper. The project is not described as a peer-reviewed publication. There are no invented DOI, repository, or paper-download links, and no claimed reductions in crime or harm.

## Implementation

This revision changes only the case-study module, its existing stylesheet, and this review report. Routing, other pages, dependencies, and the KaTeX component are preserved. Approximate metrics and references are maintained as small data arrays in the page module. Research assets and review documents are not imported into the application bundle.

## Verification performed

- TypeScript and Vite production build passed via `npm.cmd run build`.
- No lint command is configured in package.json.
- Local development and production-preview browser checks passed at 1280, 390, and 320 pixel widths: Projects/case-study/back navigation, all table-of-contents targets, five research sections, 42 rendered KaTeX expressions, the results table, and no page-level horizontal overflow or runtime errors.
- The abstract contains 117 words. Previously exposed editorial verification notes are absent.
- The schematic and mobile page were inspected through local screenshots. Figures and long equations scroll within their own regions on narrow screens.
- Existing Vite/React-plugin deprecation and compatibility warnings remain outside this content revision.
- No publication or deployment was performed. These checks verify implementation, not the unavailable paper's research claims.
