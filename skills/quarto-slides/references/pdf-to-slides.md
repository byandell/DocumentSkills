# Distilling a Source PDF into a Quarto RevealJS Deck

Use this front-end workflow when building a Quarto RevealJS deck from a long-form PDF (paper, technical report, or monograph), then apply standard `quarto-slides` authoring, styling, and anchor verification.

## 1. Recommended Output Layout

Keep each generated deck self-contained in its own directory:

```text
<output-dir>/
├── custom.scss          # Copied from <skill-dir>/assets/custom.scss
├── <deck>.qmd           # Quarto RevealJS source
├── <deck>.html          # Standalone HTML (embed-resources: true)
├── <deck>.pdf           # Landscape PDF exported from RevealJS
└── images/              # Cropped high-DPI PNG figures from the PDF
    ├── fig01_<slug>.png
    └── ...
```

## 2. Extract Text, Outline & Figure Index

Extract page-indexed text and bookmarks before drafting so all numbers, claims, and citations are grounded in the source PDF:

- **Cross-platform CLI (Poppler)**:
  ```bash
  pdfinfo data/<source>.pdf
  pdftotext -layout data/<source>.pdf scratch/source_text.txt
  ```
- **Large or OCR'd PDFs on macOS**: Use a short Swift script with native `PDFKit` (`PDFDocument`) to dump page count, PDF outline, and per-page text with `=== PAGE N ===` markers into a scratch file without external dependencies.
- **Python fallback**: Use `pypdf` or `pymupdf` (`fitz`) in a temporary script to emit page-indexed text.
- **Prioritize high-signal sections**: Table of Contents, List of Figures/Tables, Abstract/Executive Summary, key quantitative tables, and Synthesis/Conclusions.

## 3. Present a Staged Outline Plan

Before writing `<deck>.qmd`, propose a **staged plan broken down by the main sections of the PDF** and confirm scope/figure choices with the user:

- Synthesize key findings rather than transcribing full prose.
- Target **12–20 slides** grouped into **4–5 top-level `# Section` dividers** (`{background-color="#e0f2fe"}` or deck palette).
- Place a clickable `## Outline {#outline}` on Slide 2 whose `#anchor` links match every top-level `# Section` heading.
- Plan layout density up front: `.compact-slide`, two-column `.columns`, `.stat-card` metrics, compact tables, and Mermaid diagrams for conceptual architectures.

## 4. Capture & Crop Key Figures into `images/`

1. **Map figure pages**: Search page-indexed text for `Fig.` / `Figure` captions to map each target figure to its exact PDF page index (accounting for front-matter offset between printed page numbers and PDF page indices).
2. **Render selected pages at 180–200 DPI** into a scratch directory:
   ```bash
   # Cross-platform (Poppler) — render pages <N> through <N>
   pdftoppm -png -r 200 -f <N> -l <N> data/<source>.pdf scratch/page
   ```
   *(On macOS, `PDFKit`/`CoreGraphics` at `scale = 2.5` or Ghostscript are equivalent.)*
3. **Inspect orientation & bounding box**: View each rendered page; rotate sideways landscape figures 90° if needed, and exclude running headers, page numbers, wide margins, and printed book captions.
4. **Crop into `<output-dir>/images/fig<NN>_<slug>.png`**:
   ```bash
   # macOS (native sips)
   sips --cropOffset <y> <x> --cropToHeightWidth <height> <width> \
     scratch/page-<N>.png --out <output-dir>/images/fig<NN>_<slug>.png

   # Cross-platform (ImageMagick)
   magick scratch/page-<N>.png -crop <width>x<height>+<x>+<y> +repage \
     <output-dir>/images/fig<NN>_<slug>.png
   ```
5. **Visual check**: Inspect every cropped PNG to confirm no axis labels, legends, or borders are clipped.

## 5. Embed Cropped Figures in Two-Column Slides

Constrain image height so figures and captions never collide with the slide footer (`max-height: 360px` to `450px`; add `background: #ffffff;` for line-art diagrams):

```markdown
## Section Slide Title {.compact-slide}

::: {.columns}
::: {.column width="52%"}
- Concise key point 1
- Concise key point 2
:::
::: {.column width="48%"}
![Concise caption (Author Year, Fig. N).](images/fig01_example.png){style="max-height: 430px; width: 100%; object-fit: contain; border-radius: 6px; border: 1px solid #cbd5e1;"}
:::
:::
```

## 6. Render, Export to Landscape PDF & Visually Inspect

1. Run `quarto render <output-dir>/<deck>.qmd` (exit code `0`) and confirm Slide 2 `#anchor` links match rendered `section id="..."` attributes and cropped PNGs are embedded.
2. Export via headless Chrome with a virtual time budget so RevealJS layouts and Mermaid diagrams finish rendering before print capture:

```bash
# macOS
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --no-pdf-header-footer \
  --virtual-time-budget=10000 \
  --print-to-pdf="<abs-path>/<output-dir>/<deck>.pdf" \
  "file://<abs-path>/<output-dir>/<deck>.html?print-pdf"
```

```powershell
# Windows (PowerShell)
& "C:\Program Files\Google\Chrome\Application\chrome.exe" `
  --headless=new --disable-gpu --no-pdf-header-footer `
  --virtual-time-budget=10000 `
  --print-to-pdf="<abs-path>\<output-dir>\<deck>.pdf" `
  "file:///<abs-path-forward-slashes>/<output-dir>/<deck>.html?print-pdf"
```

3. Visually inspect the exported PDF pages for footer overlap, clipped figures/legends, and table or Mermaid overflow.
