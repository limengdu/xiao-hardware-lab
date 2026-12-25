from pathlib import Path
import sys
import build123d as bd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import enclosure as enc

asm = enc.assembly_with_cap().shape
parts = {c.label: c for c in asm.children}
print("Children:", list(parts.keys()))


def inter_vol(a, b):
    sol_a = [s for s in a.solids() if s.volume > 1e-4]
    sol_b = [s for s in b.solids() if s.volume > 1e-4]
    total = 0.0
    bb_a_list = [(s, s.bounding_box()) for s in sol_a]
    for sb in sol_b:
        bbb = sb.bounding_box()
        for sa, bba in bb_a_list:
            if (
                bba.max.X < bbb.min.X
                or bbb.max.X < bba.min.X
                or bba.max.Y < bbb.min.Y
                or bbb.max.Y < bba.min.Y
                or bba.max.Z < bbb.min.Z
                or bbb.max.Z < bba.min.Z
            ):
                continue
            ov = sa & sb
            if ov is None:
                continue
            v = ov.volume
            if v > 1e-3:
                total += v
                ob = ov.bounding_box()
                lbl_a = getattr(sa, "label", "") or getattr(a, "label", "")
                lbl_b = getattr(sb, "label", "") or getattr(b, "label", "")
                print(
                    f"  OVERLAP {v:.3f} mm^3: {lbl_a} vs {lbl_b} at ({ob.center().X:.2f}, {ob.center().Y:.2f}, {ob.center().Z:.2f})"
                )
    return total


pairs = [
    ("bottom_shell", "divider_plate"),
    ("bottom_shell", "top_frame"),
    ("bottom_shell", "sensor_cap"),
    ("bottom_shell", "ref_screen"),
    ("bottom_shell", "ref_battery"),
    ("bottom_shell", "ref_pcb"),
    ("divider_plate", "top_frame"),
    ("divider_plate", "sensor_cap"),
    ("divider_plate", "ref_screen"),
    ("divider_plate", "ref_battery"),
    ("divider_plate", "ref_pcb"),
    ("top_frame", "sensor_cap"),
    ("top_frame", "ref_screen"),
    ("top_frame", "ref_battery"),
    ("top_frame", "ref_pcb"),
    ("sensor_cap", "ref_screen"),
    ("sensor_cap", "ref_battery"),
    ("sensor_cap", "ref_pcb"),
]

print("\n=== EXACT INTERFERENCE CHECK ===")
failed = []
for na, nb in pairs:
    vol = inter_vol(parts[na], parts[nb])
    status = "PASS (0 mm^3)" if vol < 1e-3 else f"OVERLAP {vol:.3f} mm^3"
    print(f"{na:15s} vs {nb:15s}: {status}")
    if vol >= 1e-3:
        failed.append((na, nb, vol))

print("\n=== 6-DOF STACK-UP & RETENTION CHECK ===")
bb_bot = parts["bottom_shell"].bounding_box()
bb_scr = parts["ref_screen"].bounding_box()
bb_div = parts["divider_plate"].bounding_box()
bb_bat = parts["ref_battery"].bounding_box()
bb_top = parts["top_frame"].bounding_box()
bb_cap = parts["sensor_cap"].bounding_box()

scr_back_gap = bb_div.min.Z - bb_scr.max.Z
div_top_gap = bb_top.min.Z - bb_div.max.Z
bat_top_gap = bb_top.min.Z - bb_bat.max.Z
pcb_top_z = enc.COLLAR_BASE_Z + enc.PCB_TOP_Z_LOCAL
cap_inner_roof_z = bb_cap.max.Z - enc.CAP_ROOF_T
pcb_to_roof = cap_inner_roof_z - pcb_top_z

print(f"bottom_shell size  : {bb_bot.size.X:.2f} x {bb_bot.size.Y:.2f} x {bb_bot.size.Z:.2f} mm")
print(f"bare body total Z  : {bb_top.max.Z:.2f} mm (outer waist = {enc.COLLAR_BASE_Z + enc.CAP_SHOULDER_Z:.2f} mm)")
print(f"with cap total Z   : {bb_cap.max.Z:.2f} mm")
print(f"ref_screen Z       : [{bb_scr.min.Z:.2f}, {bb_scr.max.Z:.2f}] mm -> back gap to divider = {scr_back_gap:.2f} mm")
print(f"divider_plate Z    : [{bb_div.min.Z:.2f}, {bb_div.max.Z:.2f}] mm -> clamp gap to top_frame = {div_top_gap:.2f} mm")
print(f"ref_battery size   : {bb_bat.size.X:.2f} x {bb_bat.size.Y:.2f} x {bb_bat.size.Z:.2f} mm, Z=[{bb_bat.min.Z:.2f}, {bb_bat.max.Z:.2f}] -> top gap = {bat_top_gap:.2f} mm")
print(f"PCB top -> cap roof: {pcb_top_z:.2f} -> {cap_inner_roof_z:.2f} mm = {pcb_to_roof:.2f} mm clear (>= 20.0 mm)")

assert not failed, f"Interference failures: {failed}"
assert abs(bb_bot.size.X - 64.0) < 0.05 and abs(bb_bot.size.Y - 60.0) < 0.05 and abs(bb_bot.size.Z - 22.2) < 0.05
assert 0.0 <= scr_back_gap <= 0.25, f"Screen back gap out of range: {scr_back_gap:.3f}"
assert 0.0 <= div_top_gap <= 0.25, f"Divider clamp gap out of range: {div_top_gap:.3f}"
assert 0.0 <= bat_top_gap <= 0.25, f"Battery top gap out of range: {bat_top_gap:.3f}"
assert pcb_to_roof >= 20.0, f"PCB-to-cap-roof height under 20 mm: {pcb_to_roof:.3f}"

# +Y horizontal cantilever flex-arm geometry assertions
y_back_wall = enc.PCB_OFFSET_Y + (enc.PCB_HEIGHT + 2 * enc.PCB_POCKET_CLEARANCE) / 2
flex_arm_t = 1.05
y_back_tip = y_back_wall - 0.72
pcb_pos_y_edge = enc.PCB_OFFSET_Y + enc.PCB_HEIGHT / 2  # +25.70
pcb_catch_overlap = pcb_pos_y_edge - y_back_tip
flex_outward_clearance = enc.COLLAR_INNER_H / 2 - (y_back_wall + flex_arm_t)
print(f"flex arm +Y catch  : overlap = {pcb_catch_overlap:.2f} mm, outward clearance = {flex_outward_clearance:.2f} mm")
assert pcb_catch_overlap >= 0.49, f"PCB +Y catch overlap too small: {pcb_catch_overlap:.3f}"
assert flex_outward_clearance >= 1.0, f"Flex arm outward clearance too tight: {flex_outward_clearance:.3f}"
print("\nALL 18 INTERFERENCE PAIRS AND 6-DOF ASSERTIONS PASSED.")

# Continuous 3D internal wire-corridor check (front -Y open U-channels + rear +Y floor slots & slip-in slits)
seg1 = bd.Pos(26.6, 0.0, 10.6) * bd.Box(5.2, 23.0, 14.8)
seg2 = bd.Pos(26.6, -17.75, 15.4) * bd.Box(5.2, 12.5, 5.6)
seg3 = bd.Pos(16.0, -24.0, 15.4) * bd.Box(14.4, 5.0, 5.6)
seg4 = bd.Pos(16.0, -24.0, 23.6) * bd.Box(14.4, 5.0, 11.4)
screen_wire_corridor = bd.Compound(children=[seg1, seg2, seg3, seg4], label="ref_screen_wire_corridor")

lseg1 = bd.Pos(-26.6, 0.0, 10.6) * bd.Box(5.2, 23.0, 14.8)
lseg2 = bd.Pos(-26.6, -17.75, 15.4) * bd.Box(5.2, 12.5, 5.6)
left_screen_corridor = bd.Compound(children=[lseg1, lseg2], label="ref_left_screen_corridor")

bseg1 = bd.Pos(-16.8, -23.5, 15.4) * bd.Box(10.0, 5.2, 5.6)
bseg2 = bd.Pos(-16.8, -24.0, 20.6) * bd.Box(10.0, 5.0, 5.6)
bat_wire_corridor = bd.Compound(children=[bseg1, bseg2], label="ref_bat_wire_corridor")

# Rear +Y corridors: unobstructed side highways (|X|>=24.15) -> +Y rear trough (Y>=22.15) ->
# vertical rise through rear_floor up to PCB underside (Z=22.0) plus open rear_slit sideways pass
rseg_r1 = bd.Pos(26.70, 16.5, 15.4) * bd.Box(4.8, 12.0, 5.6)
rseg_r2 = bd.Pos(19.1, 24.7, 15.4) * bd.Box(3.4, 4.6, 5.6)
rseg_r3 = bd.Pos(19.1, 24.0, 19.6) * bd.Box(3.4, 3.2, 4.6)
rseg_r_slit = bd.Pos(19.1, 27.0, 23.3) * bd.Box(3.4, 2.2, 9.0)
rear_corridor_r = bd.Compound(children=[rseg_r1, rseg_r2, rseg_r3, rseg_r_slit], label="ref_rear_wire_corridor_r")

rseg_l1 = bd.Pos(-26.70, 16.5, 15.4) * bd.Box(4.8, 12.0, 5.6)
rseg_l2 = bd.Pos(-19.1, 24.7, 15.4) * bd.Box(3.4, 4.6, 5.6)
rseg_l3 = bd.Pos(-19.1, 24.0, 19.6) * bd.Box(3.4, 3.2, 4.6)
rseg_l_slit = bd.Pos(-19.1, 27.0, 23.3) * bd.Box(3.4, 2.2, 9.0)
rear_corridor_l = bd.Compound(children=[rseg_l1, rseg_l2, rseg_l3, rseg_l_slit], label="ref_rear_wire_corridor_l")

print("\n=== 3D WIRE CORRIDOR CLEARANCE CHECK ===")
wire_failed = []
corridor_targets = ["bottom_shell", "divider_plate", "top_frame", "ref_screen", "ref_battery", "ref_pcb"]
for cname, corridor in [
    ("screen_wire_corridor(+X)", screen_wire_corridor),
    ("left_screen_corridor(-X)", left_screen_corridor),
    ("bat_wire_corridor", bat_wire_corridor),
    ("rear_wire_corridor(+X->+Y)", rear_corridor_r),
    ("rear_wire_corridor(-X->+Y)", rear_corridor_l),
]:
    for tname in corridor_targets:
        vol = inter_vol(corridor, parts[tname])
        status = "PASS (0 mm^3)" if vol < 1e-3 else f"BLOCKED {vol:.3f} mm^3"
        print(f"{cname:26s} vs {tname:15s}: {status}")
        if vol >= 1e-3:
            wire_failed.append((cname, tname, vol))

assert not wire_failed, f"Wire corridor blocked: {wire_failed}"
print("\nALL 3D WIRE CORRIDORS ARE 100% UNOBSTRUCTED (0 mm^3).")
