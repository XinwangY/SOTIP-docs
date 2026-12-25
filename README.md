# SOTIP documentation

Installation, API reference and three tutorials for [SOTIP](https://github.com/YSTLab/SOTIP).

| Tutorial | Dataset |
|---|---|
| [Spatial heterogeneity](docs/tutorials/02_osmfish.ipynb) | osmFISH mouse cortex |
| [Spatial domain identification](docs/tutorials/03_visium.ipynb) | Visium 151673 |
| [Differential microenvironment analysis](docs/tutorials/04_liver.ipynb) | SIMS liver |

## Build locally

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r docs/requirements.txt
python -m sphinx -W -b html docs docs/_build/html
python -m http.server 8000 --bind 127.0.0.1 --directory docs/_build/html
```

Open the address printed by the server. See [Installation](docs/install.md) to run the notebooks.

## Sources

[Yuan et al., Nature Communications (2022)](https://doi.org/10.1038/s41467-022-34867-5) |
[Datasets](https://doi.org/10.6084/m9.figshare.18516128.v1)
