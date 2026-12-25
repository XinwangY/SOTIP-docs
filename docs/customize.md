# Workflow options

## Use existing labels

Download [p4.h5ad](https://ndownloader.figshare.com/files/33285518) to the working directory.

```python
import scanpy as sc
import sotip as st

adata = sc.read_h5ad("p4.h5ad")
key = "group_name"
states = adata.obs[key].cat.categories.to_numpy()
counts = st.MED(adata, key, 20, states)
```

## Compute SHN

```python
st.get_ground_distance(adata, method="uniform", cls_key=key)
st.cal_ME_heterogeneity(adata, key_added="SHN")
```

## Process multiple sections

Set `adata.obs["section"]` to the section IDs. Use at least 20 cells per section.

```python
counts = st.MED_multi(adata, key, 20, batch_obs="section")
```

## Optional packages

| Feature | Install |
|---|---|
| Voronoi plots | `pip install 'shapely>=2,<3'` |
| Serial EMD with `OT_method="POT"` | `pip install POT` |
