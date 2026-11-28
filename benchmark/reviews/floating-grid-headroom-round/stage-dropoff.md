# Pipeline stage drop-off

Start with the distinct-layout transfer and Portico 075. The fixed lighting suite shows scale on familiar builds. The 69 extra captures measure angle and palette sensitivity on the same 23 layouts. The afternoon panel is a development transfer slice of the fixed suite. Each link has pooled results and a row for every screenshot and method in that comparison.

- [23 distinct layout transfer views](new-layouts.md)
- [69 additional views of the same 23 layouts](additional-views.md)
- [Portico 075 afternoon](portico.md)
- [Water Tower 054 and Crane 081 afternoon](afternoon-controls.md)
- [14 predeclared afternoon controls](afternoon-transfer.md)
- [Fixed Front 100 noon, independent grids](noon.md)
- [Fixed Front 100 morning, independent grids](independent-morning.md)
- [Fixed Front 100 afternoon, independent grids](independent-afternoon.md)
- [Fixed Front 100 noon, harmonic grids and size check](harmonic-noon.md)
- [Fixed Front 100 morning, harmonic grids and size check](harmonic-morning.md)
- [Fixed Front 100 afternoon, harmonic grids and size check](harmonic-afternoon.md)
- [12 development views, neighboring ruler reuse](peer-front100-pilot.md)

## Measurement definitions

| Checkpoint | Count and denominator |
| --- | --- |
| Visible | Distinct, first-hit full-cube vertical faces in the recorded photograph. This is the wall-face denominator. |
| Masked | At least half of a face's visible pixels are inside one retained vertical Surface Finder mask. |
| Seed | Distinct native faces matched by initial atlas and shared-row charts. |
| Expanded | Distinct native faces matched after ordinary chart expansion and repairs. |
| Split eligible | Distinct native faces matched by the actual chart packet offered to assembly, excluding cells marked for the sky veto. This is the first altered input for grid challengers. |
| Oriented wall | Distinct native faces matched by oriented, export-eligible wall charts before the join solver chooses a component. Horizontal proposals are included in the solver but have no wall-face denominator. |
| Visible wall faces matched | Distinct native faces matched by the source quads of blocks actually written in the decoded pack. This counts the correct cell on the photographed wall independently of the final XYZ. |
| Matched face IDs | Matched native faces with the correct material ID on a contributing packed block. |
| Packed blocks | Verified unique decoded local positions. The Java writer has zero placement and ID loss relative to the export it receives. |
| Final placement | Strict and facade geometry and exact block ID scores after one common whole-build alignment. Correct, missed and extra are unique 3D blocks under the strict benchmark, including supported horizontal faces. |

For all grid columns a projected cell must have the recorded face as first-hit owner of at least half the cell pixels and at least 0.50 intersection-over-union with that full projected face. The same face is counted once per image and checkpoint. The count can rise when a later stage recovers a face. A difference between adjacent columns is net attrition, and individual recovered faces can differ. The seed and expansion counts are the ordinary shared source path, recovered by replay only when the final ordinary handoff matched the saved original. A dash indicates unavailable replay. The reference-grid arms inject recorded face geometry at the chart handoff and have their historical stages marked Bypass.

Native wall and final XYZ counts use different populations. See the report overview for mutually exclusive first-failure counts on the actual missed strict blocks. [Architecture](../../../ARCHITECTURE.md) · [Round results](README.md)
