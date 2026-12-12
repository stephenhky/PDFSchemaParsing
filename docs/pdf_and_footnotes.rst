PDF Ingestion, Markdown Export & Footnotes
==========================================

PDF Layout Resilience
---------------------

:func:`~pdfschemaparsing.ingestors.pdf_ingestor.ingest_pdf` handles real-world PDF layout quirks:

* **Y-Tolerance Clustering** (``y_tolerance=3.0``): Groups text spans into logical lines
  even when words on the same visual line have slight vertical coordinate jitter.
* **Running Header & Footer Removal** (``strip_running_headers=True``): Detects and removes
  repeated top/bottom running headers and standalone page numbers (e.g., ``Page 1 of 5``)
  across multi-page documents.
* **Typography Heading Hints**: Marks lines with larger font sizes or bold styling as
  heading candidates.
* **De-hyphenation**: Rejoins words split across line breaks (``infor-\nmation`` → ``information``).

Converting PDFs to Markdown
---------------------------

You can convert a PDF directly to Markdown in two ways:

1. **Schema-free** via :func:`~pdfschemaparsing.pdf_to_markdown`:

   .. code-block:: python

      from pdfschemaparsing import pdf_to_markdown

      md_text = pdf_to_markdown(
          "annual_report.pdf",
          y_tolerance=3.5,
          strip_running_headers=True,
          ignore_footnotes=True,
          include_footnotes_at_end=False,
      )

2. **Schema-normalized** via :meth:`~pdfschemaparsing.SchemaParser.to_markdown`:

   .. code-block:: python

      from pdfschemaparsing import SchemaParser

      parser = SchemaParser(["Executive Summary", "Methodology", "Conclusion"])
      clean_md = parser.to_markdown("annual_report.pdf", include_footnotes=False)

Footnote Filtering & Extraction
-------------------------------

Footnotes in Markdown (``[^1]: ...``, ``¹ ...``, ``[1] ...``) and PDFs (bottom-of-page
smaller-font blocks) are automatically excluded from main section text, and inline
``[^id]`` markers are stripped from prose.

Retrieve footnotes separately using :func:`~pdfschemaparsing.extract_footnotes` or
:meth:`~pdfschemaparsing.SchemaParser.extract_footnotes`:

.. code-block:: python

   from pdfschemaparsing import extract_footnotes

   # Structured list with page numbers: [{"id": "1", "content": "...", "page": 1}, ...]
   notes = extract_footnotes("annual_report.pdf")

   # Flat {id: content} JSON string
   notes_json = extract_footnotes("annual_report.pdf", as_flat_dict=True, as_json=True)
