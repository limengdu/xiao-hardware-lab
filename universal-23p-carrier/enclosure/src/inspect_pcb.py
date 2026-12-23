import sys
from pathlib import Path
import build123d as bd
from cad import xbf

pcb_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "cache" / "pcb.xbf"
shape = xbf.read(str(pcb_path))
bb = shape.bounding_box()
print(f"OVERALL: X=[{bb.min.X:.3f}, {bb.max.X:.3f}] Y=[{bb.min.Y:.3f}, {bb.max.Y:.3f}] Z=[{bb.min.Z:.3f}, {bb.max.Z:.3f}]")
print(f"SIZE: {bb.size.X:.3f} x {bb.size.Y:.3f} x {bb.size.Z:.3f}")

def walk(s, depth=0):
    lbl = getattr(s, "label", "") or ""
    if s.children:
        if any(k in lbl.upper() for k in ("TYPE-C", "USB", "MSK", "SW", "WAFER", "PH2", "BOARD", "PCB", "HDR", "AMS1117", "TP5400", "IND", "FXL")):
            b = s.bounding_box()
            print(f"{'  '*depth}{lbl}: X=[{b.min.X:.2f},{b.max.X:.2f}] Y=[{b.min.Y:.2f},{b.max.Y:.2f}] Z=[{b.min.Z:.2f},{b.max.Z:.2f}]")
        for c in s.children:
            walk(c, depth + 1)
    else:
        b = s.bounding_box()
        if b.min.X < 74.7 or b.min.Y < 78.7 or b.max.X > 128.5 or b.max.Y > 124.5 or (b.size.X > 50 and b.size.Y > 40) or b.min.Z < -0.1:
            print(f"{'  '*depth}[LEAF] {lbl}: X=[{b.min.X:.2f},{b.max.X:.2f}] Y=[{b.min.Y:.2f},{b.max.Y:.2f}] Z=[{b.min.Z:.2f},{b.max.Z:.2f}]")

walk(shape)
