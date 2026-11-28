# Floating reconstruction architecture

Expanded Split-Border is the default Floating method on `main`. It measures and joins surfaces from one RGB screenshot using the selected Java texture atlas and pinned vision models. The build can be suspended in midair. Each exported block needs visible face evidence in the source image. [Product intent](PRODUCT_INTENT.md)

```mermaid
flowchart TD
    I["Source image"] --> F["Surface Finder · normals, depth and visible masks"]
    F --> S["Reject wholly sky or cloud proposals"]
    S --> C["Block Counter · native atlas grids and shared corner rows"]
    A["Java texture atlas"] --> C
    C --> X["Expand supported faces · guarded ruler and corner repairs"]
    X --> D["Split eligible charts by depth · mark sky-covered cells"]
    D --> O["Orient walls and propose supported horizontal faces"]
    O --> J["Solve joins and rank connected components"]
    J --> G["Export the winning component with per-cell vetoes"]
    G --> E["Write and verify Java datapack at a local origin"]
    E --> Q["Benchmark · decode and score one whole-build translation"]
    T["Recorded camera and visible reference blocks"] -.-> Q
```

| Stage | What it does | What you can inspect |
| --- | --- | --- |
| Surface Finder | Pinned MoGe-2 normals and Depth Anything V2 relative depth guide the source masks. A border-connected sky check removes wholly background proposals before counting. | Native mask outlines, masked crops and the surfaces handoff. |
| Block Counter and shared rows | Straightened views give initial grid estimates. Native samples and atlas texture matches corroborate unit-face pitch, grid origin and material IDs. Shared rows at observed corner junctions register neighboring walls and support additional chart seeds. | Counts, source charts, atlas witnesses and shared-row decisions. |
| Surface expansion and repairs | Resample projected unit faces against native image pixels, expand within photographed support and rank block IDs. The frozen guards can contract an implausibly dense chart, replace its ruler with a verified edge-aligned repeat, or repair a shared-corner pair. | Chart cells, contraction and ruler decisions, and selected corner repairs. |
| Split-border checks | Eligible charts group their existing cells by native depth region and keep the fitted ruler. A second sky check votes across each projected cell footprint and marks covered cells for exclusion from the export. | Depth child charts and projected sky eligibility in `charts.json`. |
| Orientation and horizontal faces | Recover signed local axes for wall charts. Propose an observed top or underside when rims from two perpendicular walls corroborate it. | The oriented chart record in `oriented-charts.json`, including the cells marked for export exclusion. |
| Joins and component selection | Solve joins from compatible shared edges and coplanar rulers. Rank connected groups on the complete charts. The winning component supplies its assembled block coordinates and material IDs, with the export veto applied to sky-covered contributions. | Successful joins, selected charts, local origins, conflicts and retained contributions in `assembly.json` and the decoded pack. |
| Java export | Write the Java 26.3 datapack at a local origin and verify its decoded coordinates and IDs against the in-memory export. | Decoded coordinates and block IDs in `reconstruction.zip`. |
| Benchmark | Register the exported orientation, apply one whole-build integer XYZ translation, and compare strict and facade placement and exact block IDs on the same transform. A separate native-image audit matches projected grid cells to visible wall faces before scoring 3D placement. | Case scores, aligned placements and per-stage wall-face counts. |

The [single-image CLI](README.md#run-floating) and [Front 100 replay launcher](benchmark/FLOATING_SHARED_DATASETS.md#replay-front-100) call the same [predictor](engine/floating.py). It keeps the input charts in `charts.json`, the charts considered during assembly in `oriented-charts.json`, and the selected group and orientation in `assembly.json`. Scene recreation and reference-assisted diagnostics can read recorded poses, labels and world coordinates. Benchmark scoring uses those records after prediction.

The [detailed pipeline and stage report](benchmark/FLOATING_PIPELINE.md) explain the archived V1 comparison with the guarded depth-first refit and how to inspect saved handoffs. The [mobile review guide](benchmark/MOBILE_REVIEW.md) covers source masks, visible references, attempted grids and exported blocks.

For a stage drop-off comparison, count distinct full-cube wall faces on the photograph through the retained masks, initial chart seeds, expanded rulers, split-border eligibility, oriented charts and final pack. Use the same recorded first-hit face and projected overlap rule at every grid handoff. The wall-face count and the strict 3D block count have different denominators because a block can have multiple visible faces and the reconstruction can include visible horizontal faces. Material recognition starts in the chart stages and can change during resampling. The benchmark can evaluate that material on the photographed face or on the globally registered 3D block. [Checkpoint replay](benchmark/floating_grid_checkpoints.py) · [Wall grid audit](benchmark/floating_wall_grid_headroom.py)

## Archived floor-and-camera architecture

The previous pavement-based pipeline establishes viewing scale from the staging floor and uses that fit for projected placement. Its diagram, call paths and scoring notes are preserved at `e3bd220` on the `floor-with-camera` branch. [Archived architecture](https://github.com/jeremyepling/minecraft-image-reconstruction/blob/e3bd220188f224a0a6cf2841c8f495fd0ac9d090/ARCHITECTURE.md) · [Archived README](https://github.com/jeremyepling/minecraft-image-reconstruction/blob/e3bd220188f224a0a6cf2841c8f495fd0ac9d090/README.md)
