# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Path setup --------------------------------------------------------------

# If extensions (or modules to document with autodoc) are in another directory,
# add these directories to sys.path here. If the directory is relative to the
# documentation root, use os.path.abspath to make it absolute, like shown here.
#

autoapi_dirs = ['../src']

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'ICPy'
copyright = '2022, Jan Gleixner'
author = 'Jan Gleixner'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
	'sphinx.ext.autodoc',
	'sphinx.ext.viewcode',
	'myst_parser',
	'sphinx.ext.napoleon', # for numpy/google style docstrings
	'sphinx.ext.githubpages', # adds .nojekyll file
	'sphinx_sitemap',
]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'furo'
html_static_path = ['_static']

# Sitemap and canonical URLs
html_baseurl = 'https://jan.gleixner.xyz/ICPy/'
sitemap_url_scheme = '{link}'
sitemap_excludes = ['search.html', 'genindex.html', 'py-modindex.html', '_modules/*']
