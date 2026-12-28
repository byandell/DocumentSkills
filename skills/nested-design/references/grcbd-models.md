# Nested & Repeated-Measures (GRCBD) Modeling Reference

## 1. Experimental Unit vs. Subsampling Decision Rule

- **Experimental unit (`<unit>`)**: Smallest entity to which `<treatment>` is independently randomized. Ensure `<unit>` IDs are globally unique (avoid overlapping `"Unit 1"` across blocks).
- **Subsampling (pseudoreplication)**: Multiple observations on the *same* treated animal/unit. Never pool subsamples into an ungrouped `t.test`/ANOVA.
  - Balanced continuous outcomes with no subsample covariates → per-unit averaging (`n` = number of experimental units) is exact and valid.
  - Unbalanced counts, subsample covariates, ICC estimation, or binary/count outcomes → hierarchical LMM (`nlme::lme`) or GLMM (`glmmTMB` / `lme4`).

## 2. Single-Measurement GRCBD (`nlme::lme`, REML)

```r
ctrl <- nlme::lmeControl(opt = "optim", maxIter = 200, msMaxIter = 200)
fit0 <- nlme::lme(log(response) ~ treatment, random = ~ 1 | block,
                  data = df, method = "REML", control = ctrl)
fit_het <- nlme::lme(log(response) ~ treatment, random = ~ 1 | block,
                     weights = nlme::varIdent(form = ~ 1 | treatment),
                     data = df, method = "REML", control = ctrl)
# Select variance structure via REML LRT:
stats::anova(fit0, fit_het)
```

- Back-transform log-scale estimates to **geometric means** (`exp(est)`) and **fold-change ratios** (`exp(diff)`).
- Check `<block> × <treatment>` heterogeneity (`random = ~ 1 | block / treatment`) and, for zero-inflated bounded outcomes, a two-part hurdle model (`stats::mantelhaen.test` + binomial `mgcv::gam` + positive-only LMM).

## 3. Three-Step Repeated-Measures / Split-Plot GRCBD

1. **Step 1 — Overall model**:
   ```r
   fit_rm <- nlme::lme(
     log(response) ~ treatment * condition,
     random = ~ 1 | block / unit,
     weights = nlme::varIdent(form = ~ 1 | condition),
     correlation = nlme::corAR1(form = ~ as.numeric(condition) | block / unit),
     data = df, method = "REML", control = ctrl
   )
   stats::anova(fit_rm, type = "marginal") # Type III marginal F-tests
   ```
   Select `varIdent` and `corAR1` via REML LRTs / AIC. For the highest-order `treatment:condition` term, Type III marginal and Type I sequential F-tests are identical.
2. **Step 2 — Per-condition contrasts**: When pure `treatment:condition` is significant, fit Step-2 single-measurement GRCBD per `<condition>` and adjust *p*-values across conditions via `stats::p.adjust(p, method = "BH")`.
3. **Step 3 — Quantitative dose-response**: Analyze unit-level slopes over `log10(dose)` via GRCBD LMM, verified by a joint random-slope LMM and quadratic curvature term `I(log10_dose^2)`.

## 4. Block-Adjusted BLUP SuperPlots (Original Units)

```r
u_block <- nlme::ranef(fit, level = 1)
# Original scale: y_blup = y - u_block[as.character(block), 1]
# Log scale:      y_blup = exp(log(y) - u_block[as.character(block), 1])
```

- Plot semi-transparent unit points (`ggbeeswarm::geom_quasirandom`) colored by `<block>` (Okabe–Ito palette), outlined `<block>` means, and black crossbars ± 95% CIs on `scale_y_log10()` (and `scale_x_log10()` for dose curves).
- Compare Raw vs. LMM BLUP-adjusted views; export standalone vector PDFs and tidy CSVs.

## 5. Concise Methods Reporting Checklist

Report: REML estimation, fixed effects (`treatment`, `condition`), random hierarchy (`block`, `unit` nested in `block`), LRT-selected `varIdent`/`corAR1`, log transformation & geometric mean back-transformation, Type III marginal F-tests, BH FDR adjustment across conditions, and BLUP block adjustment.
