"""Write docs/expo/EXPO.md from docs/expo/EXPO.template.md, build/expo/expo_report.json (hardware/mech/expo.py) and the
firmware numbers.

python docs/expo/fill_expo.py [--fw-log LOG]

--fw-log: a log of `pio run -e sam6_expo` (in firmware) followed by `python -m pytest` (in software/python). Its numbers
are saved to build/expo/firmware.json. Without --fw-log, the last saved numbers are used.
Every placeholder of the template is an upper-case name with an underscore, or one of the short names in `val` below.
The script prints the names it did not use and the ones left in the guide: both lists should be empty.
"""
import argparse, json, re, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
ap.add_argument("--template", type=Path, default=ROOT / "docs/expo/EXPO.template.md")
ap.add_argument("--report", type=Path, default=ROOT / "build/expo/expo_report.json")
ap.add_argument("--fw-log", type=Path, help="pio + pytest log; its numbers replace build/expo/firmware.json")
ap.add_argument("--fw-json", type=Path, default=ROOT / "build/expo/firmware.json")
ap.add_argument("--out", type=Path, default=ROOT / "docs/expo/EXPO.md")
a = ap.parse_args()

doc = a.template.read_text(encoding="utf-8")
r = json.loads(a.report.read_text(encoding="utf-8"))
c, nb, pr, cl = r["cables"], r["numbers"], r["print"], r["clearances_mm"]
fits, jb, pin, idl = nb["fits_mm"], nb["j1_bearing"], nb["shoulder_pin"], nb["idler"]
ss, bs = nb["studio_screws"], nb["base_screws"]
g = lambda x: f"{x:g}"


def names(xs):
    """J1 and J2 / J3 to J6 (a run of 3 or more) / J1, J3 and J5."""
    xs = list(xs)
    n = [int(x[1:]) for x in xs] if all(re.fullmatch(r"J\d", x) for x in xs) else []
    if len(xs) > 2 and n == list(range(n[0], n[0] + len(n))):
        return f"{xs[0]} to {xs[-1]}"
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


# firmware: the sam6_expo build and the Python tests
WHY = {"test_link_masses_match_statics_json": "The nominal gripper mass in `firmware/src/arm_config.h` lags "
       "`docs/engineering/statics.json` while the nominal work updates it. It does not touch the exhibition build"}


def parse_fw(path):
    log = path.read_text(encoding="utf-8", errors="replace")
    sec = re.search(r"Processing sam6_expo.*?(?=Processing |\Z)", log, re.S)   # a log of several environments
    part = sec.group(0) if sec else log
    ram = re.search(r"RAM:.*?(\d+\.\d)% \(used (\d+) bytes", part)
    fl = re.search(r"Flash:.*?(\d+\.\d)% \(used (\d+) bytes", part)
    passed, failed = re.search(r"(\d+) passed", log), re.search(r"(\d+) failed", log)
    if not (re.search(r"^sam6_expo\s+SUCCESS", log, re.M) and ram and fl and passed):
        raise SystemExit(f"{path}: needs a successful sam6_expo build (RAM and Flash lines) and a pytest summary")
    return dict(at=time.strftime("%Y-%m-%d %H:%M", time.localtime(path.stat().st_mtime)),
                ram_bytes=int(ram.group(2)), ram_pct=ram.group(1), flash_bytes=int(fl.group(2)), flash_pct=fl.group(1),
                tests_passed=int(passed.group(1)), tests_failed=int(failed.group(1)) if failed else 0,
                failed=re.findall(r"FAILED \S+::(\w+)", log))


if a.fw_log:
    fw = parse_fw(a.fw_log)
    a.fw_json.write_text(json.dumps(fw, indent=1), encoding="utf-8")
    print("firmware numbers saved:", a.fw_json)
else:
    fw = json.loads(a.fw_json.read_text(encoding="utf-8"))
if fw["tests_failed"]:
    tests_line = (f"{fw['tests_passed']} passed, {fw['tests_failed']} failed: " + ", ".join(f"`{n}`" for n in fw["failed"]) + ". "
                  + " ".join(WHY[n] + "." for n in fw["failed"] if n in WHY)).strip()
else:
    tests_line = f"all {fw['tests_passed']} pass."

# cable plan
per = c["per_servo"]
ext = c.get("extension") or {}
if not c.get("extension_leads") or "error" in ext:
    raise SystemExit("the template describes J3 to J6 with bought extension leads (expo.EXT_SERVOS); the report has "
                     f"{c.get('extension_leads', 0)} ({ext.get('error', 'no extension plan')}): rewrite section 7 for that plan first")
kmin = lambda pre: min(v for k, v in cl.items() if k.startswith(pre))
SHOW = {"board tie": "anchor tie"}                       # the nominal's board tie: the anchor under the base top
lm = lambda n: (lambda s: s if re.search(r"tie \d$", s) else "the " + s)(SHOW.get(n, n))
plugged = lambda j: j["kind"] in ("plugged", "servo plug", "extension plug")
in_base = lambda j: j["past_route_end_at_home"]
pose = lambda p: f"`{p}`" if p != "home" else "home"


SPAN = {("upper arm channel entry", "lid grommet"): "in the J2 service loop"}   # the stretch between 2 landmarks, by name


def joint_text(j):
    kind = {"servo plug": "servo plug", "servo splice": "splice", "plugged": "plugged", "soldered": "soldered",
            "extension plug": "extension plug"}[j["kind"]]
    a_, b_ = (j[k][0] if j[k] else None for k in ("home_servo_side", "home_base_side"))
    if in_base(j):
        where = "in the base"
    elif a_ and b_:
        where = SPAN.get((a_, b_), f"between {lm(a_)} and {lm(b_)}")
    else:
        where = ""
    if not j["closest"]:
        close = ""
    elif in_base(j) and j["closest"][0] == "board tie":            # held: the same at every pose
        close = f", {j['closest'][1]} past the anchor tie"
    else:
        close = f", {j['closest'][1]} from {lm(j['closest'][0])} at worst"
    bend = f", turns {j['bend_deg']}° at most" if plugged(j) and not in_base(j) else ""
    return f"{j['from_servo_mm']}: {kind}, {where}{close}{bend}"


rows = ["| Servo | Servo end | Signal chain (mm) | + and - chains (mm, each) | Joints (mm from the servo) |", "|---|---|---|---|---|"]
for s, v in per.items():
    pl = v["plan"]
    if pl["servo_end"] == "plugged":
        end = f"plug at {pl['plug_or_splice_from_servo_mm']}" + (f", {pl['fold_mm']} folded by the servo" if pl["fold_mm"] else "")
    elif pl["servo_end"] == "extension":
        end = (f"cut at {pl['plug_or_splice_from_servo_mm']} ({pl['cut_lead_mm']} off, with the plug), spliced to an extension "
               f"at forearm x {g(pl['forearm_x_mm'])}")
    else:
        end = f"cut at {pl['plug_or_splice_from_servo_mm']} ({pl['cut_lead_mm']} off, with the plug), spliced"
    chain = lambda k: " + ".join(g(x) for x in pl[k]["jumpers_mm"])
    rows.append(f"| {s} | {end} | {chain('signal')} | {chain('power')} | " + "<br>".join(joint_text(j) for j in pl["joints"]["joints"]) + " |")
expo_table = "\n".join(rows)

n_long = sum(1 for v in per.values() for k in ("signal", "power") if len(v["plan"][k]["jumpers_mm"]) > 1)
chain_note = "Here each chain is a single M-F jumper." if not n_long else f"{n_long} of them are 2 or 3 jumpers long."
sp = [(v["plan"][k]["spare_mm"], s, name) for s, v in per.items() for k, name in (("signal", "signal"), ("power", "+ and -"))]
min_spare = min(x[0] for x in sp)
spare_note = "the least: " + ", ".join(f"{s} {name}" for x, s, name in sp if x == min_spare)

# splices per servo: "3 each for J3 and J4, 6 each for J5 and J6"
by_n = {}
for s, v in per.items():
    if v["plan"]["solder_splices"]:
        by_n.setdefault(v["plan"]["solder_splices"], []).append(s)
splice_counts = ", ".join(f"{n} {'each ' if len(ss_) > 1 else ''}for {names(ss_)}" for n, ss_ in by_n.items()) or "none"
spliced = [s for ss_ in by_n.values() for s in ss_]

# the plan in words: where the plugged joints are, and the splices that reach a clip or grommet
all_base = [s for s, v in per.items() if all(in_base(j) for j in v["plan"]["joints"]["joints"])]
rest = [s for s in per if s not in all_base]
arm_plugs = [(s, j) for s in rest for j in per[s]["plan"]["joints"]["joints"] if plugged(j) and not in_base(j)]
summary = []
if all_base:
    summary.append(f"{names(all_base)} plug{'s' if len(all_base) == 1 else ''} in the base.")
if rest and not arm_plugs:
    summary.append(f"From {names(rest)}, every joint in the arm is soldered and every plugged joint is in the base, past the anchor tie.")
elif arm_plugs:
    summary.append("Plugged in the arm, clear of every clip, grommet and tie: "
                   + "; ".join(f"{s} at {j['from_servo_mm']} mm ({j['closest'][1]} mm from {lm(j['closest'][0])}, "
                               f"turns {j['bend_deg']}° at most)" for s, j in arm_plugs) + ".")
bad_plugs = [(s, j) for s, v in per.items() for j in v["plan"]["joints"]["joints"] if plugged(j) and j["flagged"]]
if bad_plugs:
    summary.append("No clear place was found for: " + "; ".join(f"{s} at {j['from_servo_mm']} mm" for s, j in bad_plugs)
                   + ". Solder it instead, or re-plan with your measured lengths.")
near = [(s, j) for s, v in per.items() for j in v["plan"]["joints"]["joints"] if not plugged(j) and j["flagged"]]
CLIP_D = {"J3 axis clip": c["clip_bundle_max_d_mm"]["J3_axis_clip"], "J4 axis clip": c["clip_bundle_max_d_mm"]["J4_axis_clip"]}


def near_text(s, j):
    n, d, p_ = j["closest"]                                           # landmark, mm, pose
    at = f"reaches {lm(n)}" if d == 0 else f"comes {d} mm from {lm(n)}"
    keep = f", so the bundle still passes it ({g(CLIP_D[n])} mm across at most)" if n in CLIP_D else ", so it slides through"
    return f"{s}'s splice at {j['from_servo_mm']} mm {at} at {pose(p_)}. Keep it thin and taped flat{keep}."


if near:
    summary.append(f"{len(near)} splice{'s' if len(near) > 1 else ''} come{'' if len(near) > 1 else 's'} within "
                   f"{g(c['splice_gap_mm'])} mm of a clip or grommet. " + " ".join(near_text(s, j) for s, j in near))
arm_splices = [(s, j) for s, v in per.items() for j in v["plan"]["joints"]["joints"] if not plugged(j) and not in_base(j)]
flex = [(s, j) for s, j in arm_splices if j["bend_deg"] > c["bend_max_deg"]]
if flex:
    turn = (f"{min(j['bend_deg'] for _, j in flex)}° to {max(j['bend_deg'] for _, j in flex)}°" if len(flex) > 1
            else f"{flex[0][1]['bend_deg']}°")
    if len(flex) == len(arm_splices):
        summary.append(f"Every splice in the arm flexes as the arm moves: the cable turns {turn} across them at some pose.")
    else:
        summary.append(f"{len(flex)} of the {len(arm_splices)} splice places in the arm flex as the arm moves (the cable turns "
                       f"{turn} across them): " + "; ".join(f"{s} at {j['from_servo_mm']} mm" for s, j in flex) + ".")
elif arm_splices:
    tmax = max(j["bend_deg"] for _, j in arm_splices)
    how = "does not turn across them" if tmax == 0 else f"turns at most {tmax}° across them"
    summary.append(f"None of the {len(arm_splices)} splices in the arm bends as the arm moves: the cable {how} at any of the "
                   f"{c['poses']} poses.")
past = [j["closest"][1] for v in per.values() for j in v["plan"]["joints"]["joints"]
        if j["kind"] == "extension plug" and j["closest"] and j["closest"][0] == "board tie"]
if past:
    summary.append(f"At home, each extension reaches {min(past)} to {max(past)} mm past the anchor tie, so its plug lies in the "
                   "base with spare to coil.")
plan_summary = " ".join(summary)
if c.get("splice_rank", ["count", "near"]) != ["count", "near"]:
    print("warning: the plan ranks splices by", c["splice_rank"], "but section 7 of the template describes count, then near")

folds = [s for s, v in per.items() if v["plan"]["fold_mm"]]
fold_line = (f"- Fold ({names(folds)}): fold the extra lead flat into a Z next to the servo and tape it to the lead." if folds else "")

prow = ["| Part | Qty | Filament (g) | Print |", "|---|---|---|---|"]
for p in pr["parts"]:
    if p["new"] or p["changed"]:
        prow.append(f"| `{p['part']}` ({'new' if p['new'] else 'changed'}) | {p['qty']} | {g(p['filament_g'])} | {p['print']} |")
print_table = "\n".join(prow)

sku = {100: "CPCNW017", 200: "CPCNW008", 300: "CPCNW002"}
jrows = []
for k, n in c["jumpers"].items():
    L = int(float(k.split()[1]))
    jrows.append(f"| {n} | M-F jumpers {L // 10} cm | {sku[L]} | servo chains (section 7) |")

crow = [("Turret keeper to base shell, J1 -90 to +90", kmin("keeper_to_base_shell")),
        ("Keeper screws to base shell, J1 -90 to +90", kmin("keeper_screws_to_base_shell")),
        ("Turret keeper to J1 servo", kmin("keeper_to_servo_j1")),
        ("Keeper screws to J1 servo", kmin("keeper_screws_to_servo_j1")),
        ("J3 axis clip to idler bushing", cl["axis_clip_j3_to_idler_bushing"]),
        ("J4 axis clip to idler bushing", cl["axis_clip_j4_to_idler_bushing_2"]),
        ("Shield to J1 servo", cl["shield_to_servo_j1"]), ("Shield to base shell", cl["shield_to_base_shell"]),
        ("DevKit to `j2_cover`", cl["devkit_to_j2_cover"]), ("DevKit to J1 servo", cl["devkit_to_servo_j1"]),
        ("DC connector to DevKit", cl["dc_adapter_to_devkit"]), ("KCD1 to shield", cl["kcd1_to_shield"]),
        ("KCD1 to deck", cl["kcd1_to_base_plate"]), ("`j2_cover` to deck", cl["j2_cover_to_base_plate"]),
        ("DevKit to base shell", cl["devkit_to_base_shell"])]
clear_rows = "\n  ".join(f"| {x} | {g(y)} |" for x, y in crow)

# interference over every checked pose. Exhibition = new or changed parts, the electronics and the changed screw groups
clashes = r["clashes"]
NP = len(clashes)
expo_names = r["new_parts"] + r["changed_parts"] + ["devkit", "shield", "dc_adapter", "kcd1", "screws_base", "screws_turret"]
is_expo = lambda n: any(n == x or re.fullmatch(rf"{re.escape(x)}_\d+", n) for x in expo_names)
pairs, designed = {}, set()
for pid, v in clashes.items():
    for h in v["clashes"]:
        w = pairs.setdefault((h["a"], h["b"]), dict(mm3=0.0, poses=[]))
        w["mm3"] = max(w["mm3"], h["mm3"])
        w["poses"].append(pid)
    designed |= {tuple(sorted((h["a"], h["b"]))) for h in v["designed_contacts"]}


def where(ps):
    if len(ps) == NP:
        return "at every pose"
    if len(ps) <= 2:
        return "at " + " and ".join(f"`{x}`" for x in ps)
    return f"at {len(ps)} of {NP} poses"


pair_text = lambda k, w: f"`{k[0]}` and `{k[1]}`, up to {g(w['mm3'])} mm³ {where(w['poses'])}"
nom = [(k, w) for k, w in pairs.items() if not (is_expo(k[0]) or is_expo(k[1]))]
exp = [(k, w) for k, w in pairs.items() if is_expo(k[0]) or is_expo(k[1])]
if not pairs:
    expo_clash_line = "no overlap between any 2 parts."
elif not exp:
    expo_clash_line = "none between the exhibition's new or changed parts, the electronics or their screws and anything else."
else:
    expo_clash_line = "overlaps with exhibition parts: " + "; ".join(pair_text(k, w) for k, w in exp) + "."
nominal_clash_line = ("- Overlaps that come from the nominal parts, seen in this check: " + "; ".join(pair_text(k, w) for k, w in nom)
                      + ". They are not exhibition parts. They are passed on to the nominal work.") if nom else ""
print("clashes: exhibition", len(exp), "nominal", len(nom))
valid = r["validity"]
nvalid = sum(1 for v in valid.values() if (v.get("valid", True) if isinstance(v, dict) else bool(v)))

# the extension leads of J3 to J6: where their splices may sit and where they do
join = lambda xs: xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
fx_list = lambda d: f"forearm x {join([g(v) for v in d.values()])} mm for {names(list(d))}"
ext_fx = fx_list(ext["forearm_x_mm"])
ext_fx += (", the nominal's places" if ext["forearm_x_mm"] == ext["nominal_forearm_x_mm"]
           else f" (the nominal: {fx_list(ext['nominal_forearm_x_mm'])})")
win = lambda rs: " and ".join(f"{g(a)} to {g(b)}" if a != b else g(a) for a, b in rs)
still_windows = join([f"{win(rs)} for {k}" if rs else f"nowhere for {k}" for k, rs in ext["still_forearm_x_mm"].items()])

built = f"built {r['built']}"
if r.get("cables_built", r["built"]) != r["built"]:
    built += f", cable plan {r['cables_built']}"
    if r.get("cables_parts_py_mtime", r["parts_py_mtime"]) != r["parts_py_mtime"]:
        built += f" on `parts.py` of {r['cables_parts_py_mtime']}"

val = dict(
    BUILT_AT=built, PARTS_AT=r["parts_py_mtime"],
    IDLER_CUT=g(ss["idler"]["studio_cut_length_mm"]), IDLER_PROUD=g(ss["idler"]["head_proud_mm"]),
    IDLER_ENG=g(ss["idler"]["engagement_mm"]), IDLER_TIP=g(ss["idler"]["tip_to_servo_case_mm"]),
    CS_DK=g(ss["idler"]["cs_head_dk_mm_assumed"]), SIDE_ENG=g(ss["side_plate"]["studio_engagement_mm"]),
    SIDE_NOM=g(ss["side_plate"]["nominal_engagement_mm"]),
    M3X10_ENG=g(idl["screws"]["M3x10"]["engagement_mm"]), M3X10_TIP=g(idl["screws"]["M3x10"]["tip_to_servo_case_mm"]),
    PRINT_TABLE=print_table,
    PRINT_TOTALS=f"{pr['total_filament_g']} g of PLA for the whole arm, {pr['new_or_changed_filament_g']} g of it new or changed, "
                 f"about {g(pr['print_hours_at_8_mm3_s'])} h at 8 mm³/s ({pr['assumptions']})",
    RING_RIBS=g(fits["ring_ribs_in_6807_seat"]), HUB_IN_RING=g(fits["hub_tube_in_ring_bore"]), KEEPER_TRAVEL=g(fits["keeper_preload_travel"]),
    FW_PRELOAD=g(jb["cases"]["firmware_limit"]["preload_N"]), FW_GREASED=g(jb["cases"]["firmware_limit"]["friction_greased_Nm"]),
    FW_DRY=g(jb["cases"]["firmware_limit"]["friction_dry_Nm"]), GREASED_MU=g(jb["mu"]["greased"]), DRY_MU=g(jb["mu"]["dry"]),
    SERVO_USE=g(jb["servo_use_Nm"]), SERVO_STALL=g(jb["servo_stall_Nm"]),
    SB_RIBS=g(fits["shoulder_bushing_ribs_in_608_seat"]), PIN_IN_BUSHING=g(fits["pin_in_shoulder_bushing"]),
    PIN_IN_CHEEK=g(fits["pin_in_cheek_bore"]), AXIAL_PLAY=g(fits["shoulder_axial_play_total"]),
    IB_RECESS=g(idl["bushing_recess_mm"]), SLEEVE=g(fits["sleeve_in_idler_bushing"]),
    BOARD_TIP=g(bs["on_board"]["tip_z_mm"]), BOARD_MARGIN=g(bs["on_board"]["tip_to_pilot_end_mm"]),
    POSES=str(c["poses"]), JOINT_LEN=g(2 * c["joint_half_mm"]), JOINT_GAP=g(c["joint_gap_mm"]), BEND_MAX=g(c["bend_max_deg"]),
    SPLICE_GAP=g(c["splice_gap_mm"]), LEAD=g(c["lead_mm_assumed"]), CUT=g(c["cut_mm"]), SPLICE=g(c["splice_mm"]),
    EXT_COUNT=str(c["extension_leads"]), EXT_LEN=g(ext["length_mm"]), EXT_SERVOS=names(ext["servos"]), EXT_FX=ext_fx,
    STILL_TURN=g(ext["still_turn_deg"]), STILL_SWING=g(ext["still_swing_deg"]), STAGGER=g(ext["stagger_mm"]),
    NOMINAL_FX=fx_list(ext["nominal_forearm_x_mm"]), STILL_WINDOWS=still_windows, CHAIN_NOTE=chain_note,
    TO_DEVKIT=str(c["junction_to_devkit_pins_mm"]), TO_SHIELD=str(c["junction_to_shield_pins_mm"]),
    EXPO_TABLE=expo_table, JUMPER_TOTAL=str(sum(c["jumpers"].values())), SPLICES=str(c["solder_splices"]),
    SPLICE_COUNTS=splice_counts, SPLICED_SERVOS=names(spliced) if spliced else "none", PLAN_SUMMARY=plan_summary,
    PLUGGED_WHERE="in the base only" if not arm_plugs else "in the base, and the arm joints above",
    SPARE_NOTE=spare_note, MIN_SPARE=str(min_spare), CLIP_J3=g(c["clip_bundle_max_d_mm"]["J3_axis_clip"]), CLIP_J4=g(c["clip_bundle_max_d_mm"]["J4_axis_clip"]),
    VALID_COUNT=(f"all {nvalid}" if nvalid == len(valid) else f"{nvalid} of {len(valid)}"), DESIGNED_COUNT=str(len(designed)), CLEARANCE_ROWS=clear_rows,
    POSES_CHECKED=str(NP), EXPO_CLASH_LINE=expo_clash_line,
    FW_RAM=f"{fw['ram_bytes']} bytes ({fw['ram_pct']} %)", FW_FLASH=f"{fw['flash_bytes']} bytes ({fw['flash_pct']} %)",
    FW_TESTS_LINE=tests_line, FW_AT=fw["at"],
    PIN_LOAD=g(pin["load_N"]), PIN_SIGMA=g(pin["bending_MPa"]["far_edge"]), PIN_SF=g(pin["safety_factor"]["far_edge"]),
    PIN_ALLOW=g(pin["pla_layer_MPa_assumed"]), KEEPER_GAP=g(kmin("keeper_to_base_shell")),
)
# whole lines first: a placeholder alone on its line goes with its line when it is empty
doc = doc.replace("| JUMPER_ROWS", "\n".join(jrows))
for k, v in (("NOMINAL_CLASH_LINE", nominal_clash_line), ("FOLD_LINE", fold_line)):
    doc = doc.replace(k + "\n", v + "\n" if v else "")
for k in sorted(val, key=len, reverse=True):
    doc, n = re.subn(rf"\b{k}\b", lambda m, k=k: val[k], doc)
    if n == 0:
        print("unused:", k)
left = sorted(set(re.findall(r"\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b", doc)) - {"CUT_MM", "SPLICE_MM", "EXT_MM", "SAM6_EXPO"})
print("left:", left)
a.out.write_text(doc, encoding="utf-8")
print("written:", a.out)
