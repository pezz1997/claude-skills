---
name: pdf-to-md
description: Convert PDF files to high-fidelity Markdown using Docling (IBM). Preserves tables (TableFormer ML), images (extracted as PNG or embedded base64), formulas, headings, and reading order. Use when the user wants to convert a PDF to .md with high accuracy, especially when tables or images are present. Triggers on "/pdf-to-md", "converti pdf in markdown", "pdf to md", "estrai testo da pdf", "trasforma pdf in md".
---

# pdf-to-md

Convert a PDF (or a folder of PDFs) into clean Markdown using Docling, optimised for fidelity on tables and images.

## When to use
- User wants `.pdf` → `.md` conversion with high accuracy
- PDF contains tables that must keep structure
- PDF contains images / figures that must be preserved
- Local conversion required (no cloud)

## Quick usage

Single file, default settings (OCR on, images saved as referenced PNG):
```
python C:\Users\smman\.claude\skills\pdf-to-md\scripts\convert.py "<path-to.pdf>"
```

Disable OCR (faster, fine for born-digital PDFs):
```
python C:\Users\smman\.claude\skills\pdf-to-md\scripts\convert.py "<path-to.pdf>" --no-ocr
```

Embed images as base64 (single self-contained `.md`):
```
python C:\Users\smman\.claude\skills\pdf-to-md\scripts\convert.py "<path-to.pdf>" --images-mode embed
```

Skip images (text + tables only, fastest):
```
python C:\Users\smman\.claude\skills\pdf-to-md\scripts\convert.py "<path-to.pdf>" --images-mode skip
```

Specify output directory:
```
python C:\Users\smman\.claude\skills\pdf-to-md\scripts\convert.py "<path-to.pdf>" --out "C:\path\to\out"
```

## Batch conversion (multiple PDFs in a folder)
Run in PowerShell:
```powershell
Get-ChildItem "<folder>" -Filter *.pdf | ForEach-Object {
    python C:\Users\smman\.claude\skills\pdf-to-md\scripts\convert.py $_.FullName
}
```

## What it does well
- **Tables**: Docling's TableFormer ML model preserves merged cells, headers, nested structure
- **Images**: extracted at 2x resolution and referenced from the Markdown
- **Formulas**: LaTeX preserved
- **Reading order**: layout-aware, handles multi-column PDFs
- **OCR**: enabled by default for scanned PDFs (RapidOCR)

## Decision guide (which flags?)
| PDF type | Recommended flags |
|---|---|
| Born-digital, text + tables | `--no-ocr` (faster) |
| Scanned document | default (OCR on) |
| Sharing the `.md` standalone | `--images-mode embed` |
| Want clean folder structure | default (`reference` mode) |
| Just need text + tables | `--images-mode skip` |
| Tables look messy / max accuracy on simple PDF | `--backend docling-parse` |

## Backend choice
Two PDF parsing backends are available:
- **`pypdfium2`** (default) — Google's PDFium, memory-stable, handles heavy/graphic-rich PDFs without OOM crashes. Slightly less precise on edge-case table cells.
- **`docling-parse`** — Docling's native C++ parser. Higher table precision but can crash with `std::bad_alloc` on PDFs with dense graphics (figures, infographics, complex layouts).

Rule of thumb: **start with the default `pypdfium2`**. Only switch to `docling-parse` for simple, text-heavy PDFs where you saw imperfect table parsing.

## Troubleshooting
- **`std::bad_alloc` errors / missing pages** → you're on `docling-parse` backend. Switch to `--backend pypdfium2` (default).
- **Empty `_artifacts` folder** → the run was killed mid-process. Check logs for OOM. Lower `--images-scale` or change backend.
- **Slow first run** → ~2GB of ML models downloading from HuggingFace (one-time). Cached in `~/.cache/huggingface`.

## First run
The first invocation downloads ~2 GB of ML models from HuggingFace into the user's cache (`~/.cache/huggingface`). This happens once.

## Output
Default location: same folder as the input PDF.
- `<basename>.md` — the Markdown file
- `<basename>_artifacts/` — extracted images (when using `reference` mode)
