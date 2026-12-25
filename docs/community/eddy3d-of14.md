---
title: "OpenFOAM 14 foamRun, incompressibleFluid (Eddy3D Outdoor case writer)"
parent: "Community results"
nav_order: 7
has_children: false
generated: true
description: "OpenFOAM 14 foamRun, incompressibleFluid (Eddy3D Outdoor case writer): a community submission scored against the AIJ cases by this repository's build."
---

# OpenFOAM 14 foamRun, incompressibleFluid (Eddy3D Outdoor case writer)

Self-reported inputs, scored by this repository's build ([method]({{ '/validation/method/' | relative_url }})). The submitted values are under [`submissions/eddy3d-of14/`](https://github.com/Eddy3D-Dev/AIJ-Data-Validation/tree/main/submissions/eddy3d-of14) and served as [`/api/submissions/eddy3d-of14.json`]({{ '/api/submissions/eddy3d-of14.json' | relative_url }}).

| Field | Value |
|---|---|
| solver | OpenFOAM foamRun, incompressibleFluid (Eddy3D Outdoor case writer) |
| version | 14 |
| url | <https://openfoam.org> |
| author | Sustainable Urban Systems Lab |
| licence | CC-BY-4.0 |
| contact | <https://github.com/Eddy3D-Dev/AIJ-Data-Validation/discussions> |
| inlet | the tunnel\'s own tabulated inflow (the workbook\'s Inflow sheet), 10 m/s at 500 m |
| mesh | snappyHexMesh, full scale, 4 m building cells and 2 m on the edges, 2,194,065 cells; the cells sealed off between buildings are removed before the snap |
| turbulence\_model | realizable k-epsilon, nutMaxCoeff 1.5e8 |
| compute | 2000 iterations, steady, 32 ranks, 32 min |
| units | normalised |
| notes | Case F, wind from NNW only. Probed at the STL\'s own ground plus the instrument height (the served run\'s agl frame), over the model\'s own approach speed at 500 m, 9.849 m/s. checkMesh fails one check (41 highly skew faces, maximum skewness 14.8), so the solve ran on Eddy3D\'s hardened numerics, and it ended at the iteration limit. At this cell size the gaps between buildings under about 4 m hold little or no mesh; a 6.8 M cell mesh that fills them moves the speed at a tunnel point by 0.018 of $$U(500\text{ m})$$ on average, and no tunnel point stands in one. |

{% include nomenclature.md %}

## Case F — Shinjuku district

### config default, campaign field, wind\_direction\_deg 337.5

| Score | R | FAC2 | FB | Hit rate | n | coverage |
|---|---|---|---|---|---|---|
| $$\sqrt{\lvert\mathbf{U}\rvert^2 + 2k}$$ | +0.851 | 1.000 | +0.009 | 0.538 | 13 | 13/13 |
| $$\lvert\mathbf{U}\rvert$$ | +0.828 | 0.923 | +0.170 | 0.385 | 13 | 13/13 |
{: .scores }

### config default, campaign wind\_tunnel, wind\_direction\_deg 337.5

| Score | R | FAC2 | FB | Hit rate | n | coverage |
|---|---|---|---|---|---|---|
| $$\sqrt{\lvert\mathbf{U}\rvert^2 + 2k}$$ | +0.927 | 1.000 | -0.012 | 0.615 | 13 | 13/13 |
| $$\lvert\mathbf{U}\rvert$$ | +0.919 | 0.923 | +0.147 | 0.462 | 13 | 13/13 |
{: .scores }

### config h20, campaign wind\_tunnel, wind\_direction\_deg 337.5

| Score | R | FAC2 | FB | Hit rate | n | coverage |
|---|---|---|---|---|---|---|
| $$\sqrt{\lvert\mathbf{U}\rvert^2 + 2k}$$ | +0.754 | 0.923 | +0.001 | 0.769 | 13 | 13/13 |
| $$\lvert\mathbf{U}\rvert$$ | +0.751 | 0.923 | +0.097 | 0.615 | 13 | 13/13 |
{: .scores }

### config h5, campaign wind\_tunnel, wind\_direction\_deg 337.5

| Score | R | FAC2 | FB | Hit rate | n | coverage |
|---|---|---|---|---|---|---|
| $$\sqrt{\lvert\mathbf{U}\rvert^2 + 2k}$$ | +0.954 | 1.000 | +0.014 | 0.714 | 7 | 7/7 |
| $$\lvert\mathbf{U}\rvert$$ | +0.936 | 0.857 | +0.193 | 0.714 | 7 | 7/7 |
{: .scores }
