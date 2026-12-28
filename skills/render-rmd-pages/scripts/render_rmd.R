#!/usr/bin/env Rscript
# ==============================================================================
# render_rmd.R — Portable R Markdown to GitHub Pages / Just-the-Docs renderer
#
# Renders .Rmd files into self-contained .md pages with base64-encoded plots
# (zero figure/ or *_files/ directories) and clean Jekyll YAML frontmatter.
#
# Usage:
#   Rscript render_rmd.R --file path/to/doc.Rmd [--title "..."] [--parent "..."]
#                        [--grand-parent "..."] [--nav-order 1] [--html-widget]
#   Rscript render_rmd.R --dir R/ [--parent "..."] [--grand-parent "..."]
#   Rscript render_rmd.R --manifest rmd_manifest.csv [--filter pattern]
# ==============================================================================

suppressPackageStartupMessages({
  library(knitr)
  library(rmarkdown)
})

parse_args <- function(args) {
  opts <- list(
    file = NULL, dir = NULL, manifest = NULL, filter = NULL,
    title = NULL, parent = NULL, grand_parent = NULL,
    nav_order = NULL, html_widget = FALSE
  )
  i <- 1L
  while (i <= length(args)) {
    key <- args[[i]]
    if (key == "--html-widget") {
      opts$html_widget <- TRUE
      i <- i + 1L
    } else if (key %in% c("--file", "--dir", "--manifest", "--filter",
                          "--title", "--parent", "--grand-parent", "--nav-order")) {
      if (i == length(args)) stop(sprintf("Missing value for %s", key))
      field <- gsub("-", "_", sub("^--", "", key))
      opts[[field]] <- args[[i + 1L]]
      i <- i + 2L
    } else {
      stop(sprintf("Unknown argument: %s", key))
    }
  }
  opts
}

extract_rmd_title <- function(path) {
  lines <- readLines(path, n = 40L, warn = FALSE)
  if (length(lines) > 0L && lines[1L] == "---") {
    end_idx <- which(lines[-1L] == "---")
    if (length(end_idx) > 0L) {
      fm <- lines[2L:end_idx[1L]]
      m <- grep("^title:\\s*", fm, value = TRUE)
      if (length(m) > 0L) {
        return(gsub("^title:\\s*['\"]?|['\"]?\\s*$", "", m[1L]))
      }
    }
  }
  tools::file_path_sans_ext(basename(path))
}

build_items <- function(opts) {
  if (!is.null(opts$manifest)) {
    df <- utils::read.csv(opts$manifest, stringsAsFactors = FALSE)
    if (!"path" %in% names(df)) stop("Manifest CSV must contain a 'path' column.")
    items <- lapply(seq_len(nrow(df)), function(idx) {
      row <- df[idx, , drop = FALSE]
      list(
        path = row$path,
        title = if ("title" %in% names(df) && nzchar(row$title)) row$title else extract_rmd_title(row$path),
        parent = if ("parent" %in% names(df) && nzchar(row$parent)) row$parent else NULL,
        grand_parent = if ("grand_parent" %in% names(df) && nzchar(row$grand_parent)) row$grand_parent else NULL,
        nav_order = if ("nav_order" %in% names(df) && !is.na(row$nav_order)) as.integer(row$nav_order) else idx,
        html_widget = if ("html_widget" %in% names(df)) isTRUE(as.logical(row$html_widget)) else FALSE
      )
    })
  } else if (!is.null(opts$file)) {
    items <- list(list(
      path = opts$file,
      title = if (!is.null(opts$title)) opts$title else extract_rmd_title(opts$file),
      parent = opts$parent,
      grand_parent = opts$grand_parent,
      nav_order = if (!is.null(opts$nav_order)) as.integer(opts$nav_order) else NULL,
      html_widget = isTRUE(opts$html_widget)
    ))
  } else if (!is.null(opts$dir)) {
    rmds <- sort(list.files(opts$dir, pattern = "\\.Rmd$", recursive = TRUE, full.names = TRUE))
    if (length(rmds) == 0L) stop(sprintf("No .Rmd files found under: %s", opts$dir))
    items <- lapply(seq_along(rmds), function(idx) {
      list(
        path = rmds[[idx]],
        title = extract_rmd_title(rmds[[idx]]),
        parent = opts$parent,
        grand_parent = opts$grand_parent,
        nav_order = idx,
        html_widget = isTRUE(opts$html_widget)
      )
    })
  } else {
    stop("Provide one of --file <path.Rmd>, --dir <folder>, or --manifest <file.csv>.")
  }

  if (!is.null(opts$filter)) {
    items <- Filter(function(it) grepl(opts$filter, it$path, fixed = TRUE), items)
    if (length(items) == 0L) stop(sprintf("No items matched --filter '%s'", opts$filter))
  }
  items
}

render_one <- function(item, root_dir) {
  rel_path <- item$path
  base_name <- basename(rel_path)
  sub_dir <- dirname(rel_path)
  out_md_name <- sub("\\.Rmd$", ".md", base_name)
  out_html_name <- sub("\\.Rmd$", ".html", base_name)
  out_md_path <- file.path(sub_dir, out_md_name)

  cat(sprintf("[Rendering] %s -> %s ... ", rel_path, out_md_path))
  tryCatch({
    setwd(file.path(root_dir, sub_dir))
    knitr::opts_knit$set(upload.fun = knitr::image_uri)
    knitr::opts_chunk$set(
      echo = TRUE, warning = FALSE, message = FALSE, fig.width = 7, fig.height = 5
    )

    tmp_out <- tempfile(fileext = ".md")
    knitr::knit(base_name, tmp_out, quiet = TRUE)
    if (dir.exists("figure")) unlink("figure", recursive = TRUE)

    if (isTRUE(item$html_widget)) {
      suppressMessages(rmarkdown::render(
        base_name,
        output_format = "html_document",
        output_file = out_html_name,
        output_options = list(self_contained = TRUE),
        quiet = TRUE
      ))
    }

    lines <- readLines(tmp_out, warn = FALSE)
    if (length(lines) > 0L && lines[1L] == "---") {
      end_yaml <- which(lines[-1L] == "---")
      if (length(end_yaml) > 0L) lines <- lines[-(1L:(end_yaml[1L] + 1L))]
    }
    while (length(lines) > 0L && grepl("^\\s*$", lines[1L])) lines <- lines[-1L]

    yaml_lines <- c("---", sprintf('title: "%s"', item$title))
    if (!is.null(item$parent) && nzchar(item$parent)) {
      yaml_lines <- c(yaml_lines, sprintf('parent: "%s"', item$parent))
    }
    if (!is.null(item$grand_parent) && nzchar(item$grand_parent)) {
      yaml_lines <- c(yaml_lines, sprintf('grand_parent: "%s"', item$grand_parent))
    }
    if (!is.null(item$nav_order) && !is.na(item$nav_order)) {
      yaml_lines <- c(yaml_lines, sprintf("nav_order: %d", item$nav_order))
    }
    yaml_lines <- c(yaml_lines, "---", "")

    has_h1 <- any(grepl("^#\\s+", lines[seq_len(min(length(lines), 5L))]))
    body_header <- if (!has_h1) c(sprintf("# %s", item$title), "") else character(0)
    widget_banner <- if (isTRUE(item$html_widget)) {
      c(sprintf("> **Interactive Widget**: [Open Interactive Visualization](%s).", out_html_name), "")
    } else {
      character(0)
    }

    final_content <- c(yaml_lines, body_header, widget_banner, lines)
    writeLines(final_content, out_md_name)
    plots_count <- sum(grepl("data:image", final_content, fixed = TRUE))
    cat(sprintf("DONE (%d plots, %s bytes)\n", plots_count, format(file.size(out_md_name), big.mark = ",")))
    list(out = out_md_path, status = "SUCCESS", plots = plots_count)
  }, error = function(e) {
    cat(sprintf("ERROR: %s\n", conditionMessage(e)))
    list(out = out_md_path, status = "ERROR", plots = 0L)
  }, finally = {
    setwd(root_dir)
  })
}

opts <- parse_args(commandArgs(trailingOnly = TRUE))
items <- build_items(opts)
root_dir <- getwd()
results <- lapply(items, render_one, root_dir = root_dir)
n_err <- sum(vapply(results, function(r) r$status != "SUCCESS", logical(1L)))
if (n_err > 0L) quit(status = 1L)
