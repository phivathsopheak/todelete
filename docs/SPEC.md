# StabluArm Mini (SAM-6): system specification v0.3.4

The interface contract between mechanics, PCB, firmware, PC software and curriculum.
If a number here changes, every consumer changes with it. Owner of each section in brackets.

**v0.3.4 (no open holes, cable harness):** every opening in the printed parts is now filled: by the part it is for, a printed
grommet or plug, a screw or the harness. New printed parts: a split guide ring in the base top, split grommets at the turret back,
in the turret lid and in the forearm floor, 2 push-out plugs for the J2 screwdriver holes (a 2 mm hex key pushes them out), and
2 axis clips on the J3 and J4 idler screws that hold the harness on the joint axes. The wrist plates have no windows; blind pockets
on their inner faces keep the wrist at 29.6 g. The wrist and the gripper each get a clip for the gripper lead, the joint caps
cover the horn-screw tips, and a small cap closes the J6 horn-screw hole in finger A's bushing. 30 printed part designs,
36 pieces per arm, about 456 g of PLA. The harness runs in braided PET sleeves;
the J3 to J6 leads are extended with soldered joints on the forearm (ENGINEERING section 12). A cable tie on a printed anchor under
the base top holds the harness at the board, so a pull never reaches the servo plugs. A small M3 washer behind each 623 idler lets
its screw clamp the bearing's inner ring. Lumped masses U 101.7 g, F 188.2 g,
W 93.7 g, G 90.2 g. The rated payload stays 15 g, and with an empty gripper J3 still holds the arm with the gripper level.
Firmware and lessons use the new table in 2.1.

**v0.3.3 (push-in power terminal):** J2, the second power input, is now a WAGO 2086-3202 push-in CAGE CLAMP terminal
(5 mm pitch, 10 A UL, 0.14 to 1.5 mm2) instead of a screw terminal. Its push-buttons sit on the wire entry face, so a wire goes in
and comes out from outside the base: push a ferrule in, or press the button with a 2.5 mm screwdriver through its slot. The base
back wall gives each pole a 3.2 mm wire hole and a 2.8 x 1.3 mm slot. On the board, J2 moves 2.55 mm left, D3 and R15 move a little.

**v0.3.2 (fitted back wall):** the controller moves 2.9 mm towards the back wall: its I/O edge is now 0.5 mm from the wall, so each
connector face sits right behind its opening. Each opening fits its part: USB-C 10 x 4 mm with a 12.4 x 6.4 mm plug seat,
DC jack 7 mm with a 10.4 mm seat, 2 wire holes of 3.6 mm for the screw terminal. RESET, BOOT and USER get printed orange button caps,
and the RGB LED a printed light pipe. 21 printed part designs, 23 pieces per arm. Filament and masses are unchanged (451 g).

**v0.3.1 (CAD fixes and PCB rev 1.0):** the base shell walls now join its top skin, and the forearm tab pillars join its floor:
every printed part is one solid. The base back wall has one opening per connector and button, with debossed labels, instead of one long window.
The print report had old finger masses: G is 89.9 g at 82.7 mm (was 92.8 g at 83.5 mm), F 188.0 g. Payload table in 2.1 updated;
the rated payload stays 15 g. PCB rev 1.0 is 4 layers with black mask, uses an LDL1117S33R LDO (AMS1117 needs too much headroom from USB)
and its over-voltage lock-out trips at 7.69 V. Before the first order: the RGB LED runs from a 4.0 V HT7540-1 (its data input then
accepts 3.3 V logic), and the servo switch gate divider is R3 10 k / R4 1 k (Vgs -4.55 V at 5.0 V in). Firmware adds the `vin_high` fault.
Firmware and lessons use the new table in 2.1.

**v0.3 (mass model corrected):** printed masses now count 0.4 mm of shell per wall (4-wall parts and thin plates were light before),
and the joint caps are in. Lumped masses U 102.7 g, W 93.6 g, G 92.8 g (F unchanged). Rated payload 25 g -> **15 g** anywhere in the
work zone (still 25 g out to r = 185 mm, 240 g at r = 120 mm). Design cube about 6 g. Firmware and lessons use the table in 2.1.
J4 range -90..+90 -> **-110..+70** (q_center -20): HOME is no longer at the servo end stop, and with the gripper down the TCP now
reaches z 80 out to r 179 (was 150). New fingers: the pads hold a 25 mm cube flat at grip 43 %; closed, the pad tips meet.

**v0.2 (mechanical design frozen in CAD):** H0 112 -> 110, L4 95 -> 116.6, J4 range +-100 -> +-90 (servo span),
J6 mapping set by the finger gear (servo 71 to 109 deg), new section 2.1 (work zone, keep-out, torque limit, lumped masses),
rated payload 25 g, workspace board, new `SENSE?` command. Numbers come from `hardware/mech/statics.py` and `docs/engineering/statics.json`.

Brand: Stablu FabLab (`brand/brand.json`). Product: **StabluArm Mini**, model code **SAM-6**.
Tagline: "A real robot arm on your desk." Audience: high school students (14 to 18) and their teachers.

## 1. Architecture

| Item | Choice |
|---|---|
| Motors | 6x SG995 (MG995-class standard servo, 180 deg, 500 to 2500 us, 50 Hz) |
| Axes | J1 base yaw, J2 shoulder, J3 elbow, J4 wrist pitch, J5 wrist roll, J6 gripper |
| Shoulder | 2:1 printed spur gear (module 1.5, 15/30 teeth). Doubles torque, halves range to 90 deg |
| Base bearing | 6807-2RS (35x47x7) thin-section bearing carries the turret |
| Shoulder axle | M8 bolt, 2x 608ZZ in the upper-arm hub |
| Controller | Custom PCB, ESP32-S3-WROOM-1-N16R8 module (not a dev board), assembled by JLCPCB |
| PC link | Native USB (USB-C, CDC serial) + UART0 header (3.3 V) for Raspberry Pi etc. |
| Wireless | Wi-Fi AP "StabluArm-XXXX" (last 4 hex of MAC) + optional station mode, web UI at http://192.168.4.1 and http://stabluarm.local |
| Power | 6.0 V 5 A DC adapter (input range 5.0 to 7.2 V). Logic 3.3 V from LDO. Servo rail switched by firmware |
| Print | PLA, 0.4 mm nozzle, 0.2 mm layers, bed >= 220x220. White body, orange accents |

## 2. Kinematics [mech owns the numbers; firmware reads them from `firmware/src/arm_config.h`]

Frame: origin on the table at the J1 axis. +X forward, +Y left, +Z up. Units mm and degrees.

| Symbol | Value (v0.2, from CAD) | Meaning |
|---|---|---|
| H0 | 110 | J2 axis height above table |
| L2 | 100 | J2 axis to J3 axis |
| L3 | 100 | J3 axis to J4 axis |
| L4 | 116.6 | J4 axis to TCP (centre of the finger pads), along the J5 roll axis. = 67.1 (J4 to J5 horn face) + 16.5 (to finger pivots) + 33.0 (to pad centre) |

All pitch axes (J2, J3, J4) are parallel and lie in one vertical plane through the J1 axis (no side offsets), so IK is:
yaw from atan2(y, x), then a planar 3-link problem (L2, L3, L4) with a chosen tool pitch.

Joint angle conventions (the "joint space" every API uses):

| Joint | Range | Zero | Positive |
|---|---|---|---|
| q1 yaw | -90 .. +90 | arm points +X | counter-clockwise seen from above (towards +Y) |
| q2 shoulder | +10 .. +100 | upper arm horizontal, forward | arm lifts up |
| q3 elbow | -150 .. +30 | forearm in line with upper arm | forearm lifts up (relative to upper arm) |
| q4 wrist pitch | -110 .. +70 | gripper in line with forearm | tip lifts up |
| q5 wrist roll | -90 .. +90 | fingers open in the vertical plane | counter-clockwise looking from the gripper to the tip |
| grip | 0 .. 100 % | 0 = closed | open |

Tool pitch (absolute, from horizontal) = q2 + q3 + q4. Gripper straight down = -90.

Servo mapping (per joint, stored in NVS, editable from web UI and serial):
`servo_deg = 90 + dir * ratio * (q - q_center) + trim`, then `pulse_us = 500 + servo_deg / 180 * 2000`.

| Joint | ratio | q_center (servo at 90) | dir (nominal) |
|---|---|---|---|
| J1 | 1 | 0 | +1 |
| J2 | 2 | 55 | +1 |
| J3 | 1 | -60 | +1 |
| J4 | 1 | -20 | +1 |
| J5 | 1 | 0 | +1 |
| J6 | 0.38 (deg per %) | 50 % -> servo 90 deg; grip 0..100 % -> servo 71..109 deg = finger opening 0..38 deg (calibrate: 0 % = pad tips touching). A 25 mm cube is held with the pads flat at 43 % | +1 |

Named poses: `HOME` = q(0, 90, -90, -90, 0, grip 50) (upper arm up, forearm forward, gripper down).
`PARK` = q(0, 100, -150, 60, 0, grip 0) (folded, for transport and power-off).

Payload rating (from `docs/engineering/`): see that report. Design cube: 25 mm PLA cube.

### 2.1 Work zone, limits and the torque model [mech owns, firmware and software enforce]

- TCP lowest height `Z_MIN_TCP` = 10 mm (pad tips are 10 mm below the TCP when the tool points down; a 25 mm cube on the table has its centre at z = 12.5).
- Base keep-out: when the TCP horizontal radius r < 120 mm, the TCP must be at z >= 80 mm (the gripper would hit the 150 x 150 x 57.5 base and the turret).
- Work zone (what lessons and the workspace board use): r = 120 to 190 mm, z = 12.5 to 80 mm, tool pointing down, yaw -90 to +90.
  The outer top corner is cut off by the J4 range: with the tool down the TCP reaches z 80 out to r 179, z 60 out to r 188,
  z 40 out to r 194 and table height (z 12.5) out to r 198 (no payload beyond about 195). Higher up: z 100 out to r 162,
  z 120 out to r 132; the highest gripper-down point is z 127.
- Torque limit (refuse the move, `err torque`): static gravity torque with the lumped model below must stay under
  J2 0.678 N.m (joint side, after the 2:1 gear), J3 0.377 N.m, J4 0.377 N.m. These are 50 % of stall (0.98 N.m) divided by 1.3 (dynamic allowance),
  times 2 x 0.9 gear efficiency for J2. Include the payload the user declared (`LOAD g`, default 0).
- Lumped masses (from CAD and part masses), each at a point in its link frame (x along the link from its proximal joint, z up in the arm plane):

| Link | Mass (g) | CoG x (mm) | CoG z (mm) | Contents |
|---|---|---|---|---|
| U upper arm (from J2) | 101.7 | 36.3 | 1.9 | 2 printed plates, spacer, 2x 608, J3 horn, J3 cap, screws, leads |
| F forearm (from J3) | 188.2 | 50.0 | -0.4 | tray, cover, J3 and J4 servos, axis clips, lead grommet, screws, leads |
| W wrist (from J4) | 93.7 | 32.6 | 8.0 | bracket, J5 servo, J4 horn, 623, J4 cap |
| G gripper + fingers (from J4, along the tool) | 90.2 | 82.7 | -0.1 | gripper base, J6 servo, fingers, J6 cap, J5/J6 horns |
| Payload | user | 116.6 | 0.0 | at the TCP |

Rated payload (tool down, anywhere in the work zone): **15 g** (2 kit cubes; the gripper holds 1 at a time). Larger loads are fine closer in
(table height): about 292 g at r = 100 mm, 242 g at 120 mm, 121 g at 150 mm, 64 g at 170 mm, 41 g at 180 mm, 30 g at 185 mm, 19 g at 190 mm.
Beyond about 195 mm at table height the arm can carry itself but not a load. Stretched straight out (q2 10, q3 -10, q4 0) the empty arm
needs 0.771 N.m at J2 (0.777 N.m if exactly flat), over the 0.678 N.m budget, so the firmware never allows the fully stretched pose.

## 3. Controller PCB [pcb owns]

Board name **SAM-6 Controller**, rev 1.0. Fab and assembly: JLCPCB (every SMD part has an LCSC number, prefer Basic parts).

Mechanical interface (fixed, the base is designed around it):
- Outline 96 x 46 mm rectangle, corner radius 3 mm, 1.6 mm FR4. Rev 1.0: 4 copper layers, black solder mask, white silkscreen.
- 4x M3 mounting holes (3.2 mm, plated or not), centres at (+-44, +-19) from the board centre. Keep-out 6.5 mm diameter around each.
- One long edge is the **I/O edge** (faces the back wall of the base, 0.5 mm from its inner face). Parts flush with that edge,
  in this order from left to right looking at the I/O edge from outside: DC barrel jack, 2-pole 5 mm push-in terminal (same VIN, release buttons on its entry face),
  USB-C, RESET, BOOT, USER (side-actuated tact switches if available at JLCPCB, else top-actuated near the edge), RGB status LED
  at the edge. The base fits an opening, a button cap or a light pipe to each of them, so moving any of them moves the base too.
- The opposite long edge is the **servo edge**: 6 servo channels as a 3x6 grid of 2.54 mm male pins (rows GND, V+, SIG; columns S1..S6),
  labelled on silkscreen, plus the other headers below.
- Top side max height 15 mm (servo pins and plugs excepted). Bottom side: no parts.
- Antenna of the module at a short edge, overhanging nothing, copper keep-out per Espressif.

Power:
- VIN 5.0 to 7.2 V from barrel jack (rated >= 5 A) or push-in terminal, reverse-polarity protected (P-MOSFET, not a diode).
- Servo rail `VSERVO` = VIN through a firmware-controlled high-side P-MOSFET (OFF at reset, soft turn-on), >= 6 A continuous,
  >= 1000 uF bulk + 100 nF per header group, TVS on VIN.
- Hardware lock-out: servo rail stays OFF if the E-STOP loop is open or VIN > ~7.6 V, whatever the firmware does (rev 1.0 trips at 7.69 V, re-arms at 7.48 V).
- INA219 (I2C 0x40) with 10 mOhm shunt measures servo rail current and voltage.
- 3V3: AMS1117-3.3 (or better LDO) fed by VIN and USB VBUS through Schottky diodes (board runs from USB alone, servos off).
  Rev 1.0 uses LDL1117S33R: from USB the LDO input is about 4.6 V, too little headroom for the AMS1117.
- USB-C: 5.1 k CC pull-downs, ESD protection on D+/D- and VBUS.

ESP32-S3 pin map (firmware depends on it, do not change without updating this table):

| GPIO | Net | Notes |
|---|---|---|
| 0 | BOOT | button to GND, also readable as button B |
| 1, 2, 4, 5, 6, 7 | A1..A6 | ANALOG header (ADC1), for potentiometers / master arm |
| 8 | I2C_SDA | Qwiic (JST-SH 4p) + INA219, 4.7 k pull-ups |
| 9 | I2C_SCL | |
| 10 | SERVO_EN | high = servo rail ON (100 k pull-down, through E-STOP loop) |
| 11 | S1 | J1 base |
| 12 | S2 | J2 shoulder |
| 13 | S3 | J3 elbow |
| 14 | S4 | J4 wrist pitch |
| 15 | S5 | J5 wrist roll |
| 16 | S6 | J6 gripper |
| 17, 18, 42, 47, 48 | IO17, IO18, IO42, IO47, IO48 | EXP header (ultrasonic, IR, limit switch...) |
| 19, 20 | USB D-, D+ | native USB |
| 21 | LED_USER | blue LED, active high |
| 38 | RGB | WS2812B data |
| 39 | BUZZER | passive buzzer through transistor |
| 40 | BTN_USER | button to GND (button A) |
| 41 | ESTOP_SENSE | reads the E-STOP loop (high = loop closed = OK) |
| 43, 44 | U0TXD, U0RXD | UART header (4p: GND, 3V3, TX, RX) |
| EN | RESET | button + RC |

Servo signals: 3.3 V logic through 220 ohm series resistors.

Headers: SERVO 3x6, ANALOG (A1..A6 + 3V3 + GND), EXP (5 IO + 3V3 + GND), UART 4p, Qwiic 4p (JST-SH), E-STOP 2p (jumper fitted when no button).

## 4. Firmware [firmware owns]

PlatformIO, Arduino framework, ESP32-S3 (N16R8). Folder `firmware/`. Must compile with `pio run`.

- Servo power OFF at boot. `ON` attaches all servos at their stored last pose, then enables the rail.
- Motion: synchronised joint moves (all joints arrive together), trapezoidal or S-curve speed profile, speed % global override.
- Cartesian moves through IK (yaw + planar 3-link), reachability and joint-limit check before moving.
- Safety: E-STOP from web, serial (`STOP`), button A (GPIO40) and the hardware loop. VIN window 4.8 to 7.4 V before `ON`.
  Overcurrent (> 4.5 A for 300 ms) stops and powers servos off. While on: VIN < 4.0 V for 500 ms (`vin_lost`) or
  VIN > 7.6 V for 200 ms (`vin_high`) is a fault. Stream watchdog: `STREAM` mode stops if no setpoint for 500 ms.
- Calibration per joint (trim, dir, limits) in NVS, editable over serial and web.
- Teach and replay: record poses, store up to 20 programs of 100 steps in LittleFS, play from web or serial.
- Wi-Fi AP + station, mDNS `stabluarm.local`, web UI from LittleFS, WebSocket for live control and telemetry at 20 Hz.

## 5. Serial protocol [firmware owns, PC software and curriculum use it]

USB CDC (any baud) and UART0 (115200 8N1). One command per line, case-insensitive, `\n` terminated.
Every command answers exactly one final line: `ok` or `err <reason>`. Data lines come before it.
`#` starts a comment. Numbers in degrees, mm, ms.

| Command | Meaning | Example |
|---|---|---|
| `HELP` | list commands | |
| `INFO` | firmware version, board, Wi-Fi SSID/IP | `info fw=0.2.0 board=SAM-6 ip=192.168.4.1` |
| `ON` / `OFF` | servo power on / off | |
| `STOP` | emergency stop (servo power off, clears queue) | |
| `HOME` / `PARK` | named poses | |
| `J q1 q2 q3 q4 q5 [G grip] [T ms]` | move all joints (use `*` to keep one) | `J 30 60 -90 -60 0 G 80 T 1500` |
| `J<n> q [T ms]` | move one joint | `J1 -45` |
| `X x y z [P pitch] [R roll] [T ms]` | move TCP in mm (pitch default -90) | `X 150 0 40 P -90` |
| `G grip [T ms]` | gripper 0..100 % | `G 0` |
| `SPEED pct` | global speed override 10..100 | |
| `WAIT` | block until motion done, then `ok` | |
| `POS?` | `pos q=.. .. .. .. .. g=.. xyz=.. .. .. p=.. r=..` | |
| `STATUS?` | `status on=1 moving=0 vin=6.02 i=0.85 estop=0 err=none` | |
| `STREAM hz` / `STREAM 0` | stream `pos` lines at hz (max 50) | |
| `SJ q1 q2 q3 q4 q5 grip` | streaming setpoint, no planning (PC control loops), watchdog 500 ms | |
| `CAL <n> trim\|dir\|min\|max value` / `CAL SAVE` / `CAL?` | calibration | `CAL 2 trim -3` |
| `SERVO <n> us` | raw pulse for centring (only when not calibrated) | `SERVO 3 1500` |
| `REC` / `REC STOP` / `PLAY name [loops]` / `PROG?` | teach and replay | |
| `BEEP f ms`, `LED r g b` | buzzer and RGB, for the first lessons | |
| `MODE JSON` / `MODE TEXT` | data lines as JSON objects instead of text | |
| `LOAD g` | declare the payload in grams for the torque check (0 to 300, default 0) | `LOAD 25` |
| `SENSE?` | one line with all lesson sensors: `sense a=<A1..A6 raw 0..4095> rgbc=<r g b c or -> dist=<mm or ->`. Colour: TCS34725 on Qwiic (I2C 0x29), read if present. Distance: 3.3 V ultrasonic module (HC-SR04P or RCWL-1601 type, powered from the EXP header 3V3), TRIG on IO17, ECHO on IO18, 30 ms timeout, `-` if no echo. A classic 5 V HC-SR04 is not supported on EXP | `sense a=2048 0 0 0 0 4095 rgbc=812 344 301 1490 dist=87` |

## 6. PC software [software owns]

Python 3.9+ package `stabluarm` in `software/python/` (pyserial). Same API drives the real arm or a simulator:
`Arm(port)`, `ArmSim()`, `.on() .off() .home() .move_joints() .move_xyz() .grip() .pos() .status() .wait()`, `.stream_joints()`.
Plus: `stabluarm.kinematics` (FK/IK, the same maths as firmware), a Tk GUI, examples from blink to colour sorting with a webcam.
`Arm.sense()` returns `{"a": [6 ints], "rgbc": (r, g, b, c) or None, "dist": mm or None}` from `SENSE?`. `Arm.load(g)` sends `LOAD`.

## 7. Payload, test objects and the workspace board

Design cube: 25 mm PLA cube, 15 % infill, 2 walls, about 6 g (solid would be 19 g). Kit includes 6 colours.
Rated payload is set by the engineering report (`docs/engineering/`), not by marketing: **15 g anywhere in the work zone**.

Workspace board (part of the kit, laser cut, `hardware/board/`): 420 x 297 mm (A3), 6 mm plywood or MDF. The base is screwed to it with
4x M3 x 20 through the base corners (centres at +-60, +-60 from the J1 axis). The board carries engraved pick and place zones on the
work-zone ring and a 10 mm grid. Without the board the arm can tip when it reaches sideways with a load (CoG 4.0 mm inside the edge):
lessons always use the board.
