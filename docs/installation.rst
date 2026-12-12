Installation
============

``pdf-schema-parsing`` requires **Python 3.10+**.

Base Installation (Markdown & Plain Text)
-----------------------------------------

The core package has zero third-party runtime dependencies:

.. code-block:: bash

   pip install pdf-schema-parsing

Optional PDF Backends
---------------------

To parse PDF documents, install one of the optional PDF backends:

* **pypdf** (recommended default, **BSD-3-Clause** license):

  .. code-block:: bash

     pip install "pdf-schema-parsing[pdf]"

* **PyMuPDF** (optional alternative, **AGPL-3.0** or commercial license):

  .. code-block:: bash

     pip install "pdf-schema-parsing[pymupdf]"

When ``backend="auto"`` (the default), ``pdfschemaparsing`` tries ``pypdf`` first and
falls back to ``pymupdf`` if ``pypdf`` is not installed. You can also pass
``backend="pypdf"`` or ``backend="pymupdf"`` explicitly.

Development & Documentation
---------------------------

To run the test suite or build the documentation locally:

.. code-block:: bash

   git clone https://github.com/your-org/PDFSchemaParsing.git
   cd PDFSchemaParsing
   pip install -e ".[dev]"
   pytest -v
