Quickstart
==========

Basic Markdown Parsing
----------------------

You can pass a schema as a list of titles, a shorthand
``{"Canonical Title": ["Alias 1", "Alias 2"]}`` dictionary, or a full
:class:`~pdfschemaparsing.DocumentSchema` configuration.

.. code-block:: python

   from pdfschemaparsing import parse_markdown

   markdown_text = """
   I.   EXECUTIVE\u00a0\u00a0SUMMARY
   ================================
   Our Q3 deployment reduced latency by 35%   across all edge nodes.

   ### Section 2: Materials & Methods:
   We benchmarked   1,200 requests per second using synthetic workloads.

   **3) Key   Findings**
   Throughput remained stable under peak load.

   ---
   **Conclusion:** The new architecture is ready for production.
   """

   schema = {
       "Executive Summary": ["Overview", "Summary"],
       "Methodology": ["Materials and Methods", "Methods"],
       "Results": ["Key Findings", "Experimental Results"],
       "Conclusion": ["Concluding Remarks"],
   }

   # Flat dictionary mapping {title: inner_text} as JSON
   flat_json = parse_markdown(markdown_text, schema, as_flat_dict=True, as_json=True)
   print(flat_json)

Output with ``as_flat_dict=True``:

.. code-block:: json

   {
     "Executive Summary": "Our Q3 deployment reduced latency by 35% across all edge nodes.",
     "Methodology": "We benchmarked 1,200 requests per second using synthetic workloads.",
     "Results": "Throughput remained stable under peak load.",
     "Conclusion": "The new architecture is ready for production."
   }

Omit ``as_flat_dict=True`` to receive the structured format including ``original_heading``,
``matched_header``, and ``subsections``.

Reusing ``SchemaParser``
------------------------

For parsing multiple documents with the same schema, instantiate
:class:`~pdfschemaparsing.SchemaParser` once and call :meth:`~pdfschemaparsing.SchemaParser.parse`,
:meth:`~pdfschemaparsing.SchemaParser.parse_pdf`, or
:meth:`~pdfschemaparsing.SchemaParser.parse_markdown`:

.. code-block:: python

   from pathlib import Path
   from pdfschemaparsing import SchemaParser

   parser = SchemaParser(
       {
           "y_tolerance": 3.5,
           "strip_running_headers": True,
           "include_missing": True,
           "sections": [
               {"title": "Executive Summary", "aliases": ["Summary"]},
               {"title": "Financial Performance", "aliases": ["Financials"]},
               {"title": "Appendix"},
           ],
       }
   )

   result = parser.parse(Path("annual_report.pdf"), as_flat_dict=True)
