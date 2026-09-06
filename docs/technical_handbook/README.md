# Garhwali MT Technical Handbook

This folder contains the editable source and rendered PDF for the project learning handbook.

## Outputs

- `GARHWALI_MT_TECHNICAL_HANDBOOK.pdf` — print-ready PDF
- `GARHWALI_MT_TECHNICAL_HANDBOOK.html` — browser/print source used for the delivered PDF
- `GARHWALI_MT_TECHNICAL_HANDBOOK.tex` — editable semantic source
- `diagrams/*.mmd` — Mermaid source diagrams
- `diagrams/*.pdf` — rendered vector diagrams included in the PDF

## Rebuild

The delivered PDF was rendered with Pandoc 3.9 and headless Chromium because the local TeX installation is missing `xelatex.fmt`. From the repository root, with `pandoc` and Chrome available:

```bash
pandoc docs/technical_handbook/GARHWALI_MT_TECHNICAL_HANDBOOK.tex \
  --from=latex --to=html5 --standalone --toc --toc-depth=2 --mathml \
  --css=print.css --output=docs/technical_handbook/GARHWALI_MT_TECHNICAL_HANDBOOK.html

chrome --headless --no-sandbox --disable-gpu --allow-file-access-from-files \
  --no-pdf-header-footer \
  --print-to-pdf=docs/technical_handbook/GARHWALI_MT_TECHNICAL_HANDBOOK.pdf \
  'file:///absolute/path/to/docs/technical_handbook/GARHWALI_MT_TECHNICAL_HANDBOOK.html'
```

The checked-in HTML includes small generated-layout adjustments (cover ordering and SVG diagram references), so compare a rebuilt HTML file before replacing it. The document uses `Noto Sans Devanagari`. Mermaid sources were rendered with Mermaid CLI; regenerate the SVG/PDF diagrams if a diagram changes.

## Evidence policy

The handbook distinguishes stored measurements, implemented code, plans, and blocked claims. In particular, V4.1 is described as auto-validated candidate/SILVER because the repository's named “reviewers” are Python validator personas rather than documented people.
