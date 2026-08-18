# handwriting-ocr

A Python tool that turns plain-text exercise-sheet solutions into pages of *handwritten-looking* math — it harvests real handwriting glyphs from scanned sheets, then renders, validates, and solves solutions as PDFs with Apple-Pencil-style blue ink on iPad-style grid paper.

## Features

- **Glyph harvesting from real scans.** Extracts individual character glyphs from grid-paper handwriting sheets (`extract*.py`), or auto-harvests hundreds of new variants from full PDFs via OCR + connected-component segmentation (`harvest_glyphs.py` with easyocr, or `harvest_vision.py` with Apple Vision on macOS).
- **Handwriting renderer.** Composes glyphs into pages of naturalistic handwriting (`render.py`): per-instance elastic warp, shear, rotation, baseline and size jitter, hand-drawn fractions, matrices, sums, integrals, square roots, boxes, tables, strikethrough, vectors, and hats. Grid-paper background with scan effects.
- **Markup language.** A compact inline-tag markup (documented in `handwriting_app/MARKUP.md`) for math notation — `[F]1|3[/F]` fractions, `[M]1,2;3,4[/M]` matrices, `[S]k=0|n[/S]` sums, `[I]0|1[/I]` integrals, `[B]...[/B]` boxed answers, plus Unicode sub/superscripts and Greek/math glyphs.
- **Pre-render validator.** `validate.py` catches recurring markup mistakes (unbalanced tags, misplaced limits, bare `√`, literal `^`, characters with no glyph) before they become visual bugs.
- **One-stop solver pipeline.** `solve.py` runs validate → render → PDF → per-page PNG previews → gap report (any silently-dropped characters) → copies the PDF to `~/Downloads`.
- **Glyph library.** ~750 harvested glyph variants covering 115 characters, stored as PNGs with baseline metadata in `glyphs/metadata.json`.

## Tech stack

- **Python 3** with **Pillow**, **NumPy**, and **OpenCV** (`opencv-python`) for image processing and rendering.
- **Optional** (glyph harvesting / PDF OCR only, commented out in `requirements.txt`): `easyocr`, `pypdfium2`, and the `pyobjc` bindings (`pyobjc-core`, `pyobjc-framework-Quartz`, `pyobjc-framework-Vision`) for the Apple Vision harvest path.

## Prerequisites

- Python 3.8+.
- macOS recommended — the Apple Vision harvester (`harvest_vision.py`) is macOS-only; everything else is cross-platform.
- A venv is included at `handwriting_app/venv` in the repo, but you can create your own.

## Install

```bash
cd /Users/jayansh/Developer/Personal/handwriting-ocr/handwriting_app
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

For glyph harvesting / PDF OCR, also uncomment and install the optional dependencies at the bottom of `requirements.txt`.

## How to run

All commands run from `handwriting_app/`. The renderer reads `glyphs/` and writes `output/` relative to that directory (it `chdir`s there itself when run via `solve.py`).

### Render a solution (the main workflow)

```bash
./venv/bin/python solve.py solution.txt
# Optional flags:
#   --name "Uebungsblatt14_Loesung"   # output base name (default: textfile stem)
#   --force                          # render even if validation reports errors
#   --no-copy                        # do not copy the PDF to ~/Downloads
```

This will:

1. Validate the markup (hard-stops on errors unless `--force`).
2. Render to `output/<name>.pdf`.
3. Print a gap report of any characters that were silently dropped.
4. Save per-page PNG previews to `output/previews/<name>/`.
5. Copy the PDF to `~/Downloads/<name>.pdf` (unless `--no-copy`).

### Validate markup only

```bash
./venv/bin/python validate.py solution.txt
```

### Render programmatically

```python
from render import render_to_pdf
render_to_pdf(text, "output/result.pdf")
```

### Re-harvest glyphs (optional, advanced)

These populate `glyphs/` and update `glyphs/metadata.json`. Edit the `PDFS` / page paths in each script first.

```bash
# From scanned grid-paper sheets (per-cell layout):
./venv/bin/python extract.py            # base sheets, pages 1-2
./venv/bin/python extract_master.py     # master sheet (Greek letters, operators)
./venv/bin/python extract_supplement.py # supplementary *, →, θ, n, π
./venv/bin/python extract_extra.py      # second sample, pages 3-4
./venv/bin/python extract_integral.py   # hand-drawn ∫ glyphs

# From arbitrary handwritten PDFs via OCR + segmentation:
./venv/bin/python harvest_glyphs.py     # easyocr (cross-platform)
./venv/bin/python harvest_vision.py     # Apple Vision (macOS, faster)
```

### Run the validator tests

```bash
./venv/bin/python -m unittest test_validate
```

## Project structure

```
handwriting-ocr/
└── handwriting_app/
    ├── solve.py              # one-stop pipeline: validate → render → PDF → previews → Downloads
    ├── render.py             # handwriting renderer (glyph composition, math blocks, paper, scan FX)
    ├── validate.py           # pre-render markup validator
    ├── charset.py            # single source of truth for the character set (renderer + validator)
    ├── test_validate.py      # unittest suite locking in the MARKUP.md contract
    ├── MARKUP.md              # markup reference (tags, special chars, escaping, gotchas)
    ├── requirements.txt      # Pillow, numpy, opencv (optional: easyocr, pypdfium2, pyobjc)
    ├── extract.py             # glyph extractor for base grid-paper sheets
    ├── extract_master.py      # glyph extractor for the master sheet (Greek, operators)
    ├── extract_supplement.py  # glyph extractor for supplementary symbols
    ├── extract_extra.py       # glyph extractor for a second handwriting sample
    ├── extract_integral.py   # extractor for hand-drawn ∫ glyphs
    ├── harvest_glyphs.py     # OCR-based glyph harvester (easyocr)
    ├── harvest_vision.py     # OCR-based glyph harvester (Apple Vision, macOS)
    ├── glyphs/                # ~750 PNG glyph variants + metadata.json (baselines, sizes)
    ├── pages/                 # input handwriting scans (gitignored)
    ├── solutions/             # input solution text files (gitignored)
    └── output/                # generated PDFs, previews, gap reports (gitignored)
```

`pages/`, `solutions/`, `output/`, and `venv/` are gitignored — they hold local input and generated artifacts only.