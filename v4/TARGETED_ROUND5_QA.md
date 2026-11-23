# Housewalk V4 — Round 5 targeted correction review

**Status: PARTIAL; owner visual review remains pending.** The requested restorations are implemented on the existing PR #8 branch. The separately approved small-slipper relocation is applied. The filter-only proposal remains separate from the branch. Restoring the original basin/tap also exposes filter/crock/soap support conflicts and a tap/window-frame intersection. Both are reported, not concealed by another fixture or camera move.

Baseline: `f2b838dde3e317fa408eb86654330c10d7ad3e9d`, branch `codex/final-approved-bathroom-kitchen-hallway`. Live PR #8 was verified open, draft and unmerged at this head before editing. `d90ed731a5fcc9a0ab406ff1e41c85353cdcc2c4`, the immediate pre–Round 4 parent, is the **restoration comparison source**, not a claim that every prior screenshot was visually approved. The latest locked mockups remain the design authority.

Only V4 files change. No merge, deployment, new PR or branch. Bedroom/entrance construction, architecture, door openings, primary cameras, finalized furniture anchors, original door/mop asset and approximately 70° stop remain unchanged. The existing **1.78 m** kitchen-window-wall / bathroom-jamb discrepancy remains; see the [original top-down measurement](qa/owner-final/clearance-measurement.svg). The estimated 1 m was not forced by changing architecture.

## Exact restorations and corrections

| Element | Round 5 result |
| --- | --- |
| Bathroom tiles/floor | Restored pre–Round 4 unshifted tile UV treatment and removed the new per-tile vertex tint. Original charcoal/light/floor base colours and original roughness/normal parameters remain. These colour definitions had not changed in Round 4; no new palette is invented. |
| Bathroom reflections/materials | Removed the Round 4 bathroom local-probe overrides; restored the original environment response. Original small shower hardware again uses its original shared metal rather than the added bathroom-chrome reassignment. Bathroom accessory brushed metal/textile parameters are restored independently of kitchen/hall materials. |
| Bathroom window fill | Day intensity restored from 3.2 to 1.8; night remains 1.0. Shared exposure, tone mapping, sun and finalized living/kitchen lighting are retained. This is not a wholesale rollback of all Round 4 lighting. |
| Basin/tap/mirror/toilet/shower | Their underlying geometry and fixed locations already match the pre–Round 4 source outside the specifically authorized niche. Preserved those blocks and the original mirror mounting. No replacement fixtures or décor. |
| Niche | **Unchanged from the authorized Round 4 revision:** 202 × 320 × 150 mm clear cavity on the window-facing return, raised 40 mm, with two shorter navy pumps and the taller white/blue tube. All shower fixtures stay fixed. |
| Small slippers | Restored original small sole shape, Y-strap design, colour and proportions. Owner then explicitly approved only moving/rotating them to centres (5.640, 4.520) / (5.630, 4.620) m, rotations 1.54 / 1.62 rad. No door, swing, mop, fixture or other bathroom detail changed. Actual exported triangles clear all 241 tested leaf poses. |
| Kitchen basin | Reversed the unauthorized 105 mm forward move: basin/drain and matching counter/carcass cutouts restored to Z 6.670 m. Countertop/cabinet outer envelopes remain fixed. |
| Kitchen tap | Reversed the unauthorized 55 mm forward move: existing curved mixer and contacting escutcheon restored to Z 6.900 m, preserving their Round 4 manufactured shapes. The separate filter diverter/hose reconnects to that fixed anchor. No sink/tap movement is made to fit the filter. |
| Cabinet doors | Preserved existing door panels, seams, bevels, centres and exactly five upper doors. Original outer cabinet/counter dimensions and all appliance positions are unchanged. |
| Filter | Separate canister, independent thin outlet and flexible inlet remain. Its current base conflicts with the restored sink; a measured filter-only proposal is supplied for owner review. No relocation has been silently applied. |
| Cloth/mugs/inventory | Approved cloth geometry and placement are unchanged. The two original-art blue mugs retain the exact reviewed image pixels. No removed kitchen roll, red-lid container or rubber bands are reintroduced. |
| Performance | Removed only exactly zero-area foliage triangles, preserving every retained face and all positions/UVs/normals bit-for-bit. Removed the two unused bathroom reflection textures. No toy simplification or visible foliage reduction. |

## Niche alignment investigation

[Current full shower view](qa/targeted-round5/desktop-bathroom-shower.png) · [close-up](qa/targeted-round5/desktop-niche-close-up.png) · [oblique inspection](qa/targeted-round5/desktop-niche-oblique.png) · [annotated plan/elevation/projection](qa/targeted-round5/niche-retained-plan-elevation.png) · [surface-ray proof](qa/targeted-round5/niche-geometry.json).

Actual surface rays measure width **201.9997 mm**, height **319.9999 mm**, depth **150.0001 mm**. Sill Y 1.100 m, top Y 1.420 m, heater bottom Y 1.480 m: 60 mm vertical gap. The opening normal is −Z; the heater/rail occupy the perpendicular −X face. All three products are visible in the original shower camera and retain their approved order. The partition envelope remains X 6.000–6.300, Y 0–2.770, Z 6.100–6.380 m.

There is **no demonstrable deviation from the specifically authorized world-space cavity position**. The screen mismatch is real: opening bounds are approximately X 201–282 / Y 466–621 px in the fixed 768 × 1024 shower frame, versus manually estimated X 332–412 / Y 412–568 px in Mockup 04 RIGHT. The opening centre is about 131 px left and 52 px lower. Its projected size is close, but the heater/window/global composition also differs. These are manual image annotations, not surveyed dimensions or camera calibration. Moving only the authorized niche to chase those pixels would violate its approved position. No niche, heater, rail, hose, control, window, wall, partition or camera adjustment is applied. The close-up also retains an existing pale tile/shading band above the opening, whereas the reference shows a continuous charcoal return. This is an unresolved visual surface defect, not evidence that the reference tile appearance has been matched; [read-only material rays](qa/targeted-round5/tile-face-diagnostic.json) confirm the sampled front faces still use #68645d charcoal at roughness 0.72. The exact lighting/shading cause remains unresolved; no arbitrary recolouring is applied. **Geometry preservation PASS; tile-face appearance FAIL; complete mockup composition PARTIAL.**

## Measured conflicts and owner decisions

1. **Filter support — FAIL / placement decision pending.** After basin restoration, its rear rim is Z 6.885 m and the fixed main window-frame front is Z 6.895 m: only 10 mm remains behind the basin. The retained utensil crock also has 27/65 unsupported base samples; the green soap has 49/49. Their positions are not silently changed. The current 110 mm filter base at (3.740, 6.837) m overlaps the opening; 15 of 16 support-ring rays miss the stone. [Measured plan/proposal](qa/targeted-round5/filter-restoration-conflict-proposal.png) and [exported mesh proof](qa/targeted-round5/kitchen-contact-proof.json). Proposed filter-only centre (3.580, 6.600) m leaves a 10 mm side gap to the basin, with the existing cloth/mugs/shelf fixed. The existing small outlet is turned toward the bowl without changing its curve; only its own inlet hose is rerouted. The actual 3D proposal is provided privately. This resolves only the filter canister support, not the retained crock/soap or tap/frame conflicts. Its filter support and loose-object/window tests pass, but the separate restored tap/frame conflict remains. The proposed side placement also partly occludes one blue mug and differs from the approved depth arrangement; physical canister support is not a reference-fidelity PASS. This proposal is not applied to the branch.
2. **Restored tap/window frame — FAIL / protected geometry retained.** Actual restored mixer triangles produce 94 triangle-edge crossings with the unchanged black window frame. This is a pre–Round 4 geometry conflict revealed by the explicit restoration, not permission to repeat the forward tap move or move the window. No further tap/fixture correction is authorized or applied. Any future profile/attachment change requires a separate, bounded owner decision.
3. **Slippers/door sweep — corrected under explicit owner authorization.** Original positions intersected the fixed leaf (up to 263 crossing triangle pairs across 241 sampled poses). The original small design is now at the approved wall positions with zero sampled intersections. [Before/approved placement plan](qa/targeted-round5/slipper-restoration-conflict-proposal.png) · [current actual exported-mesh proof](qa/targeted-round5/footwear-contact-proof.json). Sampling is not an analytic continuous-time collision guarantee.

The cloth is a separate **PASS**: zero vertices inside stone, zero triangle-edge crossings, 2,901 support samples with 0.204–5.395 mm clearance. Its fold, appearance and footprint are preserved. A passing cloth test does not make the entire kitchen PASS.

## Actual screenshots and reference comparison

Native running-application PNGs; primary poses/lenses match the reviewed camera file. Inspection cameras are labelled and match the existing Round 4 inspection poses. Only the HTML HUD/tint is hidden. WebGL scheduling pauses after completed frames solely to drain PNG readback; no scene object is hidden, replaced or restaged.

| Required view | Current actual 3D | Visual fidelity |
| --- | --- | --- |
| Bathroom first | [Desktop](qa/targeted-round5/desktop-bathroom-first.png) / [touch-size](qa/targeted-round5/mobile-bathroom-first.png) | PARTIAL — restored materials; basin/ceramic shape and room projection still differ. |
| Bathroom shower | [Desktop](qa/targeted-round5/desktop-bathroom-shower.png) / [touch-size](qa/targeted-round5/mobile-bathroom-shower.png) | PARTIAL — authorized niche preserved; global niche/heater/window screen alignment differs. |
| Niche close-up | [Close-up](qa/targeted-round5/desktop-niche-close-up.png) / [oblique](qa/targeted-round5/desktop-niche-oblique.png) | PASS authorized geometry/products; PARTIAL full reference composition. |
| Kitchen wide | [Desktop](qa/targeted-round5/desktop-kitchen.png) / [touch-size](qa/targeted-round5/mobile-kitchen.png) | FAIL — restored anchors expose filter support and tap/frame conflicts. Retained crock/soap support, product contours, finish and fixed-pose composition also differ. |
| Tap/filter/cloth | [Close-up](qa/targeted-round5/inspection-kitchen-tap-filter-cloth.png) / [cloth top](qa/targeted-round5/inspection-kitchen-cloth-top.png) | Cloth PASS; filter support and tap/frame FAIL. |
| Hallway wide | [Desktop](qa/targeted-round5/desktop-hallway.png) / [touch-size](qa/targeted-round5/mobile-hallway.png) | PARTIAL — furniture/table composition, fine décor and sunlight distribution differ. |
| Zone A | [Sofa/dolls](qa/targeted-round5/inspection-zone-a-plush.png) | PARTIAL — toy facial/ear/clothing silhouettes and upholstery contours remain approximations. |
| Zone B | [Shelf/frames](qa/targeted-round5/inspection-shelf-frames-ornaments.png) / [console/trolley](qa/targeted-round5/inspection-console-trolley.png) | PARTIAL — exact small ornaments/contents/printing differ. Frame inserts unresolved. |
| Closed door, additional | [Desktop](qa/targeted-round5/desktop-bathroom-closed.png) / [touch-size](qa/targeted-round5/mobile-bathroom-closed.png) / [floor accessories](qa/targeted-round5/inspection-bathroom-floor-accessories.png) | PARTIAL — original mop/door and approved slipper-only correction retained; projected room/tile/ceramic appearance differs. |

Before/after actual 3D sheets: [Hallway](qa/targeted-round5/before-after-hallway.png), [Kitchen](qa/targeted-round5/before-after-kitchen.png), [Bathroom first](qa/targeted-round5/before-after-bathroom-first.png), [shower](qa/targeted-round5/before-after-bathroom-shower.png), [closed](qa/targeted-round5/before-after-bathroom-closed.png), [niche](qa/targeted-round5/before-after-desktop-niche-close-up.png), [kitchen detail](qa/targeted-round5/before-after-inspection-kitchen-tap-filter-cloth.png), [Zone A](qa/targeted-round5/before-after-inspection-zone-a-plush.png), [shelf](qa/targeted-round5/before-after-inspection-shelf-frames-ornaments.png), [trolley](qa/targeted-round5/before-after-inspection-console-trolley.png). Bathroom pairs show the material restoration at identical poses; they do not claim new photorealistic fidelity.

The exact-reference comparisons use only latest locked 01 / 02 / 03 / 04 / 05, with original IMG_9974 for kitchen construction. Fourteen private comparison pages cover the primary desktop/touch views, Zone A/B, kitchen details and niche. Reference-versus-actual sheets remain **outside the public repository**. No mockup is used as a background, wall texture or panorama. The private review bundle and PDF are delivered through the task workspace.

## Hallway asset-by-asset review

| Finalized element | Round 5 action / remaining difference |
| --- | --- |
| Sofa | Preserved original angle, position, scale and existing refined GLB byte-for-byte. Upholstery compression, piping and projected prominence still differ from Mockups 01/02; no camera or sofa compensation. |
| Brown bears / light rabbit / red-clothed seated doll / flower plush | Preserved individual existing source geometry, identities, materials and arrangement. Facial features, ears, clothing outlines and proportions still differ; not labelled a completed exact reconstruction. |
| White shelf | Preserved construction, levels, ornaments and their anchors. Existing eggs, bear jar, globe/figures and frame remain approximations of fine identities and printing. No new substitute objects. |
| TV console / bracket | Preserved construction, decorations, physical frame, placement and empty bracket. Fine object profiles/printing and console finish differ. |
| Trolley | Preserved three-level construction, bottles/jar/carton, pink cup/pouch/charm and bottom bag/pouch arrangement. Contents remain approximate in identity/contours/printing. No generic replacements are introduced. |
| Frames | Preserved physical rails, dimensions, orientation, glass and easels. Clean original insert artwork remains unresolved; neutral backing is not considered finished. |
| Dining table / four chairs | Preserved all geometry and anchors. Fixed-camera composition still differs; no furniture relocation. |
| Window / glazing | Preserved opening, frame geometry and established materials. Frame profile/finish and transmitted brightness still differ from the mockup. No opening or camera change. |
| Curtains / fan / lights / sunlight | Preserved refined curtain/furniture/lighting assets and established light settings. Fold/thickness, fan/track contours and diffuse-bounce/window-shadow distribution still differ from offline mockups. No broader lighting redesign. |
| Broom / red dustpan | Preserved exact existing source and contact. Grey shaft/black tip/red collar and straw geometry remain; detailed bristle silhouette differs. No hallway waste bin. |

## Private original photo assets

New private references inspected: `IMG_1352EE58-2340-4D5F-91F7-7FF964A5E2A3.jpeg`, `IMG_9885.jpeg`, `IMG_9855.jpeg`. None is committed or used in public textures.

The close-up contains a complete dense collage but retains perspective and glass reflections; IMG_9885 shows that same collage in a bedroom context. IMG_9855 shows a different larger grid collage with lower portions obscured, plus the white shelving's framed graphic/poster, also partially obscured and oblique. Missing pixels and clean original artwork cannot be recovered faithfully by guessing. No AI photographs, unrelated substitutions, mockup crops or approximate room-photo inserts are applied.

Still needed: a clean original digital artwork file or complete flat glare-free scan for the **console collage**, and the clean original artwork for the **specific Hallway white-shelf frame**. The owner was asked to clarify whether that shelf insert is the shelving's graphic/poster or the dense collage visible in the bedroom reference. The bedroom is not changed. [Detailed source-asset status](qa/targeted-round5/missing-original-assets.json). Private reference inspection is progress; it is not recovery of the original insert files.

## Technical and performance report

**Controls/recovery PASS; known kitchen geometry contacts FAIL; visual fidelity PARTIAL overall.** Source/asset/architecture/camera locks, authorized niche ray measurements and product visibility, original mug pixels, late fixture day/night state, five-waypoint walking, all four PBR/Canvas × desktop/touch input cases, and full-size context loss → visible Canvas → restored PBR pass. Slipper/door sampled mesh clearance and cloth/stone contact pass. The retained filter/crock/soap support and restored tap/window-frame intersections remain explicit failures.

| Same measured view | Round 4 draw calls → Round 5 | Reported triangles → Round 5 |
| --- | --- | --- |
| Chromium desktop viewport | 211 → 211 | 930,600 → 890,056 |
| Chromium touch emulation | 138 → 138 | 556,060 → 538,004 |

Software-GPU median frame intervals (eight diagnostic samples): Chromium desktop viewport 4636 → 5355 ms; Chromium touch emulation 2264 → 2571 ms. Both software-GPU diagnostic medians worsened; these measurements do not establish a real-device speedup.

Reflection files: 6 → 4; encoded bytes 513,219 → 339,884. Maximum cached HDR texture storage: 4,128,768 → 2,752,512 bytes. The removed zero-area source faces save 40,176 expanded desktop and 19,440 touch triangles with no visible face/normal/UV change. No toy, furniture or curtain mesh is simplified.

Software-GPU timings and cold-load durations are diagnostic only, not evidence of physical desktop/mobile performance. Draw counters include renderer passes. Interaction tests alone use half-size buffers; all visual screenshots retain native resolution and unmodified scene rendering. No renderer migration or controller rewrite.

[Regression details](qa/targeted-round5/regression.json) · [performance comparison](qa/targeted-round5/performance-comparison.json) · [capture/source manifest](qa/targeted-round5/evidence-manifest.json) · [restoration/lock proof](qa/targeted-round5/restoration-lock-proof.json).

**Physical iPhone: NOT TESTED.** Chromium touch emulation passes input/layout coverage only. Use the [real-device checklist](PHYSICAL_IPHONE_ROUND5_CHECKLIST.md) on a private local preview. No owner visual approval, merge or deployment.

## Files changed

Runtime restoration/performance: `v4/room-details.js`, `v4/refined-materials.js`, `v4/local-reflections.js`, `v4/webgl.js`, and the V4 cache key in `v4/index.html`.

Blender sources/assets: `v4/tools/refined_furnishings.py`, `v4/tools/refined_props.py`, `v4/assets/models/kitchen-refined.glb`, `v4/assets/models/final-room-props.glb`; four rebaked living/kitchen day/night reflection PNGs plus metadata, with two unused bathroom maps removed.

Validation/evidence: targeted restoration/capture guards; updated actual kitchen/footwear contact and active-probe checks; `v4/qa/targeted-round5/`; this report; the physical iPhone checklist. Existing controller/layout/collision/tour/map, bedroom/entrance construction, protected models and the primary camera script are unchanged.

**No owner visual approval is claimed. PR #8 stays draft, unmerged and undeployed.**
