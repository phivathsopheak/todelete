# SAM-6 exhibition build

<!-- Written by docs/expo/fill_expo.py from docs/expo/EXPO.template.md and build/expo/expo_report.json: edit the template, then run it. -->

The exhibition arm is the nominal SAM-6, built only from parts the Stablu Studio stocks, plus 1 bought 6 V 5 A adapter, EXT_COUNT bought servo extension leads and a few small screws (section 3).
The printed design is the same. `hardware/mech/expo.py` imports the nominal `hardware/mech/parts.py` (read only) and replaces only what the swap needs.
The firmware is the same code, built for an ESP32 DevKit (`firmware/README.md`, section 8).

Where it is:
- `hardware/mech/expo.py`: the variant's parts, checks and cable plan.
- `build/expo/stl/` and `build/expo/step/`: every part to print, the unchanged nominal parts included.
- `build/expo/sam6_expo.glb`: the assembled arm in 3D, on the workspace board. Any glTF viewer opens it.
- `build/expo/views/expo_overview.png`: the front, the back and the electronics deck, labelled.
- `build/expo/expo_report.json`: every number in this guide.

Every number here comes from `build/expo/expo_report.json`, written by `expo.py` (BUILT_AT, on `parts.py` of PARTS_AT).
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

Status: designed and checked in CAD at POSES_CHECKED poses (the 12 check poses, and J1 at -90 and +90). Not printed, not built, not tested on hardware. Section 9 lists what was checked and what was not.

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
| Braided sleeves and heat shrink on the harness | Tape | The Studio has neither. The EXT_COUNT servo extension leads (EXT_SERVOS) are bought, as the nominal's are |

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
| JUMPER_ROWS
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
- EXT_COUNT servo extension leads, 24 in (EXT_LEN mm), for EXT_SERVOS: the nominal's leads (ENGINEERING.md section 11, for example Pololu 2185). The Studio has none.
  Pick leads whose wire is no thicker than the servo's own (the model uses 1.1 mm per wire), so the 12 wires stay within the CLIP_J3 mm bundle the J3 axis clip takes (section 7).
  The Studio's 22 AWG wire does not replace them: its listing gives 1.7 mm across, so 12 of them need more than CLIP_J3 mm, and it does not say the wire is stranded (solid wire breaks when it keeps bending).
- 1 M3 x 16 pan screw, 1 M3 nyloc nut and 1 M3 washer for the finger B pivot (as the nominal). The Studio has no screw that fits there.
- 24 M2 x 6 self-tapping horn screws, only if the servo bags have none (the nominal takes them from the bags).
- Grease for the J1 plain bearing and the shoulder pin: any PTFE or lithium grease. Section 5 says why it is needed.
- A USB charger for the phone demo. The DevKit always runs on USB.
- Better than the fallbacks below, if you find them: 2 M3 x 10 pan (idlers) and 3 M3 x 12 countersunk (upper arm side plate), as the nominal.

Studio-only fallbacks:
- Idlers: 2 M3 x 30 cut to IDLER_CUT mm. Thread an M3 nut on first, cut, file the end, then unscrew the nut to clean the thread.
  The countersunk head sits IDLER_PROUD mm proud in the clip's pan-head pocket. It engages IDLER_ENG mm (nominal M3 x 10: M3X10_ENG mm) and its tip stays IDLER_TIP mm from the servo case.
  This assumes a CS_DK mm head: measure yours.
- Upper arm side plate: 3 M3 x 8 countersunk. They go SIDE_ENG mm into the web instead of SIDE_NOM mm.

Not needed: bearings, the M8 bolt, braided sleeve, heat shrink. The bundle and the splices are wrapped in tape instead.
If you can get heat shrink with the leads (12 of 1.6 mm and 4 of 4.8 mm, as the nominal), use it on the EXT_COUNT forearm joints instead of tape.

## 4. Print

Print these first and test the fits: `fit_coupon` (nominal: servo, bearing seats, screws) and `expo_fit_coupon` (6807 seat for the ring, cheek bore for the pin, KCD1 window, DC barrel V).
Printed holes come out about 0.1 to 0.2 mm small. If the ring, a bushing or the pin does not go in, sand the new part, not the seat.

New and changed parts (all the others are the nominal parts):

PRINT_TABLE

Totals: PRINT_TOTALS.
Print 1 spare `shoulder_pin`. It is the most loaded printed part (section 11).

## 5. Assembly: what is different

Follow the nominal assembly, with these changes.

**Turret (J1).**
1. Press `turret_ring` into the 6807 seat of the base. Its crush ribs go RING_RIBS mm into the seat.
2. Grease the ring bore, its top face and the keeper lip.
3. Put the turret hub tube through the ring from above (radial clearance HUB_IN_RING mm).
4. From below, before the J1 servo goes in, put `turret_keeper` on and drive its 3 M3 x 8 up into the hub.
   Tighten them in turns until the turret does not rock but still turns with a slight drag. The keeper has KEEPER_TRAVEL mm of travel for this.
5. Then fit the J1 servo as in the nominal build.

Why grease: the plain bearing needs a preload so the turret does not tip under the arm's moment.
At the firmware torque limit that is FW_PRELOAD N. The friction is then about FW_GREASED N.m greased and FW_DRY N.m dry (assumed friction coefficients GREASED_MU and DRY_MU).
The J1 servo is used up to SERVO_USE N.m (stall SERVO_STALL N.m). Dry, the bearing would take most of it.

**Shoulder (J2).**
1. Press the 2 `shoulder_bushing` into the 608 seats. Their ribs go SB_RIBS mm into the seats.
2. Grease the pin. Slide `shoulder_pin` in from -Y, through the cheeks and both bushings (radial clearance PIN_IN_BUSHING mm in the bushings, PIN_IN_CHEEK mm in the cheeks).
3. On +Y: `pin_washer` and 1 M3 x 8 countersunk into the pin's pilot.
4. Total axial play: AXIAL_PLAY mm.

**Elbow and wrist idlers (J3, J4).**
1. Press each `idler_bushing` into its 623 seat until it sits IB_RECESS mm under the plate's outer face, so the axis clip does not rub it.
2. Put `idler_sleeve` in the bushing (radial clearance SLEEVE mm).
3. Clamp the axis clip and the sleeve against the forearm with the idler screw: the nominal M3 x 10 pan engages M3X10_ENG mm and its tip stays M3X10_TIP mm from the servo case. Do not use a longer screw.

**Base screws.**
- Without the workspace board: 4 M3 x 8 countersunk, up through the plate's countersinks into the corner bosses.
- On the workspace board: 4 M3 x 30 countersunk, up through the board. Open each board hole from below with a larger drill bit, by hand, so the heads sit flush.
  The tips then end BOARD_TIP mm above the plate's bottom face, BOARD_MARGIN mm short of the deepened pilots.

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
- Checked over POSES poses: the 12 check poses, J1 at -90, -45, +45 and +90, and every check pose turned to J1 -90 and +90.
- EXT_SERVOS, as the nominal: each servo lead is cut on the forearm and soldered to a bought 24 in extension. The extension's plug lies in the base, past the anchor tie, and takes the M-F jumpers there.
- A splice sits only where the cable stays still. At every pose it stays SPLICE_GAP mm from every clip, grommet and tie, the cable turns at most STILL_TURN° across it, and that turn changes by at most STILL_SWING° from pose to pose.
  On the forearm that holds for forearm x STILL_WINDOWS (mm from the J3 axis). The plan puts the splices at least STAGGER mm apart, as close as it can to the nominal's places (NOMINAL_FX).
- J1 and J2 reach the base with their own leads, so their servo plugs take the jumpers there.
- A plugged joint (a plug and 3 jumper housings, or 2 jumper housings) is rigid and about JOINT_LEN mm long. Its centre must stay JOINT_GAP mm from every clip, grommet and tie, and the cable may turn at most BEND_MAX° across it, at every pose. So no plugged joint rides in a loop or a bend.
- Assumed: servo lead LEAD mm (case to plug end), extension EXT_LEN mm, jumpers 100, 200 and 300 mm, CUT mm of wire lost with each connector cut off, SPLICE mm overlap per splice. Measure yours (section 10).
- From the junction in the base, where the trunk starts: TO_DEVKIT mm to the farthest DevKit pin and TO_SHIELD mm to the farthest shield pin, with 30 % slack.

**Exhibition arm.** Each servo gets 1 chain for the signal and 2 for + and -. CHAIN_NOTE Lengths are mm from the servo case, along the cable.

EXPO_TABLE

Total: JUMPER_TOTAL M-F jumpers, EXT_COUNT extension leads and SPLICES solder splices (SPLICE_COUNTS).
PLAN_SUMMARY
Every chain reaches its pins with at least MIN_SPARE mm to spare (SPARE_NOTE), on top of the 30 % slack.

How to make each joint:
- Plugged (PLUGGED_WHERE): the jumper's male end into the servo plug, the extension's plug or the next jumper's female end. Wrap 2 turns of tape around it so it cannot pull apart.
FOLD_LINE
- Splice (SPLICED_SERVOS), as the nominal: cut the servo lead at its splice place (the table), and cut the male end off the extension, keeping its plug end.
  Strip and solder wire to wire: - to -, + to +, signal to signal (brown, red and orange on the MG995). Check the extension's wires with a meter, by their place in its plug.
  Tape each wire on its own, then the 3 together, about 5 mm past the solder, as the nominal's 20 mm heat shrink would. Keep the tape out of the J3 clip.
- Before you close the base, mark each wire end with its servo and S, + or -.

**Bundle.** The Studio has no braided sleeve: tape the bundle at short intervals.
Where it snaps into the axis clips it must stay as thin as the nominal sleeves: at most CLIP_J3 mm across at the J3 clip and CLIP_J4 mm at the J4 clip.
Tie it as the nominal does, with the Studio's nylon ties (section 2): 2 ties through the slots of the upper arm web, and 1 round the trunk at the anchor under the base top.
Fit that last one with the base upside down, before the deck goes in: tie the trunk to the anchor, coil the spare between the tie and the deck, then plug the jumpers onto the deck pins.

**Nominal arm.** Its harness is in ENGINEERING.md section 12: the route, grommets, clips, ties and sleeves, and for J3 to J6 a 24 in servo extension soldered on the forearm, where the bundle never bends. `check_harness.py` checks it.
The exhibition arm uses the same extensions at EXT_FX. It differs in 2 ways: tape instead of the sleeves and the heat shrink, and M-F jumpers from each plug to the DevKit and the shield.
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
- CAD: VALID_COUNT parts of the assembly build as 1 valid solid each.
- Interference at POSES_CHECKED poses (the 12 check poses, and J1 at -90 and +90): EXPO_CLASH_LINE DESIGNED_COUNT designed contacts: the crush ribs and the parts that rest on the deck.
- Clearances, measured on the solids:

  | Pair | mm |
  |---|---|
  CLEARANCE_ROWS

  The DevKit's USB-C touches the back wall on purpose: it sits against the inside of its opening.
- Fits, J1 bearing preload and friction, shoulder pin stress and idler screws: estimates in the report (`numbers`).
- Cable plan over POSES poses (section 7).
- Firmware: `pio run -e sam6_expo` builds (FW_AT). RAM FW_RAM, flash FW_FLASH.
- Python tests (`software/python`, FW_AT): FW_TESTS_LINE
- On the earlier firmware (2026-12-08 01:45), `pio run -e sam6` built too, and the firmware subagent ran the native tests (21 of 21) and `buildfs`. Those were not run again.

Not checked:
NOMINAL_CLASH_LINE
- Nothing is printed, built or powered. The DevKit, shield, DC connector, KCD1, servo leads, extension leads and jumpers are models from listings (section 10).
- The friction coefficients and the PLA strength across layers are assumed.
- The cable model bends loops with the joints. It is not a cable simulation. The JOINT_GAP mm gap and the BEND_MAX° limit for a plugged joint, and the STILL_TURN° and STILL_SWING° limits for a splice, are judgement, not measured. How long a taped splice lasts was not tested.
- The firmware has not run on a DevKit. Example 08 has not run with a camera.
- Known firmware gaps: the web UI shows 0.00 A (there is no current sensor), the `HELP` text says `OFF` makes the servos limp (here the 6 V stays on), the GUI does not preselect the port, and the Web Serial picker filters Espressif ports first.

## 10. Measure first

1. Servo lead, case to plug end (LEAD mm assumed). Set `X["lead_mm"]` and run `expo.py` again.
2. Extension leads, end to end (EXT_LEN mm assumed), and their wire across (1.1 mm in the model). Set `EXT_MM` and run `expo.py --cables` again.
3. Jumpers, end to end (100, 200 and 300 mm assumed), and the wire lost when you cut a connector off (CUT mm assumed).
4. DevKit: board 52.0 x 28.5 x 1.6 mm, header rows 25.4 mm apart, USB-C 8.94 x 3.26 mm (the largest 38-pin DevKit, assumed). Check it lies on its platform with the USB-C centred in the opening.
5. Shield: it must drop into its 58.5 mm square pocket. With SEL removed, its V pins must read the terminal voltage.
6. DC connector: its barrel must sit in the 10.5 mm V-cradle, and the adapter plug must fit it.
7. KCD1: it must snap into the 9 x 13.5 mm window (test on `expo_fit_coupon`). Check its current rating: it carries all the servo current.
8. If you cut M3 x 30 for the idlers: the countersunk head diameter (CS_DK mm assumed).
9. The servo bags: 4 tab screws per servo, the horn screws, and the horn size the nominal assumes (ENGINEERING.md section 13, item 3).

## 11. Risks

1. J1 plain bearing. Without grease the friction takes most of the J1 servo's torque. Grease it and set the keeper by feel. If J1 jerks, loosen the keeper screws a little.
2. Shoulder pin. If J2 stalls, the pin carries PIN_LOAD N. Its bending stress is then PIN_SIGMA MPa at the bushing's far edge: a safety factor of PIN_SF against an assumed PIN_ALLOW MPa across the layers. Print a spare and keep the firmware torque limits on. Do not force the arm by hand.
3. The keeper turns KEEPER_GAP mm from the shell. If it rubs, sand its rim.
4. No current reading. The firmware cannot see a blocked servo. The rocker is the stop: keep it within reach at the booth.
5. The shield's thin traces carry all the servo current. Feel them after a demo run: warm is fine, hot is not.
6. Thin wires drop voltage. Each servo's current runs through its lead, its extension (EXT_SERVOS) and a jumper. If the gripper grips weakly, measure the voltage at its servo while it grips, and check its joints.
7. Plugged joints can work loose. Tape each one, and check them every morning of the exhibition.
8. SPLICES taped splices carry the servo current. They sit where the cable does not bend, but tape holds less well than the nominal's heat shrink. Before you close the arm, check each lead end to end with a meter: each wire connects, and no wire touches another. If a servo twitches or stops at the booth, check its splices and plugs first.
9. Change the Wi-Fi password before the doors open.
10. Studio stock is unknown: count the parts first.
11. The extension leads and the adapter are bought: order them first, so they arrive before the build.

## 12. Sources

- Sensor shield V5.0: https://protosupplies.com/product/sensor-shield-v5-0/ and the PiShop sensor shield V5 page (pishop.us).
- ESP32 38-pin DevKit, USB-C, CP2102: the Cirkit Designer page (docs.cirkitdesigner.com, esp32-38p-typec-cp2102) and the zaitronics.com.au 38-pin ESP32 page.
- DC female connector: https://manuals.plus/asin/B0BB37BB8L
- KCD1 rocker size: the envistiamall.com mini rocker switch listing.
- Studio parts and SKUs: the Studio parts list.
