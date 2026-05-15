---
name: pdf-parser
description: >
  Extract text from academic PDFs page-by-page using PyMuPDF. Triggers when
  the user says "parse this paper," "read the PDF," "extract text," or when
  starting Phase 1 of the SOP workflow. Produces a ParsedPDF object with
  per-page text and figure counts.
---

# PDF Parser — Paginated Paper Extraction

## When to use

- User provides a PDF path or places a paper in `paper/<id>/paper.pdf`
- User says "read this paper," "parse the PDF," "extract page X"
- Phase 1 of `SOP_Workflow.md` triggers

## Non-negotiable defaults

- Do NOT load the entire PDF into context at once — use `iter_sections()` with `max_pages`
- Do NOT attempt to parse images as text (figure extraction is out of scope)
- Do NOT open PDFs from `data/`, `logs/`, or `checkpoints/`

## Workflow

1. Call `parse_pdf(path)` to get a `ParsedPDF` object.
2. Print `pages_summary()` for a quick overview (pages, char estimate, figure count).
3. Use `iter_sections(parsed, max_pages=N)` to page through incrementally.
4. For each page, identify:
   - **Section headers** — map to the paper's logical structure
   - **Equations** — flag for Phase 2 (Logical Mapping)
   - **Architecture descriptions** — collect for Phase 3 (Core Extraction)

## Output contract

| Artifact | Description |
|----------|-------------|
| `ParsedPDF` | Object with `.pages: list[Page]`, `.total_pages: int` |
| `pages_summary()` | One-line summary for quick inspection |
| `iter_sections()` | Iterator for incremental page reading |

## ID scheme

Pages are identified as `P{n}` where n is the 1-indexed page number.
Each extracted text block carries `P{n}` as its source anchor.

## Quality bar

- Text extraction must preserve paragraph breaks and section boundaries
- Equation-heavy pages are fine — the equations become Phase 2 inputs
- 0 images means "no embedded images detected" (not necessarily zero figures)
