# Round 5 physical iPhone verification

Status: **NOT TESTED on a physical iPhone.** Chromium touch emulation is input/layout coverage only. Use a private local preview of this branch; do not deploy or merge for this test.

Record iPhone model, iOS/Safari version, tested commit, orientation, battery/thermal state, and private preview URL. Test a cold page load and a second cached load.

- [ ] In portrait and landscape, confirm the PBR scene loads without a black/white canvas, missing meshes or repeated reloads.
- [ ] Walk with the left joystick while looking with a second finger. Release both fingers and confirm movement stops. Check no page scrolling or browser zoom occurs.
- [ ] Walk through both approved doorways, the hallway, kitchen and bathroom shower approach. Confirm walls, counters and closed doors block movement.
- [ ] Toggle both doors repeatedly. Check the bathroom's approximately 70° stop, inside-mounted mop visibility when closed, and occlusion when open. Inspect the original small slippers at their separately approved wall positions; do not treat a successful door button as proof of all mesh clearances.
- [ ] Open/close the mini-map, run all seven tours, reset, then resume manual walking. Confirm controls remain reachable around the notch/home indicator.
- [ ] Toggle day/night ten times, including immediately after loading. Check local reflections, mirror response and fixture emission settle correctly; no ongoing texture/memory growth or black materials.
- [ ] Inspect all eight Round 5 views and both blue mug artwork inserts. Confirm cloth contact, niche products, tile surfaces and separate filter outlet/hose. The documented filter support conflict remains a visual failure until an owner-approved placement is applied.
- [ ] Background Safari for one minute, return, rotate the phone and resume walking. Repeat after locking/unlocking the phone. Check recovery without lost touch input.
- [ ] If possible, use Safari Web Inspector to trigger WebGL context loss and restoration. Confirm the Canvas fallback appears, the page recovers, and the PBR assets reload.
- [ ] While WebGL is deliberately lost through Safari Web Inspector, repeat movement, doors, map, tours and day/night in the visible Canvas fallback. Reload to recover PBR. There is no public Canvas query switch in this implementation.
- [ ] Walk continuously for five minutes. Record sustained frame-time samples with Safari Web Inspector where available; note stalls, warmth, throttling, crashes and battery change. Do not infer device FPS from software-GPU emulation timings.

Attach device screenshots/video privately. A technical pass does not confer owner visual approval. Report visual defects, performance defects and input defects separately; leave PR #8 draft and unmerged.
