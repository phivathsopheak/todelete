# SAM-6 exhibition build

<!-- Written by docs/expo/fill_expo.py from docs/expo/EXPO.template.md and build/expo/expo_report.json: edit the template, then run it. -->

The exhibition arm is the nominal SAM-6, built only from parts the Stablu Studio stocks, plus 1 bought 6 V 5 A adapter, 4 bought servo extension leads and a few small screws (section 3).
The printed design is the same. `hardware/mech/expo.py` imports the nominal `hardware/mech/parts.py` (read only) and replaces only what the swap needs.
The firmware is the same code, built for an ESP32 DevKit (`firmware/README.md`, section 8).

Where it is:
- `hardware/mech/expo.py`: the variant's parts, checks and cable plan.
- `build/expo/stl/` and `build/expo/step/`: every part to print, the unchanged nominal parts included.
- `build/expo/sam6_expo.glb`: the assembled arm in 3D, on the workspace board. Any glTF viewer opens it.
- `build/expo/views/expo_overview.png`: the front, the back and the electronics deck, labelled.
- `build/expo/expo_report.json`: every number in this guide.

Every number here comes from `build/expo/expo_report.json`, written by `expo.py` (built 2026-12-08 04:44, cable plan 2026-12-08 09:20, on `parts.py` of 2026-12-08 04:23).
Run it again after any change:

```bash
python -u hardware/mech/expo.py --out build/expo            # all 12 check poses and a J1 sweep, about 20 min
python -u hardware/mech/expo.py --quick --out build/expo    # home pose only, about 2 min
python -u hardware/mech/expo.py --cables --out build/expo   # cable plan only (after measuring the leads), under 1 min
python .agents/skills/mech-cadquery/scripts/export_parts.py hardware/mech/expo.py --out build/expo   # STEP + STL
python hardware/mech/expo_glb.py                            # the 3D files (GLB), about 1 min
python hardware/mech/expo_views.py                          # the overview picture, about 1 min
python docs/expo/fill_expo.py                               # this guide, from the report
```

Status: designed and checked in CAD at 14 poses (the 12 check poses, and J1 at -90 and +90). Not printed, not built, not tested on hardware. Section 9 lists what was checked and what was not.

## 1. What changes and why

| Nominal | Exhibition | Why |
|---|---|---|
| 6807 turret bearing | `turret_ring` pressed into the 6807 seat, `turret_keeper` under it, 3 M3 x 8 up into the hub | The Studio has no bearings |
| 2 608 bearings and the M8 x 85 bolt | 2 `shoulder_bushing` in the 608 seats, a printed `shoulder_pin`, `pin_washer` and 1 M3 x 8 | No bearings, no M8 bolt |
| 2 623 idler bearings | 2 `idler_bushing` in the 623 seats and 2 `idler_sleeve`, clamped with the axis clip by the idler screw | No bearings |
| SAM-6 Controller PCB | ESP32 38-pin DevKit (CPMIC001) upside down behind the USB-C opening, and the UNO sensor shield (CPMIC003) as the 6 V servo bus | No PCB in a week. Both are in the Studio |
| PCB DC jack | DC female connector (CPCNW012) in a V-cradle behind the same opening | The adapter plugs in as before |
| PCB WAGO J2 | `j2_cover` closes its 2 wire holes and 2 slots | The DevKit sits right behind them |
| none | KCD1 rocker switch (CPPAC007) in a new window at y -35, the mirror of the DC jack | It is the servo power switch and the stop |
| `shoulder_spacer` | dropped | The bushings and the pin set the spacing |
| 4 M3 x 20 under the base | 4 M3 x 8 without the workspace board, 4 M3 x 30 through it | The Studio has no M3 x 20. The 4 corner pilots go 4 mm deeper |
| Braided sleeves and heat shrink on the harness | Tape | The Studio has neither. The 4 servo extension leads (J3 to J6) are bought, as the nominal's are |

`base_shell`, `base_plate` (now the electronics deck) and `turret_hub` change. Every other printed part is the nominal part, unchanged.

## 2. Parts from the Studio

The Studio list shows no stock numbers. Count the parts on the shelf before you start.

| Qty | Part | SKU | Use |
|---|---|---|---|
| 6 | Servo MG995 180° | CPMNS005 | J1 to J6 |
| 1 | 38 Pins ESP32 CP102 Type-C, with a data cable | CPMIC001 | controller |
| 1 | Arduino UNO R3 Sensor Shield 5V | CPMIC003 | 6 V servo bus (V and G pins only) |
| 1 | DC Female Connector | CPCNW012 | adapter input |
| 1 | Switch KCD1 10x15 | CPPAC007 | servo power and stop |
| 1 pack | 10k resistors, 10 pcs | CPPAC008 | VIN divider (3 used) |
| 6 | M-F jumpers 10 cm | CPCNW017 | servo chains (section 7) |
| 12 | M-F jumpers 20 cm | CPCNW008 | servo chains (section 7) |
| 4 | F-F jumpers 10 cm | CPCNW016 | DevKit GND to the bus (1), divider (3) |
| 1 m | Wire 22 AWG red | CPCNW004 | DC + to the switch, switch to the shield |
| 1 m | Wire 22 AWG black | CPCNW005 | DC - to the shield |
| 1 | Electronic black tape | TLGNT001 | joints, splices, bundle wrap |
| 1 pack | Nylon Cable Tire 7pcs | no SKU | cable ties: 2 in the upper arm web, 1 at the base anchor (3 used) |
| 1 | Solder wire 50 g Sn63/Pb37 | TLHET003 | splices, divider |
| 1 | 50 W glue gun with sticks | TLHET002 | DevKit, DC connector, `j2_cover`, bolt caps |
| 1 | Screwdriver set | TLHAT001 | |
| 19 | Screw M3*8mm, countersunk | no SKU | hub 4, lid 3, forearm cover 4, keeper 3, pin washer 1, base 4 (without the board) |
| 4 | Screw M3*30mm, countersunk | no SKU | base through the workspace board (then 4 fewer M3 x 8) |

Notes:
- The 2 wire listings have swapped pictures: the red wire shows the CPCNW005 image. Order by the colour in the name.
- The 2 screw listings have no SKU. Both screws are countersunk Phillips in their photos. The keeper, the pin washer and the base have countersinks for them.
- The cable tie listing has no SKU and is not shown in the shop (unlisted): ask the team. Its tie size is not given. The nominal ties are 2.5 mm wide and the anchor's slot is 3.0 x 1.6 mm, so check that a tie passes it.
- The Studio-only fallbacks of section 3 need 3 more M3 x 8 and 2 more M3 x 30.

## 3. To buy or find

- 1 adapter, 6 V 5 A, centre positive. Its barrel plug must fit the DC female connector (CPCNW012): take the connector to the shop.
- 4 servo extension leads, 24 in (610 mm), for J3 to J6: the nominal's leads (ENGINEERING.md section 11, for example Pololu 2185). The Studio has none.
  Pick leads whose wire is no thicker than the servo's own (the model uses 1.1 mm per wire), so the 12 wires stay within the 6.5 mm bundle the J3 axis clip takes (section 7).
  The Studio's 22 AWG wire does not replace them: its listing gives 1.7 mm across, so 12 of them need more than 6.5 mm, and it does not say the wire is stranded (solid wire breaks when it keeps bending).
- 1 M3 x 16 pan screw, 1 M3 nyloc nut and 1 M3 washer for the finger B pivot (as the nominal). The Studio has no screw that fits there.
- 24 M2 x 6 self-tapping horn screws, only if the servo bags have none (the nominal takes them from the bags).
- Grease for the J1 plain bearing and the shoulder pin: any PTFE or lithium grease. Section 5 says why it is needed.
- A USB charger for the phone demo. The DevKit always runs on USB.
- Better than the fallbacks below, if you find them: 2 M3 x 10 pan (idlers) and 3 M3 x 12 countersunk (upper arm side plate), as the nominal.

Studio-only fallbacks:
- Idlers: 2 M3 x 30 cut to 11 mm. Thread an M3 nut on first, cut, file the end, then unscrew the nut to clean the thread.
  The countersunk head sits 1.05 mm proud in the clip's pan-head pocket. It engages 4.35 mm (nominal M3 x 10: 4.4 mm) and its tip stays 1.65 mm from the servo case.
  This assumes a 5.5 mm head: measure yours.
- Upper arm side plate: 3 M3 x 8 countersunk. They go 4 mm into the web instead of 8 mm.

Not needed: bearings, the M8 bolt, braided sleeve, heat shrink. The bundle and the splices are wrapped in tape instead.
If you can get heat shrink with the leads (12 of 1.6 mm and 4 of 4.8 mm, as the nominal), use it on the 4 forearm joints instead of tape.

## 4. Print

Print these first and test the fits: `fit_coupon` (nominal: servo, bearing seats, screws) and `expo_fit_coupon` (6807 seat for the ring, cheek bore for the pin, KCD1 window, DC barrel V).
Printed holes come out about 0.1 to 0.2 mm small. If the ring, a bushing or the pin does not go in, sand the new part, not the seat.

New and changed parts (all the others are the nominal parts):

| Part | Qty | Filament (g) | Print |
|---|---|---|---|
| `expo_fit_coupon` (new) | 1 | 19.2 | print first: ring seat, cheek bore, KCD1 window, 3 walls, 30% |
| `base_shell` (changed) | 1 | 135.6 | upside down (top on bed), 3 walls, 15% gyroid, no supports |
| `base_plate` (changed) | 1 | 58.9 | flat, 3 walls, 20% infill (electronics deck) |
| `turret_hub` (changed) | 1 | 16.7 | flange on bed, 4 walls, 40% infill (bearing fit) |
| `turret_ring` (new) | 1 | 6.4 | flat, 4 walls, 100% infill: crush ribs at the seat |
| `turret_keeper` (new) | 1 | 3.3 | bottom face down, 4 walls, 100% infill |
| `shoulder_bushing` (new) | 2 | 5.3 | standing, 4 walls, 100% infill, 2 pieces |
| `shoulder_pin` (new) | 1 | 5.6 | standing on its head, brim, 100% infill, 0.12 mm layers |
| `pin_washer` (new) | 1 | 0.2 | flat, countersink up, 100% infill |
| `idler_bushing` (new) | 2 | 0.4 | standing, 100% infill, 2 pieces (J3, J4) |
| `idler_sleeve` (new) | 2 | 0.2 | standing, 100% infill, 2 pieces (J3, J4) |
| `j2_cover` (new) | 1 | 0.2 | plate face down, 100% infill |

Totals: 560 g of PLA for the whole arm, 252 g of it new or changed, about 15.7 h at 8 mm³/s (same model as print_check.py: PLA 1.24 g/cm3, 0.4 mm per wall, infill from the note).
Print 1 spare `shoulder_pin`. It is the most loaded printed part (section 11).

## 5. Assembly: what is different

Follow the nominal assembly, with these changes.

**Turret (J1).**
1. Press `turret_ring` into the 6807 seat of the base. Its crush ribs go 0.17 mm into the seat.
2. Grease the ring bore, its top face and the keeper lip.
3. Put the turret hub tube through the ring from above (radial clearance 0.17 mm).
4. From below, before the J1 servo goes in, put `turret_keeper` on and drive its 3 M3 x 8 up into the hub.
   Tighten them in turns until the turret does not rock but still turns with a slight drag. The keeper has 0.4 mm of travel for this.
5. Then fit the J1 servo as in the nominal build.

Why grease: the plain bearing needs a preload so the turret does not tip under the arm's moment.
At the firmware torque limit that is 29.5 N. The friction is then about 0.122 N.m greased and 0.366 N.m dry (assumed friction coefficients 0.1 and 0.3).
The J1 servo is used up to 0.49 N.m (stall 0.98 N.m). Dry, the bearing would take most of it.

**Shoulder (J2).**
1. Press the 2 `shoulder_bushing` into the 608 seats. Their ribs go 0.15 mm into the seats.
2. Grease the pin. Slide `shoulder_pin` in from -Y, through the cheeks and both bushings (radial clearance 0.2 mm in the bushings, 0.05 mm in the cheeks).
3. On +Y: `pin_washer` and 1 M3 x 8 countersunk into the pin's pilot.
4. Total axial play: 0.3 mm.

**Elbow and wrist idlers (J3, J4).**
1. Press each `idler_bushing` into its 623 seat until it sits 0.2 mm under the plate's outer face, so the axis clip does not rub it.
2. Put `idler_sleeve` in the bushing (radial clearance 0.2 mm).
3. Clamp the axis clip and the sleeve against the forearm with the idler screw: the nominal M3 x 10 pan engages 4.4 mm and its tip stays 1.6 mm from the servo case. Do not use a longer screw.

**Base screws.**
- Without the workspace board: 4 M3 x 8 countersunk, up through the plate's countersinks into the corner bosses.
- On the workspace board: 4 M3 x 30 countersunk, up through the board. Open each board hole from below with a larger drill bit, by hand, so the heads sit flush.
  The tips then end 24 mm above the plate's bottom face, 1 mm short of the deepened pilots.

**Bolt caps.** The nominal caps fit over the pin's hex head and over the pin washer. Hold each with a dot of hot glue.

## 6. Electronics deck and wiring

The deck (`base_plate`) holds the DevKit upside down, the shield on 4 posts, and the DC connector in a V-cradle.
The DevKit's USB-C receptacle sits against the inside of the back wall, behind its opening.

**Order.**
1. Mark the DevKit's GPIO 13, 18, 19, 23, 25, 26, 34 and GND pins before you turn it over.
2. DevKit: upside down on its platform, the USB-C in the wall opening. Fix it with hot glue on the platform sides, not on the pins.
3. Shield: trim its bottom header pins, then set it on its 4 posts. Remove its SEL jumper, so the V pins take the terminal's 6 V.
4. DC connector: in the V-cradle, the barrel in the DC opening. Hot glue.
5. KCD1: solder its 2 wires first, then snap it into its window from outside.
6. `j2_cover`: into the old WAGO pocket from inside, with a dot of hot glue.
7. The nominal button caps and light pipe stay as plugs. The deck's backstop and the DevKit hold the caps. Nothing is behind them.

**Wiring.** MG995 wire colours: brown is -, red is +, orange is the signal.

| From | To | Wire |
|---|---|---|
| DC connector + | KCD1, pin 1 | red 22 AWG |
| KCD1, pin 2 | shield power terminal + | red 22 AWG |
| DC connector - | shield power terminal - | black 22 AWG |
| shield G pin | DevKit GND | F-F jumper |
| shield V pin | divider top: 2 10k in series down to the middle | F-F jumper, 1 end cut and soldered |
| divider middle | DevKit GPIO34 | F-F jumper, 1 end cut and soldered |
| divider middle, through 1 10k | shield G pin | F-F jumper, 1 end cut and soldered |
| servos J1 to J6, orange | DevKit GPIO 13, 18, 19, 23, 25, 26 | M-F chains (section 7) |
| servos, red | shield V pins | M-F chains |
| servos, brown | shield G pins | M-F chains |

Rules:
- The DevKit runs on USB only: a USB charger for the phone demo, the PC for the PC demo. Never connect the 6 V bus to its 5V, VIN or 3V3 pin.
- The shield's S pins are not used. The signals go straight to the DevKit.
- Tape over every solder joint.

**First power-up, without servos.**
1. Adapter in, rocker on. Measure the shield's terminal: about 6 V, + on the + side.
2. Measure each V pin you will use against G: the same 6 V. If a V pin shows nothing, use another one.
3. Measure GPIO34 against GND: about a third of the bus voltage.
4. Rocker off. Plug the DevKit into USB and flash it (section 8).
5. Rocker on. Send `STATUS?`: `vin` should match your meter. Then connect the servos.

## 7. Cables in both versions

**How the plan works.**
- The leads follow the nominal harness route (`parts.harness_route`, ENGINEERING.md section 12). From the gripper down: the forearm lead grommet, the J4 and J3 axis clips, round the back of plate L, 2 cable ties under the upper arm web (tie 2 nearer the elbow, tie 1 nearer the shoulder), the J2 service loop, the lid grommet, the turret exit grommet, the base guide, the storage loop in the base and the anchor tie under the base top. Each servo's lead joins the route at that servo. Past the anchor tie the leads lie free in the base, on the deck side.
- Model: the ties hold the cable, so each stays at its place along it. The cable slides through the clips, the grommets and the base guide as the joints turn, and the storage loop gives the length.
- Checked over 36 poses: the 12 check poses, J1 at -90, -45, +45 and +90, and every check pose turned to J1 -90 and +90.
- J3 to J6, as the nominal: each servo lead is cut on the forearm and soldered to a bought 24 in extension. The extension's plug lies in the base, past the anchor tie, and takes the M-F jumpers there.
- A splice sits only where the cable stays still. At every pose it stays 10 mm from every clip, grommet and tie, the cable turns at most 15° across it, and that turn changes by at most 10° from pose to pose.
  On the forearm that holds for forearm x 8 to 35 for J3, 8 to 36 for J4, 18 to 50 for J5 and 18 to 47 for J6 (mm from the J3 axis). The plan puts the splices at least 10 mm apart, as close as it can to the nominal's places (forearm x 10, 20, 30 and 40 mm for J3 to J6).
- J1 and J2 reach the base with their own leads, so their servo plugs take the jumpers there.
- A plugged joint (a plug and 3 jumper housings, or 2 jumper housings) is rigid and about 30 mm long. Its centre must stay 23 mm from every clip, grommet and tie, and the cable may turn at most 30° across it, at every pose. So no plugged joint rides in a loop or a bend.
- Assumed: servo lead 300 mm (case to plug end), extension 610 mm, jumpers 100, 200 and 300 mm, 15 mm of wire lost with each connector cut off, 10 mm overlap per splice. Measure yours (section 10).
- From the junction in the base, where the trunk starts: 65 mm to the farthest DevKit pin and 134 mm to the farthest shield pin, with 30 % slack.

**Exhibition arm.** Each servo gets 1 chain for the signal and 2 for + and -. Here each chain is a single M-F jumper. Lengths are mm from the servo case, along the cable.

| Servo | Servo end | Signal chain (mm) | + and - chains (mm, each) | Joints (mm from the servo) |
|---|---|---|---|---|
| J1 | plug at 300 | 100 | 200 | 300: servo plug, in the base |
| J2 | plug at 300 | 100 | 200 | 300: servo plug, in the base, 114 past the anchor tie |
| J3 | cut at 77 (223 off, with the plug), spliced to an extension at forearm x 10 | 100 | 200 | 77: splice, between the forearm lead grommet and the J3 axis clip, 12 from the J3 axis clip at worst<br>662: extension plug, in the base, 173 past the anchor tie |
| J4 | cut at 67 (233 off, with the plug), spliced to an extension at forearm x 20 | 100 | 200 | 67: splice, between the forearm lead grommet and the J3 axis clip, 22 from the J3 axis clip at worst<br>652: extension plug, in the base, 163 past the anchor tie |
| J5 | cut at 171 (129 off, with the plug), spliced to an extension at forearm x 30 | 100 | 200 | 171: splice, between the J4 axis clip and the J3 axis clip, 23 from the J3 axis clip at worst<br>756: extension plug, in the base, 154 past the anchor tie |
| J6 | cut at 224 (76 off, with the plug), spliced to an extension at forearm x 40 | 100 | 200 | 224: splice, between the J4 axis clip and the J3 axis clip, 18 from the J4 axis clip at worst<br>809: extension plug, in the base, 145 past the anchor tie |

Total: 18 M-F jumpers, 4 extension leads and 12 solder splices (3 each for J3 to J6).
J1 and J2 plug in the base. From J3 to J6, every joint in the arm is soldered and every plugged joint is in the base, past the anchor tie. None of the 4 splices in the arm bends as the arm moves: the cable does not turn across them at any of the 36 poses. At home, each extension reaches 145 to 173 mm past the anchor tie, so its plug lies in the base with spare to coil.
Every chain reaches its pins with at least 4 mm to spare (the least: J6 signal), on top of the 30 % slack.

How to make each joint:
- Plugged (in the base only): the jumper's male end into the servo plug, the extension's plug or the next jumper's female end. Wrap 2 turns of tape around it so it cannot pull apart.
- Splice (J3 to J6), as the nominal: cut the servo lead at its splice place (the table), and cut the male end off the extension, keeping its plug end.
  Strip and solder wire to wire: - to -, + to +, signal to signal (brown, red and orange on the MG995). Check the extension's wires with a meter, by their place in its plug.
  Tape each wire on its own, then the 3 together, about 5 mm past the solder, as the nominal's 20 mm heat shrink would. Keep the tape out of the J3 clip.
- Before you close the base, mark each wire end with its servo and S, + or -.

**Bundle.** The Studio has no braided sleeve: tape the bundle at short intervals.
Where it snaps into the axis clips it must stay as thin as the nominal sleeves: at most 6.5 mm across at the J3 clip and 5.5 mm at the J4 clip.
Tie it as the nominal does, with the Studio's nylon ties (section 2): 2 ties through the slots of the upper arm web, and 1 round the trunk at the anchor under the base top.
Fit that last one with the base upside down, before the deck goes in: tie the trunk to the anchor, coil the spare between the tie and the deck, then plug the jumpers onto the deck pins.

**Nominal arm.** Its harness is in ENGINEERING.md section 12: the route, grommets, clips, ties and sleeves, and for J3 to J6 a 24 in servo extension soldered on the forearm, where the bundle never bends. `check_harness.py` checks it.
The exhibition arm uses the same extensions at forearm x 10, 20, 30 and 40 mm for J3 to J6, the nominal's places. It differs in 2 ways: tape instead of the sleeves and the heat shrink, and M-F jumpers from each plug to the DevKit and the shield.
That section uses the drawn route at home. This plan sums each route piece's worst length over the poses, an upper bound, so its lengths are longer (`nominal_route_mm` in the report).

To plan again with your measured lengths: set `X["lead_mm"]`, `X["jumpers_mm"]`, `EXT_MM`, `CUT_MM` and `SPLICE_MM` in `expo.py`, run `expo.py --cables`, then `fill_expo.py` (the commands at the top).

## 8. Demos

Flash once, from the `firmware` folder (`firmware/README.md`, section 8):

```bash
pio run -e sam6_expo -t upload        # firmware
pio run -e sam6_expo -t uploadfs      # web UI
```

**Phone.** The arm opens a Wi-Fi access point named `StabluArm-` and 4 characters.
The default password is `stablu123`: change it before the exhibition with `WIFI AP <new password>` over USB.
Join it from the phone and open http://192.168.4.1 (or http://stabluarm.local).

**PC with a webcam.** USB from the PC to the DevKit. Then:

```bash
python software/python/examples/08_color_sorting_webcam.py --calibrate   # once, with the camera fixed
python software/python/examples/08_color_sorting_webcam.py --auto        # sorts when the cubes stay still for 2 s
```

The GUI lists the DevKit's port but does not preselect it: choose it by hand.
The Web Serial page first shows Espressif ports only: cancel that picker, then accept "Show all serial ports?".

## 9. What was checked

Checked:
- CAD: all 37 parts of the assembly build as 1 valid solid each.
- Interference at 14 poses (the 12 check poses, and J1 at -90 and +90): no overlap between any 2 parts. 4 designed contacts: the crush ribs and the parts that rest on the deck.
- Clearances, measured on the solids:

  | Pair | mm |
  |---|---|
  | Turret keeper to base shell, J1 -90 to +90 | 0.3 |
  | Keeper screws to base shell, J1 -90 to +90 | 0.62 |
  | Turret keeper to J1 servo | 2 |
  | Keeper screws to J1 servo | 2 |
  | J3 axis clip to idler bushing | 0.2 |
  | J4 axis clip to idler bushing | 0.2 |
  | Shield to J1 servo | 1.4 |
  | Shield to base shell | 4.51 |
  | DevKit to `j2_cover` | 0.3 |
  | DevKit to J1 servo | 6.19 |
  | DC connector to DevKit | 5 |
  | KCD1 to shield | 7.5 |
  | KCD1 to deck | 5.44 |
  | `j2_cover` to deck | 0.36 |
  | DevKit to base shell | 0 |

  The DevKit's USB-C touches the back wall on purpose: it sits against the inside of its opening.
- Fits, J1 bearing preload and friction, shoulder pin stress and idler screws: estimates in the report (`numbers`).
- Cable plan over 36 poses (section 7).
- Firmware: `pio run -e sam6_expo` builds (2026-12-08 05:18). RAM 63960 bytes (19.5 %), flash 1112038 bytes (35.4 %).
- Python tests (`software/python`, 2026-12-08 05:18): all 174 pass.
- On the earlier firmware (2026-12-08 01:45), `pio run -e sam6` built too, and the firmware subagent ran the native tests (21 of 21) and `buildfs`. Those were not run again.

Not checked:
- Nothing is printed, built or powered. The DevKit, shield, DC connector, KCD1, servo leads, extension leads and jumpers are models from listings (section 10).
- The friction coefficients and the PLA strength across layers are assumed.
- The cable model bends loops with the joints. It is not a cable simulation. The 23 mm gap and the 30° limit for a plugged joint, and the 15° and 10° limits for a splice, are judgement, not measured. How long a taped splice lasts was not tested.
- The firmware has not run on a DevKit. Example 08 has not run with a camera.
- Known firmware gaps: the web UI shows 0.00 A (there is no current sensor), the `HELP` text says `OFF` makes the servos limp (here the 6 V stays on), the GUI does not preselect the port, and the Web Serial picker filters Espressif ports first.

## 10. Measure first

1. Servo lead, case to plug end (300 mm assumed). Set `X["lead_mm"]` and run `expo.py` again.
2. Extension leads, end to end (610 mm assumed), and their wire across (1.1 mm in the model). Set `EXT_MM` and run `expo.py --cables` again.
3. Jumpers, end to end (100, 200 and 300 mm assumed), and the wire lost when you cut a connector off (15 mm assumed).
4. DevKit: board 52.0 x 28.5 x 1.6 mm, header rows 25.4 mm apart, USB-C 8.94 x 3.26 mm (the largest 38-pin DevKit, assumed). Check it lies on its platform with the USB-C centred in the opening.
5. Shield: it must drop into its 58.5 mm square pocket. With SEL removed, its V pins must read the terminal voltage.
6. DC connector: its barrel must sit in the 10.5 mm V-cradle, and the adapter plug must fit it.
7. KCD1: it must snap into the 9 x 13.5 mm window (test on `expo_fit_coupon`). Check its current rating: it carries all the servo current.
8. If you cut M3 x 30 for the idlers: the countersunk head diameter (5.5 mm assumed).
9. The servo bags: 4 tab screws per servo, the horn screws, and the horn size the nominal assumes (ENGINEERING.md section 13, item 3).

## 11. Risks

1. J1 plain bearing. Without grease the friction takes most of the J1 servo's torque. Grease it and set the keeper by feel. If J1 jerks, loosen the keeper screws a little.
2. Shoulder pin. If J2 stalls, the pin carries 87.1 N. Its bending stress is then 10.9 MPa at the bushing's far edge: a safety factor of 1.8 against an assumed 20 MPa across the layers. Print a spare and keep the firmware torque limits on. Do not force the arm by hand.
3. The keeper turns 0.3 mm from the shell. If it rubs, sand its rim.
4. No current reading. The firmware cannot see a blocked servo. The rocker is the stop: keep it within reach at the booth.
5. The shield's thin traces carry all the servo current. Feel them after a demo run: warm is fine, hot is not.
6. Thin wires drop voltage. Each servo's current runs through its lead, its extension (J3 to J6) and a jumper. If the gripper grips weakly, measure the voltage at its servo while it grips, and check its joints.
7. Plugged joints can work loose. Tape each one, and check them every morning of the exhibition.
8. 12 taped splices carry the servo current. They sit where the cable does not bend, but tape holds less well than the nominal's heat shrink. Before you close the arm, check each lead end to end with a meter: each wire connects, and no wire touches another. If a servo twitches or stops at the booth, check its splices and plugs first.
9. Change the Wi-Fi password before the doors open.
10. Studio stock is unknown: count the parts first.
11. The extension leads and the adapter are bought: order them first, so they arrive before the build.

## 12. Sources

- Sensor shield V5.0: https://protosupplies.com/product/sensor-shield-v5-0/ and the PiShop sensor shield V5 page (pishop.us).
- ESP32 38-pin DevKit, USB-C, CP2102: the Cirkit Designer page (docs.cirkitdesigner.com, esp32-38p-typec-cp2102) and the zaitronics.com.au 38-pin ESP32 page.
- DC female connector: https://manuals.plus/asin/B0BB37BB8L
- KCD1 rocker size: the envistiamall.com mini rocker switch listing.
- Studio parts and SKUs: the Studio parts list.
