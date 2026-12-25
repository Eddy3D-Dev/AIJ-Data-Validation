---
title: "Case L"
parent: "Cases"
nav_order: 12
has_children: true
has_toc: false
generated: true
description: "Case L — 9 x 14 cube array, line source, non-isothermal: 14 rows by 9 columns of 0.06 m cubes with a tracer line source on the floor across the tunnel, in an unstably stratified boundary layer: velocity, temperature, concentration and their fluxes at 344 points in the streets and over the roofs."
---

# Case L

14 rows by 9 columns of 0.06 m cubes with a tracer line source on the floor across the tunnel, in an unstably stratified boundary layer: velocity, temperature, concentration and their fluxes at 344 points in the streets and over the roofs.
{: .fs-5 .fw-300 .lede }

[Reference data]({{ '/cases/case-l/data/' | relative_url }}){: .btn .btn-primary } [Validation]({{ '/cases/case-l/validation/' | relative_url }}){: .btn } [Case as JSON]({{ '/api/cases/L.json' | relative_url }}){: .btn }

<figure class="figure render">
<a href="{{ '/assets/geometry/case-l.png' | relative_url }}"><img src="{{ '/assets/web/case-l.png' | relative_url }}" width="1600" height="800" loading="lazy" alt="Case L — 9 x 14 cube array, line source, non-isothermal"></a>
<figcaption>14 x 9 array of 0.06 m cubes on a 0.12 m pitch (model scale); the orange line is the floor tracer source between rows 7 and 8; the wind blows along +x.</figcaption>
</figure>

## At a glance

| Fact | Value |
|---|---|
| Array | 14 rows (along x) by 9 columns (across y) of cubes, $$H = 0.06\thinspace\mathrm{m}$$, pitch 0.12 m (street width = H, plan area ratio 25 %), published as BD\_caseL.stl; the data paper calls it \'9 rows by 14 columns\' |
| Reynolds number $$\mathrm{Re_H}$$ | 5600 |
| $$U_H$$ (m/s) | 1.339415 |
| Wind directions (°) | 0 |
| Measurement planes | 8 heights (4 .. 150 mm) at 27 locations in the streets near the source, 4 heights (70 .. 150 mm) at 14 locations above the blocks, 3 heights (4 .. 30 mm) at 24 locations around |
| Measured | 344 rows over 344 points: $$U$$, $$V$$, $$W$$, $$\overline{u'u'}$$, $$\overline{v'v'}$$, $$\overline{w'w'}$$, $$k$$, $$\overline{u'v'}$$, $$\overline{u'w'}$$, $$C$$, $$c_{\mathrm{rms}}$$, $$c^\ast$$, $$T$$, $$T_{\mathrm{rms}}$$, $$\overline{u'c'}$$, $$\overline{v'c'}$$, $$\overline{w'c'}$$, $$\overline{u'\theta'}$$, $$\overline{v'\theta'}$$, $$\overline{w'\theta'}$$ |

{% include nomenclature.md %}

## Validation

| Engine | Status | Compared with | R (range) | FAC2 (range) |
|---|---|---|---|---|
| OpenFOAM 12 (UMF) | <span class="label label-green status">scored</span> | Wind tunnel | -0.04 … +0.94 | 0.18 … 1.00 |
| OpenLB | <span class="label label-yellow status">pending</span> | — | — | — |
| FluidX3D | <span class="label label-yellow status">pending</span> | — | — | — |
| ML surrogate | <span class="label label-yellow status">pending</span> | — | — | — |
| OpenFOAM 12 ([eddy3d-of12-nutcap-lifted]({{ '/community/eddy3d-of12-nutcap-lifted/' | relative_url }})) | <span class="label label-green status">scored</span> <span class="label label-grey">community</span> | Wind tunnel | +0.00 … +0.94 | 0.20 … 1.00 |
{: .scores }

*Community* rows are self-reported runs, scored by this repository's build. Their ranges are over every score of a run, the engines' over their headline scores. To compare runs, use the [leaderboard]({{ '/cases/case-l/validation/' | relative_url }}#leaderboard): it ranks the runs on the same quantities.

{: .warning-title }
> Before you compare
>
> - The cleaned table is in SI units and one frame, with this case's corrections applied once. Do not apply them again.
> - Origin: bottom centre of the windward wall of the 9th row (of 14) of the central column: $$x = 0$$ is that wall, $$y = 0$$ the centre line of the central column. Length unit: m (model scale).
> - 10 known issues in the published files are listed under [Known data issues]({{ '/cases/case-l/data/' | relative_url }}#known-data-issues).
