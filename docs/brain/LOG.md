# Session log

Newest entry at the bottom. Format in README.md.

## 2026-12-08 02:13 (Claude Code, exhibition variant)
done: exhibition arm from Studio parts: hardware/mech/expo.py (variant parts, home check, cable plan for both versions), docs/expo/EXPO.md, firmware env sam6_expo (builds, 174 Python tests pass), STEP/STL in build/expo.
next: full 12-pose check and re-export once the nominal hole work in parts.py ends; print the 2 fit coupons; measure the servo leads and jumpers.
blocked: none (the full check waits for parts.py to settle).
needs Hokly: buy the 6 V 5 A adapter and the finger B pivot screw set (and M2 x 6 horn screws if the servo bags lack them); the doctor run of TONIGHT.md is still waiting.

## 2026-12-08 05:06 (Claude Code, exhibition variant)
done: full check of the exhibition arm on parts.py of 04:23: 14 poses (12 check poses, J1 -90 and +90), no clashes, all 37 parts valid; STEP/STL re-exported (40 part types, the new cap_j6 included); sam6_expo still builds and the 174 Python tests pass (after the nominal 90.2 g gripper mass); docs/expo/EXPO.md refilled (cable plan unchanged, print 560 g).
next: print the 2 fit coupons; measure the servo leads and jumpers, then run expo.py again with the measured lengths.
blocked: none.
needs Hokly: buy the 6 V 5 A adapter and the finger B pivot screw set (and M2 x 6 horn screws if the servo bags lack them); the doctor run of TONIGHT.md is still waiting.

## 2026-12-08 05:31 (Claude Code, holes and harness)
done: every visible hole filled (grommets, plugs, joint caps, new cap_j6 in finger A, screws drawn) and the servo harness routed, drawn and checked over each joint's range, with a tie anchor at the board and a washer behind each 623 idler (hardware/mech/parts.py, check_harness.py, video_glb.py, render_scene.py, preview.py, media/video/template/index.html, make_ad.py); G 90.0 to 90.2 g carried into config.py, arm_config.h, both test files, SPEC, ENGINEERING and the lessons; outputs, renders, video, brochure and curriculum PDFs rebuilt.
next: explorer session adds build steps for B_ties_base, F_washers_F and FA_cap_j6 and republishes; expo session runs its full check on the settled parts.py, fixes EXPO.md lines 229 and 305, and aligns its lead lengths with ENGINEERING section 12.
blocked: none.
needs Hokly: buy the harness parts in ENGINEERING section 11 (PET sleeves, 4 servo extension leads, small M3 washers, cable ties); print cap_j6 and the access plugs and check their press fits.

## 2026-12-08 06:05 (Claude Code, exhibition variant)
done: exhibition cable plan redone on the nominal harness of 05:31 (hardware/mech/expo.py): the 2 upper arm ties and the anchor tie hold the cable, a plugged joint must sit 23 mm clear of every clip, grommet and tie with at most 30° of turn across it, and `expo.py --cables` re-plans in 20 s. Result: J1 and J2 plug in the base; J3 to J6 are soldered in the arm and plugged only in the base past the anchor tie; 36 M-F jumpers, 18 wire splices, 3 cable ties. J6's servo splice reaches the J3 axis clip at 1 pose, and every arm splice flexes (31° to 67°): ranking splices by bend was tried (SPLICE_RANK) and only moved them into grommets, so it stays off. The guide is now generated in the repo: docs/expo/fill_expo.py writes docs/expo/EXPO.md from EXPO.template.md, the report and build/expo/firmware.json; the 2 EXPO.md lines the hole session flagged are fixed (nominal paragraph points to ENGINEERING section 12, horn size to section 13 item 3).
next: print the 2 fit coupons; measure the servo leads, the jumpers and the wire lost per cut, then `expo.py --cables` and `fill_expo.py`.
blocked: none.
needs Hokly: buy the 6 V 5 A adapter and the finger B pivot screw set; ask the team for the unlisted Studio cable ties (no SKU, size unknown, must pass a 3.0 x 1.6 mm slot); the doctor run of TONIGHT.md is still waiting.

## 2026-12-08 08:47 (Claude Code, exhibition variant)
done: checked the Studio 22 AWG wire as one-piece extensions for J3 to J6, spliced on the forearm like the nominal (Hokly asked for this re-plan). The model's only still places in the arm are the forearm stretches (J3 and J4 55 to 75 mm from the servo, J5 120 to 180, J6 220 to 245), matching ENGINEERING section 12. Stopped: the listing (CPCNW004/005, 1 m, red and black only) gives 1.7 mm across and a 0.64 mm conductor, stranded not stated; 12 such wires need at least 6.85 mm and the J3 axis clip bore is 6.8 mm. The jumper plan stays. EXPO risk 6 no longer suggests swapping in that wire.
next: Hokly chooses: buy 4 servo extension leads (24 in, as the nominal; then splices only on the forearm and a plugged joint in the base) or keep the jumper plan.
blocked: the cable plan choice.
needs Hokly: that choice; whether the Studio's 22 AWG wire is stranded or solid.

## 2026-12-08 09:33 (Claude Code, exhibition variant)
done: Hokly chose 4 bought servo extension leads for J3 to J6, as the nominal. hardware/mech/expo.py now plans them (EXT_SERVOS, EXT_MM 610): a splice only where the cable stays still (10 mm from every clip, grommet and tie, at most 15° of turn, 10° of swing, over 36 poses), at least 10 mm apart, nearest the nominal's places. Result: forearm x 10, 20, 30 and 40 mm, the nominal's own places; no arm splice bends; each extension plug lies 145 to 173 mm past the anchor tie; 18 M-F jumpers (was 36), 12 splices (was 18). docs/expo/EXPO.md regenerated (sections 1, 3, 7, 9, 10, 11 and a "Where it is" list). New: hardware/mech/expo_glb.py (build/expo/sam6_expo.glb, _arm, _deck, joints_expo.json) and hardware/mech/expo_views.py (build/expo/views/expo_overview.png: front, back, deck, labelled).
next: order the adapter and the 4 leads; print the 2 fit coupons; measure the servo leads, the extensions and the jumpers, then `expo.py --cables` and `fill_expo.py`. If Hokly wants it: the exhibition arm in the 3D explorer (needs its own build steps, assembly.py is nominal only).
blocked: none.
needs Hokly: buy the 6 V 5 A adapter, the 4 servo extension leads (24 in, thin servo wire) and the finger B pivot screw set; the doctor run of TONIGHT.md is still waiting.
