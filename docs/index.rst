PDFSchemaParsing Documentation
================================

**PDFSchemaParsing** (``pdfschemaparsing``) is a resilient, schema-driven Python parser
for **PDF** and **Markdown** documents. Given a user-defined schema of sections (and
optional nested subsections), it segments documents into structured JSON containing
canonical section titles and cleaned inner texts.

Key Features
------------

* **Whitespace & Unicode Normalization**: Normalizes compatibility characters (``NFKC``),
  ligatures (``ﬁ`` → ``fi``), non-breaking spaces, zero-width spaces, soft hyphens, and
  erratic line/tab spacing.
* **Casing, Numbering & Punctuation Resilience**: Automatically handles ``UPPERCASE``,
  ``Title Case``, ``lowercase``, Markdown adornments (``#``, ``**``, ``__``, Setext
  ``===``/``---``), leading numbering (``1.2.``, ``II.``, ``(A)``, ``Section 1:``), and
  ``&`` vs ``and``.
* **PDF Layout Resilience**:

  * **Y-Tolerance Line Reconstruction**: Groups horizontally scattered spans into visual
    lines even when vertical coordinates jitter (e.g., ``±3 pt``).
  * **Multi-Line Wrapped Headings**: Detects headings wrapped across two lines.
  * **Inline Headings**: Splits bold or delimited inline headers (``**Abstract:** This study...``)
    into the matched section and its body text.
  * **Running Header & Footer Removal**: Strips repeated page headers/footers and
    standalone page numbers across multi-page PDFs.

* **Footnote Filtering & Extraction**: Excludes Markdown and bottom-of-page PDF footnotes
  from main section text and provides :func:`pdfschemaparsing.extract_footnotes` to
  retrieve them separately.
* **Consecutive Repeating Sections**: Supports consecutive headings (``Chapter 1``,
  ``Chapter 2``, ``Chapter III - Applications``) sharing the same subsections via
  placeholder syntax (``Chapter {n}`` / ``Chapter *``) or ``repeatable=True``.
* **Direct PDF-to-Markdown Conversion**: Converts PDFs directly into clean Markdown via
  :func:`pdfschemaparsing.pdf_to_markdown` (schema-free) or
  :meth:`pdfschemaparsing.SchemaParser.to_markdown` (schema-normalized).
* **Fuzzy Matching**: Tolerates minor OCR artifacts or typos in headings via configurable
  similarity thresholds.

.. toctree::
   :maxdepth: 2
   :caption: User Guide

   installation
   quickstart
   schemas
   pdf_and_footnotes

.. toctree::
   :maxdepth: 2
   :caption: Reference

   api
