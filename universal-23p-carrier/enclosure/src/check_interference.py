from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import enclosure as enc

asm = enc.assembly().shape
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
            if (bba.max.X < bbb.min.X or bbb.max.X < bba.min.X or
                bba.max.Y < bbb.min.Y or bbb.max.Y < bba.min.Y or
                bba.max.Z < bbb.min.Z or bbb.max.Z < bba.min.Z):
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
                print(f"  OVERLAP {v:.3f} mm^3: {lbl_a} vs {lbl_b} at ({ob.center().X:.2f}, {ob.center().Y:.2f}, {ob.center().Z:.2f})")
    return total

pairs = [
    ("bottom_shell", "divider_plate"),
    ("bottom_shell", "top_frame"),
    ("bottom_shell", "ref_screen"),
    ("bottom_shell", "ref_battery"),
    ("bottom_shell", "ref_pcb"),
    ("divider_plate", "top_frame"),
    ("divider_plate", "ref_screen"),
    ("divider_plate", "ref_battery"),
    ("divider_plate", "ref_pcb"),
    ("top_frame", "ref_screen"),
    ("top_frame", "ref_battery"),
    ("top_frame", "ref_pcb"),
]

print("\n=== EXACT INTERFERENCE CHECK ===")
for na, nb in pairs:
    vol = inter_vol(parts[na], parts[nb])
    status = "PASS (0 mm^3)" if vol < 1e-3 else f"OVERLAP {vol:.3f} mm^3"
    print(f"{na:15s} vs {nb:15s}: {status}")
