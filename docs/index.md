# SOTIP

Quantify spatial heterogeneity, identify tissue domains and compare microenvironments across samples.

[Install SOTIP](install.md) | [GitHub](https://github.com/YSTLab/SOTIP) | [API reference](api.md) | [Paper](https://doi.org/10.1038/s41467-022-34867-5) | [Data](https://doi.org/10.6084/m9.figshare.18516128.v1)

## Tutorials

| Analysis | Dataset | Output |
|---|---|---|
| [Spatial heterogeneity](tutorials/02_osmfish.ipynb) | osmFISH mouse cortex | SHN by cortical layer |
| [Spatial domain identification](tutorials/03_visium.ipynb) | Visium 151673 | Seven domains and ARI |
| [Differential microenvironment analysis](tutorials/04_liver.ipynb) | SIMS liver cluster summary | Fibrosis enrichment |

![Manual annotation and SOTIP domains with 10 spatial and 200 EMD neighbors in Visium section 151673](tutorials/figures/visium_151673_k200_seed4.png)

```{toctree}
:hidden:
:maxdepth: 1
:caption: Getting started

install
```

```{toctree}
:hidden:
:maxdepth: 1
:caption: Tutorials

tutorials/02_osmfish
tutorials/03_visium
tutorials/04_liver
```

```{toctree}
:hidden:
:maxdepth: 1
:caption: Reference

customize
api
CHANGELOG
```
