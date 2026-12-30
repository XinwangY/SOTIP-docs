# Installation

Linux x86-64, glibc 2.28 or later, Python 3.11.

## 1. Download the tutorials

{download}`Download SOTIP-tutorials.zip <_build/downloads/SOTIP-tutorials.zip>`. Extract it and open a terminal in the `SOTIP-tutorials` folder.

For the package alone, download the source from [GitHub](https://github.com/YSTLab/SOTIP) and run `python3.11 -m pip install .` in the extracted folder.

## 2. Install the tutorial environment

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r docs/requirements-311.txt
python -m pip check
```

## 3. Run a tutorial

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1
python -m ipykernel install --sys-prefix --name sotip --display-name SOTIP
jupyter lab docs/tutorials
```

Select **SOTIP** and **Run → Run All Cells**.

| Tutorial | Notebook | Data |
|---|---|---:|
| [Mouse cortex](tutorials/02_osmfish.ipynb) | {download}`02_osmfish.ipynb <tutorials/02_osmfish.ipynb>` | 1 MB |
| [Visium 151673](tutorials/03_visium.ipynb) | {download}`03_visium.ipynb <tutorials/03_visium.ipynb>` | 118 MB |
| [SIMS liver](tutorials/04_liver.ipynb) | {download}`04_liver.ipynb <tutorials/04_liver.ipynb>` | {download}`Cluster table <tutorials/inputs/liver_clusters.csv>` |

Run notebooks in `docs/tutorials/`. Keep {download}`example_data.py <tutorials/example_data.py>` and the `inputs/` folder beside the notebooks. Data are cached in `data/`. ARI and correlations may vary across systems.

{download}`Pinned versions <requirements-311.txt>` | [Optional packages](customize.md#optional-packages)
