# Floating reconstruction architecture

Appearance Grid is the default Floating method on `main`. It measures and joins surfaces from one RGB screenshot using the Java 26.3 texture atlas and pinned vision models. The build can be suspended in midair. Each exported block needs visible face evidence in the source image. [Product intent](PRODUCT_INTENT.md)

```mermaid
flowchart TD
    I["Source image"] --> F["Surface Finder · normals, depth and visible masks"]
    F --> S["Reject wholly sky or cloud proposals"]
    S --> C["Block Counter · native atlas grids and shared corner rows"]
    A["Java texture atlas"] --> C
    C --> X["Expand supported faces · guarded ruler and corner repairs"]
    X --> D["Split eligible charts by depth · mark sky-covered cells"]
    D --> P["Refit visible wall grids · native texture repeats and sprite anchors"]
    A --> P
    P --> J["Orient and join walls and supported horizontal faces"]
    J --> G["Select one connected group and apply the export veto"]
    G --> E["Write and verify Java datapack at a local origin"]
    E --> Q["Benchmark · decode and score one whole-build translation"]
    T["Recorded camera and visible reference blocks"] -.-> Q
```

| Stage | What it does | What you can inspect |
| --- | --- | --- |
| Surface Finder | Pinned MoGe-2 normals and Depth Anything V2 relative depth guide the source masks. A border-connected sky check removes wholly background proposals before counting. | Native mask outlines, masked crops and the surfaces handoff. |
| Block Counter and shared rows | Straightened views give initial grid estimates. Native samples and atlas texture matches corroborate unit-face pitch, grid origin and material IDs. Shared rows at observed corner junctions register neighboring walls and support additional chart seeds. | Counts, source charts, atlas witnesses and shared-row decisions. |
| Surface expansion and repairs | Resample projected unit faces against native image pixels, expand within photographed support and rank block IDs. The frozen guards can contract an implausibly dense chart, replace its ruler with a verified edge-aligned repeat, or repair a shared-corner pair. | Chart cells, contraction and ruler decisions, and selected corner repairs. |
| Split-border checks | Eligible charts group their existing cells by native depth region and keep the fitted ruler. A second sky check votes across each projected cell footprint and marks covered cells for exclusion from the export. | Depth child charts and per-chart projected sky vetoes. |
| Appearance Grid | On the largest eligible walls, texture repeats and separated sprite anchors propose new unit size and alignment. A replacement must improve photographed sprite evidence, and its exported cells must have direct atlas support or match a verified tile on the same grid. | Proposed replacements and retained cell counts in `decisions.json`, and final input grids in `charts.json`. |
| Relative assembly | Orient charts with signed local axes and propose joins from shared edges and compatible coplanar grids. An observed top or underside needs corroborating rims from two perpendicular walls. Rank connected groups on complete charts and apply the sky veto to the selected group's exported cells. Use that group as an anchor. An isolated appearance grid can attach across a gap. If reciprocal reprojected offsets fail, two independent unit-size estimates can locate the grid on the same plane. The accumulated additions must fit without a collision or outweighing the fixed group. If the original orientation reference was rejected, find a reference among the selected wall charts with established axes. | Assembly orientation, joins, selected origins, and the `appearance_checks`, `coplanar_placement_checks` and optional `orientation_anchor` entries in `assembly.json`. |
| Projected atlas materials | Re-rank IDs on exported wall cells with sufficient source coverage. Project atlas texels through the native screenshot sample locations. The grayscale and exposure-aware scores must agree on the new ID, with a sufficient margin over alternatives. Compatible current IDs keep their existing identity. | Eligible and changed material counts under `projected_material` in `assembly.json`. |
| Export and scoring | The Java 26.3 pack writer verifies decoded coordinates and IDs against the selected group. The benchmark registers the exported orientation, applies one whole-build integer XYZ translation, and compares strict and facade placement and exact block IDs on the same transform. | Pack, case scores and aligned placement evidence. |

The [single-image CLI](README.md#run-floating) and [Front 100 replay launcher](benchmark/FLOATING_SHARED_DATASETS.md#replay-front-100) call the same [predictor](engine/floating.py). It keeps the input charts in `charts.json`, the charts considered during assembly in `oriented-charts.json`, and the selected group and orientation in `assembly.json`. Scene recreation and reference-assisted diagnostics can read recorded poses, labels and world coordinates. Benchmark scoring uses those records after prediction.

The [detailed pipeline and stage report](benchmark/FLOATING_PIPELINE.md) explain the archived V1 comparison with the guarded depth-first refit and how to inspect saved handoffs. The [mobile review guide](benchmark/MOBILE_REVIEW.md) covers source masks, visible references, attempted grids and exported blocks.

## Archived floor-and-camera architecture

The previous pavement-based pipeline establishes viewing scale from the staging floor and uses that fit for projected placement. Its diagram, call paths and scoring notes are preserved at `e3bd220` on the `floor-with-camera` branch. [Archived architecture](https://github.com/jeremyepling/minecraft-image-reconstruction/blob/e3bd220188f224a0a6cf2841c8f495fd0ac9d090/ARCHITECTURE.md) · [Archived README](https://github.com/jeremyepling/minecraft-image-reconstruction/blob/e3bd220188f224a0a6cf2841c8f495fd0ac9d090/README.md)
