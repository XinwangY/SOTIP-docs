"""Render notebooks and bundle the files used by the installation guide."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

project = "SOTIP"
extensions = ["myst_nb"]
html_theme = "sphinx_rtd_theme"
html_theme_options = {"version_selector": False, "language_selector": False}
html_show_copyright = False
html_show_sourcelink = False
nb_execution_mode = "off"
exclude_patterns = ["_build", "**/.ipynb_checkpoints"]
myst_heading_anchors = 3


def build_download(app):
    docs = Path(app.srcdir)
    archive = docs / "_build/downloads/SOTIP-tutorials.zip"
    archive.parent.mkdir(parents=True, exist_ok=True)
    files = [
        "requirements-311.txt",
        "tutorials/example_data.py",
        "tutorials/02_osmfish.ipynb",
        "tutorials/03_visium.ipynb",
        "tutorials/04_liver.ipynb",
        "tutorials/inputs/liver_clusters.csv",
        "tutorials/figures/02_osmfish.png",
        "tutorials/figures/osmfish_maps.png",
        "tutorials/figures/visium_151673_k200_seed4.png",
        "tutorials/figures/04_liver.png",
    ]
    with ZipFile(archive, "w", compression=ZIP_DEFLATED) as bundle:
        for name in files:
            bundle.write(docs / name, "SOTIP-tutorials/docs/" + name)


def setup(app):
    app.connect("builder-inited", build_download)
