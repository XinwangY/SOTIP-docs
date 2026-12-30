# API reference

## Input

Use one preprocessed AnnData object per section for domain mapping.

| Field | Value |
|---|---|
| `adata.X` | Observations × features |
| `adata.obs_names` | Unique IDs in matrix order |
| `adata.obsm["spatial"]` | Finite coordinates in matrix order |
| `adata.obs[cls_key]` | Categorical labels for existing states |

## Spatial domains

```python
import sotip as st

adata.X = adata.X.astype("float64")
result = st.spatial_domain_mapping(
    adata, n_pcs=100, expression_neighbors=15,
    expression_resolution=2, spatial_neighbors=10,
    emd_neighbors=200, min_cls=7, resolution=1.0, pca_threads=1,
)
labels = result.obs["leiden_EMD_merge"]
```

The wrapper uses the default seed. The [Visium tutorial](tutorials/03_visium.ipynb) sets the expression clustering seed in Scanpy.

| Function | Output |
|---|---|
| `st.expression_graph` | PCA, UMAP, graph, `obs["leiden"]` |
| `st.prepare_microenvironments` | Counts, distances, SHN |
| `st.pairwise_emd` | Store the matrix in `obsp["ME_EMD_mat"]` |
| `st.spatial_domains` | EMD graph, `obs["leiden_EMD_merge"]` |

## Neighborhoods

| Function | Output |
|---|---|
| `st.MED` | Counts in `obsm["ME"]`, indices in `uns["MEidx"]` |
| `st.MED_multi` | Counts within sections in `obsm["ME"]` |
| `st.get_ground_distance` | State distances in `uns["GD"]` |
| `st.cal_ME_heterogeneity` | SHN in `obs["ME_heter"]` by default |

## Statistics

| Function | Output |
|---|---|
| `st.get_bernoulli_entropy` | Binary entropy in bits |
| `st.get_EH_pd` | Cluster sizes, mean SHN, group shares and entropy for two groups |
| `st.polarization` | Rank-sum p-values and FDRs for two domains |

`batch_1_p` gives the second group’s share in category order.
`batch_1_p_norm` adjusts for group size. `entropy_norm` uses adjusted shares.
