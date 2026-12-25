# Interactive Volcano Plot R Blueprints

Distilled reference skeletons for `volcano-plot`. Adapt column names and thresholds to the user's dataset.

## 1. Data Preparation & Safe Clamping

```r
#' Prepare differential expression table for volcano plotting
#' @param df Data frame with feature, logFC, p_value, and optional q_value.
#' @param lfc_cut Numeric absolute log2FC cutoff (default 1.0).
#' @param sig_cut Numeric significance cutoff (default 0.05).
#' @return Tibble with clamped neg_log10_p, neg_log10_q, and status columns.
#' @export
prep_volcano_data <- function(df, lfc_cut = 1.0, sig_cut = 0.05) {
  out <- df |>
    dplyr::filter(!is.na(.data$logFC), !is.na(.data$p_value))
  if (!"q_value" %in% names(out)) {
    out <- out |>
      dplyr::mutate(q_value = stats::p.adjust(.data$p_value, method = "BH"))
  }
  out |>
    dplyr::mutate(
      p_clamp = pmax(.data$p_value, 1e-300),
      q_clamp = pmax(.data$q_value, 1e-300),
      neg_log10_p = -log10(.data$p_clamp),
      neg_log10_q = -log10(.data$q_clamp),
      status_q = dplyr::case_when(
        .data$q_value < sig_cut & .data$logFC >= lfc_cut ~ "Up",
        .data$q_value < sig_cut & .data$logFC <= -lfc_cut ~ "Down",
        TRUE ~ "NS"
      ),
      status_p = dplyr::case_when(
        .data$p_value < sig_cut & .data$logFC >= lfc_cut ~ "Up",
        .data$p_value < sig_cut & .data$logFC <= -lfc_cut ~ "Down",
        TRUE ~ "NS"
      ),
      hover_text = sprintf(
        "<b>%s</b><br>log2FC: %.3f<br>BH q: %.3g<br>Raw p: %.3g",
        .data$feature, .data$logFC, .data$q_value, .data$p_value
      )
    )
}
```

## 2. Plotly Widget with BH `q` (Default) ↔ Raw `p` Toggle

```r
#' Build interactive volcano plot with BH FDR q-value / raw p-value toggle
#' @param df Output of prep_volcano_data().
#' @param title Plot title string.
#' @return A plotly htmlwidget.
#' @export
make_volcano_plotly <- function(df, title = "Volcano Plot") {
  pal <- c(Up = "#D55E00", Down = "#0072B2", NS = "#999999")
  trace_type <- if (nrow(df) > 10000L) "scattergl" else "scatter"
  statuses <- c("Up", "Down", "NS")
  p <- plotly::plot_ly()
  # Traces 1-3: BH FDR q-value (default); Traces 4-6: Raw p-value
  for (st in statuses) {
    sub <- df |> dplyr::filter(.data$status_q == st)
    p <- p |> plotly::add_trace(
      data = sub, x = ~logFC, y = ~neg_log10_q, text = ~hover_text,
      type = trace_type, mode = "markers", name = st, visible = TRUE,
      hoverinfo = "text", marker = list(color = pal[[st]], size = 6, opacity = 0.75)
    )
  }
  for (st in statuses) {
    sub <- df |> dplyr::filter(.data$status_p == st)
    p <- p |> plotly::add_trace(
      data = sub, x = ~logFC, y = ~neg_log10_p, text = ~hover_text,
      type = trace_type, mode = "markers", name = st, visible = FALSE,
      hoverinfo = "text", marker = list(color = pal[[st]], size = 6, opacity = 0.75)
    )
  }
  p |> plotly::layout(
    title = title,
    xaxis = list(title = "log2 Fold Change"),
    yaxis = list(title = "-log10(BH FDR q-value)"),
    updatemenus = list(list(
      type = "buttons", direction = "right", x = 0.0, y = 1.12,
      buttons = list(
        list(
          method = "update", label = "BH FDR (q)",
          args = list(
            list(visible = c(TRUE, TRUE, TRUE, FALSE, FALSE, FALSE)),
            list(yaxis = list(title = "-log10(BH FDR q-value)"))
          )
        ),
        list(
          method = "update", label = "Raw p-value",
          args = list(
            list(visible = c(FALSE, FALSE, FALSE, TRUE, TRUE, TRUE)),
            list(yaxis = list(title = "-log10(Raw p-value)"))
          )
        )
      )
    ))
  )
}
```

## 3. Minimal `bslib` Shiny Module (`R/volcano_module.R`)

```r
#' @export
volcanoUI <- function(id) {
  ns <- shiny::NS(id)
  bslib::layout_sidebar(
    sidebar = bslib::sidebar(
      shiny::fileInput(ns("file"), "Data (.csv, .tsv, .xlsx)", accept = c(".csv", ".tsv", ".xlsx")),
      shiny::radioButtons(ns("metric"), "Significance", c("BH FDR (q)" = "q", "Raw p-value" = "p"), selected = "q"),
      shiny::numericInput(ns("lfc"), "|log2FC| cutoff", value = 1.0, min = 0, step = 0.25),
      shiny::numericInput(ns("sig"), "Significance cutoff", value = 0.05, min = 1e-6, max = 1, step = 0.01),
      shiny::downloadButton(ns("dl_hits"), "Download Significant CSV")
    ),
    plotly::plotlyOutput(ns("plot"), height = "600px")
  )
}

#' @export
volcanoServer <- function(id, raw_data = NULL) {
  shiny::moduleServer(id, function(input, output, session) {
    df_prep <- shiny::reactive({
      src <- if (is.null(raw_data)) {
        shiny::req(input$file)
        ext <- tolower(tools::file_ext(input$file$name))
        switch(ext,
          csv = readr::read_csv(input$file$datapath, show_col_types = FALSE),
          tsv = readr::read_tsv(input$file$datapath, show_col_types = FALSE),
          xlsx = readxl::read_excel(input$file$datapath),
          shiny::validate("Unsupported file type")
        )
      } else {
        raw_data()
      }
      prep_volcano_data(src, lfc_cut = input$lfc, sig_cut = input$sig)
    })
    output$plot <- plotly::renderPlotly({ make_volcano_plotly(df_prep()) })
    output$dl_hits <- shiny::downloadHandler(
      filename = function() "volcano_significant.csv",
      content = function(file) {
        col <- if (identical(input$metric, "q")) "status_q" else "status_p"
        readr::write_csv(df_prep() |> dplyr::filter(.data[[col]] != "NS"), file)
      }
    )
  })
}
```
