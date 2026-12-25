---
title: "Case C"
parent: "Cases"
nav_order: 3
has_children: true
has_toc: false
generated: true
description: "Case C — 3 × 3 block array: 3 x 3 array of 0.20 m cubes, centre block at 0D / 1D / 2D, pedestrian-height scalar speed (thermistor), 3 wind directions."
---

# Case C

3 x 3 array of 0.20 m cubes, centre block at 0D / 1D / 2D, pedestrian-height scalar speed (thermistor), 3 wind directions.
{: .fs-5 .fw-300 .lede }

[Reference data]({{ '/cases/case-c/data/' | relative_url }}){: .btn .btn-primary } [Validation]({{ '/cases/case-c/validation/' | relative_url }}){: .btn } [Case as JSON]({{ '/api/cases/C.json' | relative_url }}){: .btn }

| | | |
|---|---|---|
| <a href="{{ '/assets/geometry/case-c-0d.png' | relative_url }}"><img src="{{ '/assets/web/case-c-0d.png' | relative_url }}" width="1600" height="800" loading="lazy" alt="Case C — 3 × 3 block array, 0D"></a><br><span class="caption">0D: the centre block removed.</span> | <a href="{{ '/assets/geometry/case-c-1d.png' | relative_url }}"><img src="{{ '/assets/web/case-c-1d.png' | relative_url }}" width="1600" height="800" loading="lazy" alt="Case C — 3 × 3 block array, 1D"></a><br><span class="caption">1D: the centre block as tall as its neighbours, D = 0.20 m.</span> | <a href="{{ '/assets/geometry/case-c-2d.png' | relative_url }}"><img src="{{ '/assets/web/case-c-2d.png' | relative_url }}" width="1600" height="800" loading="lazy" alt="Case C — 3 × 3 block array, 2D"></a><br><span class="caption">2D: the centre block twice as tall, 2D = 0.40 m.</span> |
{: .figures }

<p class="caption">The three configurations of the centre block, on one scale; 120 measurement points each, at three wind directions.</p>

## At a glance

| Fact | Value |
|---|---|
| Array | 3 x 3 cubes, $$D = 0.20\thinspace\mathrm{m}$$, block centres at x, y in {-0.4, 0, +0.4} m (pitch 0.40 m = 2D, street width D) |
| Reynolds number $$\mathrm{Re_D}$$ | 52,000 |
| $$U_H$$ (m/s) | 3.654 |
| Wind directions (°) | 0, 22.5, 45 |
| Measurement height (m) | 0.02 |
| Measured | 1,080 rows over 120 points: $$V_{\mathrm{s}}$$ |

{% include nomenclature.md %}

## Validation

| Engine | Status | Compared with | R (range) | FAC2 (range) |
|---|---|---|---|---|
| OpenFOAM 12 | <span class="label label-green status">scored</span> | Wind tunnel | +0.74 … +0.91 | 0.55 … 0.98 |
| OpenLB | <span class="label label-grey status">not comparable</span> | — | — | — |
| FluidX3D | <span class="label label-yellow status">pending</span> | — | — | — |
| ML surrogate | <span class="label label-green status">scored</span> | Wind tunnel | +0.07 … +0.21 | 0.44 … 0.88 |
| OpenFOAM 12 ([eddy3d-of12-nutcap-lifted]({{ '/community/eddy3d-of12-nutcap-lifted/' | relative_url }})) | <span class="label label-green status">scored</span> <span class="label label-grey">community</span> | Wind tunnel | +0.73 … +0.92 | 0.57 … 0.99 |
{: .scores }

*Community* rows are self-reported runs, scored by this repository's build. Their ranges are over every score of a run, the engines' over their headline scores. To compare runs, use the [leaderboard]({{ '/cases/case-c/validation/' | relative_url }}#leaderboard): it ranks the runs on the same quantities.

{: .warning-title }
> Before you compare
>
> - The cleaned table is in SI units and one frame, with this case's corrections applied once. Do not apply them again.
> - Origin: array centre on the ground plane (centre of the middle block). Length unit: m (model scale).
> - Wind direction: in the CSV\'s own frame WD rotates the wind from $$+x$$ TOWARD -y. Figure 3 of the data paper draws the fan rotating toward $$+y$$. The two disagree by a y-sign flip; this release keeps the CSV frame. The disagreement is invisible at $$\mathrm{WD} = 0$$.
> - 6 known issues in the published files are listed under [Known data issues]({{ '/cases/case-c/data/' | relative_url }}#known-data-issues).
