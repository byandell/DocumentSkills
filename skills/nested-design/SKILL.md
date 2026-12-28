---
name: nested-design
description: >-
  Analyze and visualize nested, split-plot, and repeated-measures experimental
  designs (GRCBD) in R using REML linear mixed-effects models (nlme::lme),
  variance/autocorrelation LRT selection, Type III marginal F-tests with BH FDR
  adjustment, and block-adjusted BLUP SuperPlots. Use when the user asks to
  analyze clustered, nested, subsampled, or repeated-measures data.
---

# Analyze Nested & Repeated-Measures Designs

## Execution Scope

- **Self-contained**: Resolve `<skill-dir>` as the directory containing this `SKILL.md`. Use only this `SKILL.md`, `<skill-dir>/references/grcbd-models.md`, and files inside the active repository.
- Do **not** inspect sibling repositories, scan `..`, fetch external URLs, or perform formal statistical arithmetic in chat—always write and run reproducible local scripts.

## Steps

1. **Map Hierarchy & Prevent Pseudoreplication**:
   - Inspect data columns and confirm: `<block>` (random grouping/animal/donor), `<unit>` (experimental unit of replication—globally unique IDs), `<treatment>`, `<condition>` (optional repeated measure/dose), and `<response>`.
   - Read `<skill-dir>/references/grcbd-models.md` for decision rules (per-mouse averaging vs. LMM/GLMM, GRCBD vs. Repeated-Measures/Split-Plot) and code blueprints.
2. **Fit REML Mixed-Effects Models (`nlme::lme`)**:
   - **Single-measurement GRCBD**: Fit `<response> ~ <treatment>` (`random = ~ 1 | <block>`), using `log(<response>)` for skewed positive outcomes (back-transforming to geometric means and fold-change ratios).
   - **Repeated-measures / Split-plot GRCBD**: Run the 3-step pipeline: (1) overall `log(<response>) ~ <treatment> * <condition>` (`random = ~ 1 | <block>/<unit>`) selecting `varIdent` and `corAR1` via REML LRTs and reporting Type III marginal F-tests; (2) per-condition LMMs with BH FDR adjustment (`stats::p.adjust(..., method = "BH")`) when the pure `treatment:condition` interaction is significant; (3) unit-level `log10(dose)` slope & quadratic curvature checks for quantitative doses.
   - Check residual/Q-Q diagnostics, `<block> × <treatment>` heterogeneity, and hurdle models if zero-inflated.
3. **Generate BLUP SuperPlots & Reproducible Outputs**:
   - Compute block-adjusted BLUPs (`y - u_block`, or `exp(log(y) - u_block)` on log scale) via `nlme::ranef(fit, level = 1)` and plot in original units (`scale_y_log10()` / `scale_x_log10()`) with Okabe–Ito block colors.
   - Export tidy CSVs, vector PDFs, and an optional Quarto report + concise Methods paragraph.

## Verification

- Run the generated R script (`Rscript <analysis_script>.R`) and confirm exit code `0`, REML convergence without warnings, expected denominator degrees of freedom, and non-empty output tables/figures.

## Further Reading (Human Reference — Do Not Fetch)

- [Nested and Repeated-Measures Designs](https://byandell.github.io/DocumentTools/datasci/nested/)
