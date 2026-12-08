# StabluArm Mini (SAM-6): engineering report v0.3.4

Mechanical design, loads, payload, stability and printability. Every number below comes from a script output:

| Source | Script |
|---|---|
| `docs/engineering/statics.json`, `payload_map.png` | `python hardware/mech/statics.py` |
| `build/mech/print_report.json` | `python hardware/mech/print_check.py` |
| `build/mech/clashes_poses.json` | `python hardware/mech/check_poses.py` |
| `build/mech/harness_check.json` | `python hardware/mech/check_harness.py` |
| `build/mech/fem_upper_arm_reach.json` | `python pipeline.py project.json mech` (FEM case `upper_arm_reach`) |
| `build/mech/parts.json`, `build/mech/step/`, `build/mech/stl/` | `python pipeline.py project.json mech` |

The CAD source is `hardware/mech/parts.py` (CadQuery). Every dimension is in its `P` table. Change a number there and rerun the
scripts: the report numbers follow.

## 1. Summary

| Item | Result |
|---|---|
| Axes | 6 servos SG995 (MG995 class): J1 yaw, J2 shoulder (2:1 printed gear), J3 elbow, J4 wrist pitch, J5 wrist roll, J6 gripper |
| Kinematics | H0 110, L2 100, L3 100, L4 116.6 mm |
| Reach at table height, gripper down | 90 to 195 mm geometric; work zone 120 to 190 mm (base keep-out inside 120) |
| Rated payload | **15 g anywhere in the work zone** (2 kit cubes of about 6 g; the gripper holds 1 at a time) |
| Payload closer in (table height) | 242 g at 120 mm, 121 g at 150 mm, 64 g at 170 mm, 30 g out to 185 mm, 19 g at 190 mm |
| Interference | 0 clashes at 12 poses, including every joint limit and gripper fully open |
| Cable harness | 4 braided PET sleeves from the base to the gripper, held by printed grommets and clips; clears every part at the 12 poses and over each joint's range; a tie at the board takes any pull off the servo plugs; J3 to J6 leads extended with soldered joints on the forearm (section 12) |
| Printed parts | 30 arm part designs, 36 pieces (3 button caps; the base guide and 3 grommets print as split pairs), plus 6 test cubes and a fit coupon; all fit a 220 x 220 bed, no support material, each part one solid |
| Filament | about 456 g PLA for the arm, 501 g with the cubes and coupon (a 1 kg spool builds 2 arms) |
| Print time (estimate, arm) | 25.6 h (Ender-3 class), 12.7 h (tuned or Klipper), 6.8 h (Bambu class) |
| Total arm mass | 933 g including servos, bearings and PCB (board not included) |
| Stability | needs the workspace board (or 4 screws into a table) for sideways reaches with a load |
| Structure (FEM, upper arm at full reach) | peak 1.3 MPa, 0.05 mm deflection, safety factor 78 against PLA yield |
| Weakest link | J2 servo torque at full reach, then the J2 gear teeth in fatigue (safety factor 1.6 at 50 % stall) |

## 2. Architecture

- **Base (150 x 150 x 57.5 mm).** Holds the J1 servo and the controller PCB. The turret runs on a 6807-2RS thin-section bearing (35 x 47 x 7)
  that carries every vertical and tipping load, so the J1 servo only turns the turret. The PCB sits at the back on 4 standoffs
  of the bottom plate, its I/O edge 0.5 mm from the back wall, so every connector face sits right behind its opening. Each opening
  fits its part (table below), with debossed labels. Three printed button caps and a light pipe reach the buttons and the LED.
  The plate with the board goes on the workspace board first and the shell is lowered over it, so the wall needs no opening at its foot.
  The servo leads leave the base through a split guide ring in its top (section 12).

Back wall I/O (base coordinates; the outer wall face is at x = -75.0, the board edge at -72.9):

| Part on the board | In the wall | Why |
|---|---|---|
| J1 DC jack, face flush with the edge | 7.0 mm hole, 10.4 mm plug seat 0.6 mm deep | A 9.5 mm plug barrel reaches 8.0 mm into the jack |
| J4 USB-C, face 0.05 mm past the edge | 10.0 x 4.0 mm slot, 12.4 x 6.4 mm plug seat 0.6 mm deep | Receptacle face 2.05 mm behind the wall face, 1.45 mm behind the seat. The [OpenAT design guide](https://makersmakingchange.github.io/OpenAT_Design_Guide/Commercial_Components/USB-Connector.html) gives a 10 x 4 mm knockout, at most 2 mm wall to connector and a 12 x 6 mm overmold |
| J2 WAGO 2086-3202 push-in terminal, entry face 0.9 mm past the edge | Per pole a 3.2 mm wire hole and a 2.8 x 1.3 mm screwdriver slot; a 10.0 mm wide, 0.8 mm deep pocket inside, open at the foot | The terminal face rises into the pocket as the shell goes on and stops 0.4 mm from the wall. A ferrule or solid wire pushes straight in. To release, press the push-button through its slot with a 2.5 mm blade (WAGO 210-719) and pull |
| SW1 to SW3 side switches (actuator 2.0 x 1.6 mm) | `button_cap`: 3.0 x 2.6 mm stem 1.3 mm proud, 5.0 x 4.0 x 0.8 mm flange in a pocket in the wall | At rest the flange is 0.5 mm from the actuator. A 0.75 mm press closes the switch; at 1.33 mm the flange stops on the switch body, with the cap about flush, so the switch cannot be crushed |
| D7 WS2812B, top-emitting | `light_pipe`: 3 x 3 mm bar in natural PLA, 5 mm head 0.2 mm proud | The bar's 45 degree end over the LED turns its light out through the wall |

The 0.5 mm gap takes up about 0.4 mm of board position (3.2 mm board holes on M3, plate screws in 3.4 mm holes, print tolerance).
The thinnest wall left is 0.8 mm, in the J2 pocket and behind the cap pockets. Where the J2 pocket meets the 0.6 mm bottom chamfer, a 0.25 mm lip is left at the foot: cosmetic.

- **Turret (diameter 90 mm).** A printed hub couples the J1 horn to the turret. The hub passes through the bearing inner race and
  bolts under the turret floor; its flange shows as an orange ring between base and turret. The J2 servo lies in the turret with its pinion
  right under the shoulder axis. The harness comes in through a split grommet at the back and goes up through another in the lid.
  Two push-out plugs close the J2 screwdriver holes; a 2 mm hex key pushes them out from outside when the J2 tab screws need a turn.
- **Shoulder J2.** Printed spur pair, module 1.5, 15 / 30 teeth, 8 mm face, centre distance 33.9 mm (0.15 mm backlash allowance).
  2:1 doubles the torque and halves the range: the 180 degree servo gives q2 = 10 to 100 degrees. The upper arm turns on 2x 608ZZ on
  an M8 x 85 bolt through both turret cheeks.
- **Upper arm.** Two plates joined by a top web (one print) plus a screwed side plate. The gear sector is part of the main plate.
  The harness runs in the channel under the web, held by 2 cable ties through slots in the web.
- **Elbow J3 and wrist pitch J4.** Both servos ride in the forearm tray, one at each end. Each joint is a fork: the horn side bolts to the
  servo horn, the idler side runs on a 623ZZ on an M3 screw. That screw also holds a printed axis clip that keeps the harness on the
  joint axis, so the joint bends the bundle there and never pulls it. A small M3 washer (0.5 mm) between the bearing and the forearm
  floor fills their 0.6 mm running gap, so the screw clamps the bearing's inner ring and never loads the balls. The J3 and J4 leads
  go into the forearm through a split grommet in its floor.
- **Wrist J5.** A U-bracket: two fork plates and a front flange that holds the J5 servo by its 4 tab screws. The plates have no
  windows; a 2.4 mm blind pocket on each inner face, behind a 1.6 mm skin, keeps the wrist at 29.6 g. A clip on the -Y plate holds
  the gripper lead.
- **Gripper J6.** A C-bracket carries the J6 servo, with a clip on its deck for the gripper lead. Finger A sits on the J6 horn; finger B pivots on an M3 screw and is driven by a 20 tooth
  gear pair (module 1), so both fingers move together. Each finger turns 0 to 38 degrees (servo 71 to 109 degrees). The pads are drawn
  parallel on a 25 mm cube at 16.3 degrees (grip 43 %), so the cube is held flat on both faces; closed, the pad tips meet for small parts.
  Finger A's bushing turns in the top plate and is hollow: the J6 horn screw goes in through it. A small cap (`cap_j6`) closes it
  after that screw. Its head stays 0.55 mm inside the plate's hole, so it turns with the finger and never rubs.
- **Wrist pitch range.** J4 runs -110 to +70 degrees (servo centre at -20), so HOME (-90) is 20 degrees inside the servo travel and the
  gripper can point down high above the table.

All pitch axes lie in one plane through the J1 axis, so inverse kinematics is closed form (SPEC section 2).

## 3. Servo torque budget

SG995 / MG995 class stall torque: 0.98 N.m (10 kgf.cm) at 6 V. Continuous use is limited to 50 % of stall, and static gravity torque must
leave a 1.3 factor for acceleration. Allowed static torque per joint (`statics.json`, `allowed_static_torque_Nm`):

| Joint | Allowed static torque | Why |
|---|---|---|
| J2 | 0.678 N.m | 0.98 x 0.5 / 1.3 x 2 (gear) x 0.9 (gear efficiency) |
| J3 | 0.377 N.m | 0.98 x 0.5 / 1.3 |
| J4 | 0.377 N.m | same |

Link masses (printed mass from the print model, servos 55 g each, bearings, horns, screws, leads):

| Link | Mass (g) | Notes |
|---|---|---|
| Upper arm (U) | 101.7 | 2 plates 55.4 g, 2x 608 24 g |
| Forearm (F) | 188.2 | J3 and J4 servos 110 g, tray and cover 66 g |
| Wrist (W) | 93.7 | J5 servo 55 g, bracket 30 g |
| Gripper and fingers (G) | 90.2 | J6 servo 55 g, bracket 17 g, fingers 8 g, finger cap 0.2 g |
| Base and turret (static) | 380 | not carried by J2 |

The 4 servos on the arm are 220 g of the 474 g that J2 lifts. That is why J2 needs the gear. The lumped values in SPEC 2.1 let the firmware
check torque before every move (`err torque`).

Worst case, the arm stretched straight out (q2 10, q3 -10): J2 needs 0.771 N.m with no payload, 14 % over budget.
The firmware refuses it; lessons never need it.

## 4. Payload map

![payload vs reach](payload_map.png)

Payload capacity, gripper pointing down (`statics.json`, `payload_map_down`):

| Reach (mm) | TCP at 12.5 mm | TCP at 40 mm | TCP at 80 mm |
|---|---|---|---|
| 100 | 292 g | 165 g | 102 g |
| 120 | 242 g | 152 g | 101 g |
| 150 | 121 g | 126 g | 99 g |
| 170 | 64 g | 69 g | 70 g |
| 190 | 19 g | 20 g | out of J4 range |

Near the base and high up, J3 limits (the forearm points down and the wrist hangs out). Far out, J2 limits.
**Rated payload: 15 g in the work zone** (r 120 to 190 mm, z 12.5 to 80 mm), set by J2 at the outer ring. That is 2 kit cubes or any
small printed part; the gripper holds 1 cube at a time. Out to 185 mm the arm carries 30 g. One cube (about 6 g) can be picked
anywhere the arm reaches.

## 5. Work zone and keep-out

- Pad tips are 10 mm below the TCP, so the TCP stays at z >= 10 mm.
- Inside r = 120 mm the gripper would hit the base or turret, so the TCP must stay at z >= 80 mm there.
- Work zone: r 120 to 190 mm, yaw -90 to +90 degrees. The workspace board marks it.
- With the gripper down the TCP reaches z 80 out to r 179 mm, z 100 out to r 162 mm, and up to z 127 mm (J4 at -110).
- Verified poses (0 clashes, `clashes_poses.json`): home, park, low reach, pick at 130 mm (yaw 30, roll 45), pick at 190 mm,
  q2 minimum, q3 maximum, q3 minimum (folded), q4 at +70 and -110 with roll at the limits, gripper down at full height, gripper fully open.

## 6. Stability and the workspace board

With the arm reaching 190 mm sideways with the rated payload, the whole robot's centre of gravity is 70.5 mm from the J1 axis.
The base edge is at 75 mm, so the margin is only 4.5 mm (`statics.json`, `tipping`). Any acceleration tips it.

Solution: the laser-cut workspace board (`hardware/board/sam6_workspace_board.svg`), A3, 6 mm plywood. The base is screwed down with
4x M3 x 20 through the existing corner bosses. A 6 mm A3 birch plywood board weighs about 450 g and extends 190 mm in front of the
J1 axis, which removes the problem. The board also carries the lesson geometry: the work-zone ring, a 10 mm grid,
q1 angle ticks every 15 degrees, 7 pick and place zones aligned with the gripper, and 4 camera fiducials for the vision lessons.

## 7. J2 gear

Lewis bending stress on the 15 tooth pinion (module 1.5, 8 mm face, Lewis factor 0.29), PLA at 100 % infill:

| Case | Tooth force | Stress | Safety factor |
|---|---|---|---|
| Servo at full stall (0.98 N.m) | 87.1 N | 25.0 MPa | 3.2 against 80 MPa flexural |
| Continuous at 50 % stall | 43.6 N | 12.5 MPa | 1.6 against about 20 MPa PLA fatigue (estimate) |

The gear is the part to watch in long use. It prints in 10 minutes, so it is a spare part in the kit (2 pinions).
Upgrade path for heavy use: print the pinion in PETG or PA12, or widen the face to 10 mm (`P["gW"]`).

## 8. Gripper

- Pad force at 50 % stall: 7.3 N per pad. Holding force with PLA pads (friction 0.3): 4.4 N, about 450 g. That is about 30 times the rated payload,
  so close on a cube to about 40 % (the web UI Cube button), just past the 43 % where the pads touch, not to 0 %: the servo then
  pushes only a few degrees past contact and does not stall at full current.
- Opening, fully open: 56 mm between the pad tips, 42 mm at the pad roots. A 25 mm cube has 8 mm of clearance on each side as the
  gripper comes down over it.
- On a 25 mm cube the pads are parallel (grip 43 %), so the whole 19 x 12 mm pad face bears on the cube. Ridges across the pad add grip.

## 9. Structure (FEM)

`upper_arm`, the most loaded printed part, at full reach: fixed at the 608 seat and the gear teeth in mesh, 7.6 N at the elbow
(forearm, wrist, gripper and rated payload with a 2x dynamic factor). Result: peak von Mises 1.30 MPa, max displacement 0.055 mm, safety factor 78
against the in-plane PLA yield (50 MPa). The arm is stiff. Its accuracy is set by servo deadband and gear backlash, not by bending.

## 10. Printability

All parts fit a 220 x 220 x 250 bed and print without support. The scan counts down-facing area steeper than 46 degrees above the first
layer (`print_report.json`); what remains is small horizontal holes and short bridges (largest bridge span about 21 mm, the horn pocket in finger A).

| Part | Size (mm) | Filament (g) | Orientation and settings |
|---|---|---|---|
| base_shell | 150 x 150 x 57.5 | 135.9 | top on the bed, 1.6 mm walls, fitted I/O openings, debossed labels, the harness tie anchor |
| base_plate | 146 x 146 x 9 | 37.7 | flat |
| turret_hub | 60 x 60 x 12 | 16.6 | flange on the bed, 4 walls, 40 % |
| turret | 90 x 90 x 68 | 59.1 | floor on the bed |
| turret_lid | 86 x 68 x 2.4 | 11.8 | flat, top face up |
| pinion | 25 x 25 x 9 | 3.3 | 100 % infill |
| upper_arm | 140 x 42 x 54 | 36.2 | plate on the bed, 4 walls, 25 % |
| upper_arm_side | 134 x 36 x 7 | 19.2 | outer face on the bed, 4 walls |
| shoulder_spacer | 12 x 12 x 44 | 3.2 | standing, 100 % |
| forearm | 143 x 43 x 46 | 57.0 | floor on the bed, 1.6 mm walls |
| forearm_cover | 143 x 43 x 2 | 8.8 | flat, label up |
| wrist | 58 x 65 x 68 | 29.6 | standing on the flange, 4 walls; the blind pockets inside the plates print without bridges |
| gripper_base | 62 x 48 x 31 | 16.6 | back face on the bed, 4 walls |
| finger_a, finger_b | 54 x 22 x 12 | 8.4 | gear face on the bed, 100 % |
| cap_j3, cap_j4 | 22 x 22 x 3.5 | 2.2 | domed face on the bed, 100 %, press into the horn-screw recess; a blind hole sits over each horn-screw tip, so it fits in any of 4 turns |
| cap_j6 | 9.4 x 9.4 x 3.5 | 0.2 | head on the bed, 100 %; press it into finger A's bushing after the J6 horn screw, lift it out with a thin blade under the head |
| bolt_cap_head, bolt_cap_nut | 21 x 21 x 9.5 / 14.5 | 5.7 | domed face on the bed, push over the M8 head and nut |
| button_cap (x 3) | 5 x 4 x 2.9 | 0.1 | flange face on the bed, 100 %, orange; one per button (RST, BOOT, USER) |
| light_pipe | 5 x 5 x 6.6 | 0.1 | head on the bed, 100 %, natural (unpigmented) PLA so the LED shows through |
| base_guide (x 2) | 21 x 4 x 10.4 | 0.7 | split face on the bed, 100 %; the 2 halves close round the harness in the base top |
| exit_grommet (x 2) | 7.5 x 17.5 x 8.4 | 0.5 | split face on the bed, 100 %; turret back |
| lid_grommet (x 2) | 16 x 4.4 x 7.9 | 0.3 | split face on the bed, 100 %; turret lid |
| access_plug_front, access_plug_back | 7.2 x 17.3 x 6 / 14 | 1.9 | flat back on the bed, 100 %; close the J2 screwdriver holes, a 2 mm hex key pushes them out |
| axis_clip_j3, axis_clip_j4 | 8.8 x 10 x 12.4 / 8.8 x 9 x 12 | 0.6 | base on the bed, 100 %; on the J3 and J4 idler screws |
| lead_grommet (x 2) | 11.6 x 3.6 x 5.7 | 0.3 | split face on the bed, 100 %; forearm floor |
| **Arm total** | | **456** | PLA, 0.4 mm nozzle, 0.2 mm layers |
| cube_25 (x 6) | 25 x 25 x 25 | 35.3 | 2 walls, 15 %, one per colour, about 6 g each |
| fit_coupon | 96 x 34 x 9 | 9.9 | print first |
| **Total with extras** | | **501** | |

Colours: white body (base, turret, arms, wrist, gripper, access plugs), orange accents (hub ring, lid, forearm cover, pinion, fingers, spacer, caps,
button caps, base guide, grommets, axis clips), natural PLA for the light pipe.

The filament model counts 0.4 mm of shell per wall (3 walls if the note says nothing) on every surface and the part's infill inside.
Thin plates printed with 4 walls come out solid, and the model says so.

Fits are set for a typical FDM printer: servo pockets +0.3 mm per side, bearing seats nominal +0.03 mm on the radius (printers print holes
slightly small, so this gives a light press fit), self-tap pilots 2.4 mm for M3 and 1.7 mm for the M2 horn screws.
Button caps run with 0.2 mm per side in their holes and pockets, so they move freely. The light pipe has 0.05 mm per side: a light
push fit (a drop of glue if your printer prints holes large).
Print the fit coupon first if your printer is new (servo pocket, 608 seat, M3 pilot).

## 11. Purchased mechanical parts (per arm)

| Qty | Part | Where |
|---|---|---|
| 6 | SG995 servo with its accessory bag (horns, 4 tab screws, horn screw) | J1 to J6 |
| 1 | 6807-2RS bearing 35 x 47 x 7 | base, turret |
| 2 | 608ZZ bearing 8 x 22 x 7 | shoulder |
| 2 | 623ZZ bearing 3 x 10 x 4 | elbow and wrist idlers |
| 1 | M8 x 85 bolt, M8 nyloc nut, 2 M8 washers | shoulder axle |
| 2 | M3 x 10 pan head | J3 and J4 idlers, through the axis clip (its base is the washer under the head) |
| 2 | M3 washer, small series (DIN 433, 6 x 3.2 x 0.5 mm) | J3 and J4 idlers, between the 623 and the forearm floor |
| 1 | M3 x 16 + M3 nyloc + washer | finger B pivot |
| 4 | M3 x 8 countersunk | hub flange to turret |
| 3 | M3 x 8 countersunk | turret lid |
| 3 | M3 x 12 countersunk | upper arm side plate to web |
| 4 | M3 x 8 countersunk | forearm cover |
| 4 | M3 x 6 pan head | PCB to standoffs |
| 4 | M3 x 20 countersunk | base and plate to the workspace board (M3 x 8 if used without the board) |
| 24 | M2 x 6 self-tapping | 4 per horn into the printed parts |
| 3 | cable tie, 2.5 mm wide | 2 in the upper arm channel, 1 on the anchor at the board (strain relief) |
| 0.5 m | braided PET sleeve 1/4 in (for example Techflex PTN0.25) | harness trunk and arm (section 12) |
| 0.25 m | braided PET sleeve 1/8 in (for example Techflex PTN0.13) | harness wrist and gripper |
| 4 | servo extension lead 24 in (for example Pololu 2185), board end only | J3 to J6 leads, soldered on the forearm |
| 16 | heat-shrink, 12 of 1.6 mm and 4 of 4.8 mm, about 20 mm each | the 4 lead joints |
| 1 | workspace board, A3 6 mm plywood, laser cut | `hardware/board/` |

## 12. Cable harness

Each servo lead runs from its header on the board to its servo along one drawn route (`harness_route` in `parts.py`), bundled in
braided sleeves. Printed grommets and clips close every hole the bundle passes. Each joint either bends the bundle on its own axis
(J3, J4) or gives it a loop (J1, J2, J5), so no joint pulls on a lead. `check_harness.py` checks the route against every part and
writes `build/mech/harness_check.json`.

Route, from the board to the gripper:

| Stretch | Leads | What holds the bundle |
|---|---|---|
| Board | 6 | The 6 servo plugs on headers S1 to S6. The J1 lead stays in the base (131 mm). The other 5 go up into the trunk sleeve, which a cable tie holds to an anchor under the base top |
| Base | 5 | A storage loop round the back of the base, then up through the `base_guide` split ring in the base top |
| J1 | 5 | The bundle slides through the guide as the turret turns; the storage loop gives the length |
| Turret | 5 | In through the `exit_grommet` at the back. The J2 lead goes to its servo |
| Turret lid | 4 | Up through the `lid_grommet` |
| J2 | 4 | A service loop behind the shoulder |
| Upper arm | 4 | In the channel under the web, 2 cable ties through slots in the web, then round the back of plate L |
| J3 | 4 | `axis_clip_j3` holds the sleeve on the J3 axis, outside plate L |
| Forearm | 4 | Along the -Y side. The J3 and J4 leads go in through the `lead_grommet` in the floor |
| J4 | 2 | `axis_clip_j4` holds the sleeve on the J4 axis |
| Wrist | 2 | Down the -Y plate. The J5 lead goes round the plate's front edge to its servo |
| J5 and gripper | 1 | The wrist clip, a service loop for J5, the gripper clip, then the J6 servo |

**Strain relief at the board.** A printed anchor hangs from the base top over the start of the trunk sleeve, 15 mm above the plugs
(`tie_anchor` in `parts.py`, placed on the drawn route). A 2.5 mm cable tie goes through its slot and round the sleeve, 4.6 mm from
the sleeve's board end. At its limits J1 pulls up to 76 mm of bundle out of the storage loop. The tie stops that pull, so it never
reaches the plugs on the headers. Fit it with the base upside down, before the bottom plate goes on: tie the sleeve to the anchor,
then plug the leads in and coil their spare between the tie and the board.

**Sleeves.** The bundle sizes are the model's (3 wires of 1.1 mm per lead). Measure your leads.

| Piece | Leads | Bundle | Sleeve | Length per arm |
|---|---|---|---|---|
| Trunk: base to turret | 5 | 8.0 mm | braided PET 1/4 in, opens from 1/8 to 7/16 in | 172 mm |
| Arm: turret to forearm | 4 | 6.5 mm | braided PET 1/4 in | 282 mm |
| Wrist: forearm to wrist | 2 | 5.5 mm | braided PET 1/8 in, opens from 3/32 to 1/4 in | 94 mm |
| Grip: wrist to J6 | 1 | 4.4 mm | braided PET 1/8 in | 115 mm |

These are the ranges of Techflex Flexo PET PTN0.25 and PTN0.13 ([Techflex Flexo PET](https://www.techflex.com/general-purpose/flexo-pet),
[PTN0.13 data sheet](https://www.datasheets.com/techflex/ptn0-13bk1000)). Buy about 0.5 m of 1/4 in and 0.25 m of 1/8 in per arm.
Cut the sleeve with a hot knife, or put heat-shrink over each end, so the braid does not fray. If you want to open the harness
without unplugging, use a self-wrapping split sleeve such as [Techflex F6](https://www.techflex.com/prod_f6v.asp) in the size for
each bundle instead.

**Free length at each joint.** "Needed" is the longest distance between the bundle's last fixed point on one link and its first on
the next, over the joint's whole range, plus 6 mm to bend.

| Joint | How the bundle crosses | Drawn (mm) | Needed (mm) | Spare (mm) |
|---|---|---|---|---|
| J1 | slides through the base guide | storage loop gives 90.9 | J1 at 90 degrees pulls 75.8 | 15.1 |
| J2 | service loop | 71.5 | 67.3 | 4.2 |
| J3 | on the axis, bends up to 111 degrees at the clip | 35.3 | 34.9 | 0.3 |
| J4 | on the axis, bends up to 102 degrees at the clip | 29.7 | 27.6 | 2.1 |
| J5 | service loop | 60.1 | 59.4 | 0.7 |

**Clearance.** Each sleeve and each lead (as its 3 wires) clears every part, screw and tie by at least -0.01 mm: a touch, where a
clash would be below -0.3 mm. This holds at the 12 poses of the interference check and in 10 degree steps over each joint's whole
range. The model moves every cable point with the joints it crosses (a twist model, not a cable simulation). One sweep pose,
J3 at -140 degrees with the wrist pointing down, is not reachable: the gripper is already inside the turret there.

**Leads.** The SG995 lead is about 300 mm ([Wiltronics MG995 data sheet](https://www.wiltronics.com.au/wp-content/uploads/datasheets/ha9765-m-datasheet-v2.pdf)).
Route lengths and the joints, from `harness_check.json`:

| Servo | Route (mm) | With a 300 mm lead | Soldered joint | New lead, joint to board (mm) |
|---|---|---|---|---|
| J1 | 131 | reaches, 169 mm spare | none | |
| J2 | 204 | reaches, 96 mm spare | none | |
| J3 | 503 | 203 mm short | forearm x 10, 77 mm from the servo | 426 |
| J4 | 502 | 202 mm short | forearm x 20, 66 mm from the servo | 436 |
| J5 | 618 | 318 mm short | forearm x 30, 172 mm from the servo | 446 |
| J6 | 682 | 382 mm short | forearm x 40, 224 mm from the servo | 457 |

A route length is the drawn length at HOME; the free-length table above shows that its loops cover every joint's range.
J1 and J2 plug straight in; coil the spare in the base. J3 to J6 need longer leads. A plug-in servo extension would mate where the
stock lead ends: with a 300 mm lead that is in the lid grommet (J3, J4), in the upper arm channel (J5) and at the start of the J3 bend
(J6). The mated plugs are 7.6 mm wide (3 contacts at 2.54 mm) and do not pass a grommet, clip or tie. So give each of these four a
soldered joint on the forearm's -Y side, between the J3 clip and the floor grommet. That stretch rides with the forearm, never bends
and passes no clip, and every stock lead down to about 230 mm reaches it.

1. Cut a 24 in servo extension (for example [Pololu 2185](https://www.pololu.com/product/2185)) and keep the end that plugs onto the board.
2. Cut the stock lead at its joint (table above, x measured from the J3 axis along the forearm).
3. Slide 1.6 mm heat-shrink over each wire and a 4.8 mm piece over the lead. Solder wire to wire: GND, V+ and signal (brown, red
   and orange on the SG995). Shrink.
4. The four joints sit 10 mm apart, so the bundle stays thin. Coil the spare of the new leads in the base: a 24 in (610 mm)
   extension leaves about 150 mm on the longest (J6).

**J1.** The bundle slides through the base guide. When the turret turns back, the slack has to fall back into the storage loop by
its own weight. Check this on the first build (assumption 9).

## 13. Assumptions to verify on the first build

1. Servo mass 55 g and stall torque 0.98 N.m at 6 V are class values for MG995-type servos. Weigh one and measure stall current;
   rerun `statics.py` with the real numbers.
2. Servo body dimensions in `P` (40.7 x 19.7 x 37, tab holes 48.5 x 10) follow the MG995 outline. Measure one SG995 before printing.
3. The round horn is taken as 21 mm diameter, 2 mm plate, holes on 14 and 17 mm circles. Check the horn in your accessory bag.
4. PLA fatigue strength for the gear (about 20 MPa) is an estimate. Watch the pinion and keep the spare.
5. The print time is an estimate from volume. Slice to confirm on your printer.
6. Printed masses come from the shell model above. Weigh the upper arm, wrist and gripper after printing; if they differ by more than
   10 %, put the real values in SPEC 2.1 and `arm_config.h`.
7. The back wall is fitted to the KiCad 3D models of the I/O parts. The J2 model is drawn from the WAGO data sheet; the wire entry and
   push-button heights are read off its front view. On the first board, check that the shell slides over J2, that a ferrule goes
   into each wire hole and a 2.5 mm blade releases it, that each
   button cap clicks its switch with about 0.75 mm of travel, and that a USB-C cable and the 6 V plug seat fully.
8. The stock servo lead is taken as 300 mm (section 12). Measure one: the forearm joints need at least about 230 mm (J6).
9. When J1 turns back, the trunk's slack has to fall back into the storage loop by its own weight. If it bunches up at the base guide,
   hold the loop to the base plate with a light elastic band.
10. The mass model counts the servo leads on the arm at 25 g per metre (`statics.py`: 4 leads over the upper arm, 3 over the
    forearm), but not the sleeves. Weigh 1 m of lead and of each sleeve; if they differ much, change `cable_g_per_m` and rerun it.
