# Native grid training scenes

`floating-grid-curriculum-v1` captures whole floating structures in vanilla Java 26.3. Each PNG is one source image. The purpose is to distinguish a one-block pitch from mortar lines, plank courses, grain, repeated pairs of blocks and edges between different surfaces. Choose a grid using source pixels and grade its unit faces and shared corners against that frame's first-hit labels.

| Family | Dimensions in X × Y × Z | Split | Photographed geometry |
| --- | --- | --- | --- |
| Standing wall | 15 × 7 × 1 | Train | Front-facing rows with a known width and broad uniform material patches |
| Paved deck | 13 × 1 × 11 | Train | Long horizontal rows receding along two ground-plane axes |
| Folded wall | 13 × 7 × 7 | Train | Two perpendicular walls, with inside and outside edges across obliques |
| Inset panel | 15 × 9 × 3 | Train | Seven-by-five recess, two blocks deep, with foreground lips, returns and T-junctions |
| Offset balcony | 16 × 9 × 8 | Validation | Shifted overhang projecting beyond its lower support |
| Split portal | 17 × 9 × 11 | Test | Through opening with a projecting foot and a partial platform behind it |

Each scene normally has three continuous material bands. In the full suite, the mortar deck and inset panel use two-by-two patches so the strongest material boundary repeats at double the true pitch on both horizontal and vertical surfaces. Brick courses and wood grain supply within-block edges. The six palettes cover smooth stone/stone/stone bricks, tuff/polished deepslate/tuff bricks, copper/weathered copper/weathered cut copper, oak/spruce planks and horizontal birch logs, sandstone/cut sandstone/chiseled sandstone, and bricks/deepslate bricks/dark oak logs facing the camera. All states have full-cube geometry. The stored log axes distinguish cut ends and bark.

The full selector crosses every family with every palette, camera and light for 144 frames. The pilot takes one different palette per family, producing 24 frames for capture and label verification. Color and shape are confounded in the pilot. The eight-frame smoke selector uses the standing wall and split portal. Angles use signed azimuths of −24° and +34° at elevations of 13° and 32°. Clear noon and dusk share each pose. The native renderer supplies the sky lighting and directional face shading. Recesses and overhangs introduce local shade.

## Capture

From the experiment checkout, choose a fresh private output directory. Use a Python environment with the repository's benchmark dependencies and a compatible JDK. The staged world is disposable. The Windows native runner uses a private window, scripted camera and framebuffer readback. On the shared PC run the second command through `workspace/Invoke-MinecraftCheck.ps1 -Kind ScriptedClient` and reserve an isolated desktop where available.

```powershell
python -m training.grid_curriculum stage --suite pilot --out runs/grid-pilot
python -m runtime.capture capture --version 26.3 --run runs/grid-pilot
python -m training.grid_curriculum labels --out runs/grid-pilot
```

The runner checks the installed client JAR, reads each server block state, resends native light packets and checks the client's blocks, adjacent sky-light values and section meshes. Finalization compares the camera to its requested position and direction, checks the time, vanilla resource pack, HUD and clear weather, and requires a 2% margin around all projected blocks and the visible silhouette. The clock pair shares a measured camera and identical ownership maps. Its mean absolute RGB change on labeled foreground must exceed or equal one intensity level.

Use `grid-manifest.json` as the completion receipt. Each row identifies its family and split, hashes its frame metadata and grid junctions, and reports the visible mean RGB and paired appearance change. Per-frame `frame.json` hashes the native PNG, camera, readback, label table and ownership/depth rasters. The dataset uses the [visible label format](DATASET.md#coordinates-and-labels). A face links to a block ID and state, a surface, its four projected corners and the per-corner visibility flags. The recorded world and camera are privileged provenance. A model receives only its declared source inputs.

`grid-junctions.json` records coplanar four-face intersections. All four contributing faces must have clear sightlines at the corner and own pixels in its five-by-five native neighborhood. These are positive point examples on vertical walls and horizontal decks. For a pitch target, use each reference face's projected unit quad. Half a unit within one face and a span of two adjacent faces are incorrect unit pitches even when their edges align with high-contrast texture. A two-unit span may connect genuine grid vertices. Edges at openings and depth changes retain their original face ownership and surface IDs so they can be evaluated separately from coplanar junctions.

## Pilot measurement

The native Windows pilot admitted all 24 frames on Java 26.3. Its train, validation and test splits contain 16, 4 and 4 frames respectively. The 12 camera poses each have two lights, so these counts represent 12 distinct geometrical views. Across the frames there are 3,436 visible block observations, 3,936 unit faces and 2,130 verified four-face junctions. Of the junctions, 606 lie on horizontal planes and 1,524 on vertical planes. All 18 block IDs appear in first-hit labels. The noon-to-dusk mean absolute foreground RGB difference ranged from 26.51 to 82.31 intensity levels across poses.

The capture root was `runs/grid-curriculum-pilot-01`. Its `grid-manifest.json` SHA-256 is `cf13f90fbda44cfd59915a1d588d255c176a18669d5f3ccd7c3ea255df8bc3de`. The client JAR SHA-256 is `4508d006323f24fa02876310c192d739af56516eb259000ac50f0909a68c9a2d`.

## Full capture measurement

The full factorial run admitted all 144 native Java 26.3 frames. Its four training families account for 96 frames, the balcony validation family has 24 and the portal test family has 24. The 36 family and palette pairs share 72 paired noon and dusk poses. The labels contain 20,616 visible block observations and 12,780 verified four-face junctions. Every selected palette contributes in every split. Raw captures, camera and first-hit targets are retained in the shared reconstruction fixture library under `training-datasets/floating-grid-curriculum-v1/full`.

The independent verification checked camera and clock readbacks, native RGB hashes, recorded states, pixel face and depth consistency, and both owner and world-corner support for every junction. The [compact full-capture receipt](grid-curriculum-full-v1-receipt.json) preserves the manifest fingerprint and material and direction counts.

## Floating branch scorecard

This experiment adds training fixtures. The reconstruction comparison is unmeasured. The carried-forward `d391937` integration score on Front 100 noon is 41.16% strict and 43.33% facade placement F1, with 36.31% strict and 38.23% facade position-plus-material F1 and 40,763 correct, 100,809 missed and 15,719 extra placements. A learned grid would require a paired replay on the same images to measure changes in correct blocks and extras. [Integration verification](../benchmark/reviews/floating-selected-wall-orientation/README.md)
