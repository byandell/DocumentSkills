# R Workflow Package Templates

Distilled drop-in skeletons for `r-workflow-package`. Replace `<basename>` and `<pkg>` with actual names.

## 1. Modular Functions & S3 Methods (`R/<basename>.R`)

```r
#' Run <basename> analysis workflow
#'
#' @param data A data frame of input observations.
#' @param threshold Numeric cutoff used for filtering (default `0.05`).
#' @return An S3 object of class `<basename>_analysis`.
#' @export
run_<basename> <- function(data, threshold = 0.05) {
  cleaned <- clean_<basename>(data)
  summary_tbl <- cleaned |>
    dplyr::summarize(
      n = dplyr::n(),
      mean_val = mean(.data$value, na.rm = TRUE)
    )
  structure(
    list(
      data = cleaned,
      summary = summary_tbl,
      params = list(threshold = threshold)
    ),
    class = "<basename>_analysis"
  )
}

#' @export
print.<basename>_analysis <- function(x, ...) {
  cat("<basename>_analysis object\n")
  cat("  Rows:", nrow(x$data), "| Threshold:", x$params$threshold, "\n")
  invisible(x)
}

#' @export
summary.<basename>_analysis <- function(object, ...) {
  object$summary
}

#' @export
plot.<basename>_analysis <- function(x, ...) {
  ggplot2::ggplot(x$data, ggplot2::aes(x = .data$group, y = .data$value)) +
    ggplot2::geom_boxplot() +
    ggplot2::theme_minimal()
}
```

## 2. Entry Script (`inst/scripts/analyze_<basename>.R`)

Keep all file I/O side effects (`read_*`, `write_*`, `ggsave`, `saveRDS`) in the entry script, never inside `R/` library functions.

```r
#!/usr/bin/env Rscript
pkgload::load_all() # Or library(<pkg>) once installed

in_file <- "data-raw/input.csv"
out_dir <- "results/<basename>"
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)

raw_df <- readr::read_csv(in_file, show_col_types = FALSE)
res <- run_<basename>(raw_df, threshold = 0.05)

saveRDS(res, file.path(out_dir, "<basename>_analysis.rds"))
readr::write_csv(summary(res), file.path(out_dir, "summary.csv"))
ggplot2::ggsave(
  filename = file.path(out_dir, "overview.png"),
  plot = plot(res), width = 7, height = 5, dpi = 300
)
```

## 3. Optional Quarto/Shiny Explorer (`inst/scripts/explore_<basename>.qmd`)

````markdown
---
title: "Explore <basename> Analysis"
format: html
server: shiny
---

```{r}
#| context: setup
#| include: false
res <- readRDS("results/<basename>/<basename>_analysis.rds")
```

::: {.panel-tabset}

## Summary
```{r}
shiny::verbatimTextOutput("summary_txt")
```

## Tables
```{r}
shiny::tableOutput("summary_tbl")
```

## Plots
```{r}
shiny::plotOutput("main_plot")
```

:::

```{r}
#| context: server
output$summary_txt <- shiny::renderPrint({ print(res) })
output$summary_tbl <- shiny::renderTable({ summary(res) })
output$main_plot <- shiny::renderPlot({ plot(res) })
```
````
