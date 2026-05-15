"""
PDF parser skill — extract text from academic papers with page-level granularity.
Uses PyMuPDF (fitz) for robust text extraction.
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Iterator, NamedTuple

try:
    import fitz  # PyMuPDF
except ImportError:
    print("PyMuPDF not installed. Run: pip install pymupdf")
    sys.exit(1)


class Page(NamedTuple):
    """A single page extracted from a PDF."""
    number: int          # 1-indexed page number
    text: str            # extracted text content
    image_count: int     # number of embedded images/figures


class ParsedPDF(NamedTuple):
    """Result of parsing a PDF file."""
    path: Path
    total_pages: int
    pages: list[Page]


def parse_pdf(pdf_path: str | Path) -> ParsedPDF:
    """Extract text from a PDF, one page at a time.

    Args:
        pdf_path: Path to the PDF file.

    Returns:
        ParsedPDF with metadata and a list of Page objects.
    """
    path = Path(pdf_path)
    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {path}")

    doc = fitz.open(str(path))
    pages: list[Page] = []

    for i, page in enumerate(doc):
        text = page.get_text()
        # Count embedded images/figures on this page
        image_count = len(page.get_images())
        pages.append(Page(number=i + 1, text=text.strip(), image_count=image_count))

    doc.close()
    return ParsedPDF(path=path.resolve(), total_pages=len(pages), pages=pages)


def iter_sections(parsed: ParsedPDF, max_pages: int | None = None) -> Iterator[Page]:
    """Yield pages one at a time, with an optional page limit.

    Args:
        parsed: Result from parse_pdf().
        max_pages: Stop after this many pages. None = all pages.

    Yields:
        Page objects in order.
    """
    limit = max_pages if max_pages is not None else parsed.total_pages
    for page in parsed.pages[:limit]:
        yield page


def pages_summary(parsed: ParsedPDF) -> str:
    """Return a one-line summary of the parsed document."""
    total_images = sum(p.image_count for p in parsed.pages)
    return (
        f"{parsed.path.name}: {parsed.total_pages} pages, "
        f"~{parsed.total_pages * 500} chars, {total_images} figures"
    )


# Standalone usage: python skills/pdf_parser.py <path/to/paper.pdf>
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python pdf_parser.py <path/to/paper.pdf> [max_pages]")
        sys.exit(1)

    target = sys.argv[1]
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else None

    result = parse_pdf(target)
    print(pages_summary(result))
    print("=" * 60)

    for page in iter_sections(result, limit):
        print(f"\n--- Page {page.number} ({page.image_count} figs) ---\n")
        print(page.text[:800])
        if len(page.text) > 800:
            print(f"\n... ({len(page.text) - 800} more chars)")
