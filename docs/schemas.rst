Schemas & Matching
==================

Defining a Schema
-----------------

A :class:`~pdfschemaparsing.DocumentSchema` can be constructed directly in Python or loaded
from a dictionary, list, JSON string, or JSON file path via
:meth:`~pdfschemaparsing.DocumentSchema.from_any`:

* **List of titles**: ``["Abstract", "Introduction", "Conclusion"]``
* **Shorthand dict**: ``{"Methodology": ["Methods", "Materials and Methods"]}``
* **Full config dict**:

  .. code-block:: python

     schema = {
         "ordered": True,
         "fuzzy_threshold": 0.82,
         "capture_preamble": True,
         "include_missing": False,
         "on_missing_required": "raise",
         "allow_paragraph_start_headers": False,
         "sections": [
             {"title": "Abstract", "required": True},
             {
                 "title": "System Architecture and Implementation",
                 "subsections": [
                     {"title": "PDF Line Reconstruction"},
                     {"title": "Fuzzy Header Matching"},
                 ],
             },
             {"title": "Conclusion", "aliases": ["Final Remarks"]},
         ],
     }

Nested Subsections & Fuzzy Matching
-----------------------------------

:class:`~pdfschemaparsing.SectionSpec` supports arbitrary nesting via ``subsections``.
When headings have minor OCR typos (e.g., ``"Abstrct"`` instead of ``"Abstract"``) or
wrap across two lines, ``fuzzy_threshold`` (default ``0.85``) controls how close a
canonicalized heading must be to match.

Custom Regex Patterns
---------------------

For specialized headings (such as SEC 10-K items), supply a ``pattern`` regex on any
:class:`~pdfschemaparsing.SectionSpec`:

.. code-block:: python

   from pdfschemaparsing import DocumentSchema, SectionSpec, SchemaParser

   schema = DocumentSchema(
       ordered=True,
       sections=[
           SectionSpec(
               title="Business Overview",
               pattern=r"^item\s+1[\.\:\s]+business",
               required=True,
           ),
           SectionSpec(
               title="Risk Factors",
               pattern=r"^item\s+1a[\.\:\s]+risk\s+factors",
               required=True,
           ),
       ],
   )

Consecutive Repeating Sections
------------------------------

For consecutive headings such as ``"Chapter 1"``, ``"Chapter 2: Advanced Layout Recovery"``,
or ``"Chapter III - Applications"`` that share the same subsection template, use placeholder
syntax (``"{n}"``, ``"{roman}"``, ``"{alpha}"``, ``"*"``) or set ``repeatable=True``:

.. code-block:: python

   schema = {
       "ordered": True,
       "sections": [
           {"title": "Preface"},
           {
               "title": "Chapter {n}",
               "subsections": [
                   {"title": "Motivation", "aliases": ["Background"]},
                   {"title": "Summary", "aliases": ["Takeaways"]},
               ],
           },
       ],
   }

Missing Required Sections
-------------------------

Sections marked ``required=True`` are checked during segmentation. Control behavior via
``on_missing_required``:

* ``"raise"`` (default): Raises :exc:`~pdfschemaparsing.MissingRequiredSectionError`.
* ``"warn"``: Emits :exc:`~pdfschemaparsing.MissingRequiredSectionWarning`.
* ``"ignore"``: Continues silently.

Paragraph-Start (Run-In) Headings
---------------------------------

By default, inline headings require a delimiter such as a colon or dash
(e.g., ``**Abstract:** This paper...``). If your documents use run-in headings
that simply start a paragraph without a colon (e.g., ``Abstract This paper...``
or ``1. Introduction In recent years...``), set ``allow_paragraph_start_headers=True``
on :class:`~pdfschemaparsing.DocumentSchema` (or in the schema config dict):

.. code-block:: python

   schema = {
       "allow_paragraph_start_headers": True,
       "sections": ["Abstract", "Introduction", "Conclusion"],
   }
