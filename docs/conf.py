"""Sphinx configuration for PDFSchemaParsing documentation."""

from __future__ import annotations

from pathlib import Path
import sys

# Ensure src/ is importable for sphinx.ext.autodoc
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))

project = "PDFSchemaParsing"
author = "PDFSchemaParsing Contributors"
copyright = "2026, PDFSchemaParsing Contributors"
release = "0.0.2a1"
version = "0.0.2a1"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    "sphinx.ext.intersphinx",
    "myst_parser",
]

exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# Napoleon settings (Google-style docstrings)
napoleon_google_docstring = True
napoleon_numpy_docstring = False
napoleon_include_init_with_doc = True
napoleon_include_private_with_doc = False
napoleon_include_special_with_doc = False
napoleon_use_param = True
napoleon_use_rtype = True

# Autodoc settings
autodoc_member_order = "bysource"
autodoc_typehints = "description"
autodoc_default_options = {
    "members": True,
    "undoc-members": True,
    "show-inheritance": True,
}

# Intersphinx
intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
}

# HTML output
html_theme = "furo"
html_title = "PDFSchemaParsing"
