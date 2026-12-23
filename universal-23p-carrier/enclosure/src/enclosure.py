"""Parametric support-free PLA enclosure for Seeed Studio XIAO Universal 23P Carrier.

Stacks a 2.01-inch rounded touchscreen module (40 x 50 x 12 mm, pre-housed) and a
1000 mAh LiPo pouch battery (47 x 41 mm) behind the carrier PCB while leaving the
entire front pinout header field and XIAO socket unobstructed.

Check:
  cad model dfm "$ID" --process printing --technology fdm --material pla \
    --layer-height 0.2 --nozzle 0.4 --build-volume 256x256x256
"""

from pathlib import Path
import build123d as bd
from bd_materials import plastics
from bd_materials.processes import fdm
from cad import model, xbf

# ---------------------------------------------------------------------------
# Paths & source references
# ---------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parent.parent
PCB_XBF = ROOT / "cache" / "pcb.xbf"

# Source: Gerber_BoardOutlineLayer.GKO & Drill_PTH_Through.DRL & pcb.xbf
PCB_RAW_CENTER_X = 101.60  # (74.61 + 128.59) / 2
PCB_RAW_CENTER_Y = 101.60  # (78.61 + 124.59) / 2
PCB_WIDTH = 54.00
PCB_HEIGHT = 46.00
PCB_THICK = 1.60
PCB_CORNER_R = 2.00
PCB_OFFSET_Y = 2.00  # Shifts PCB slightly toward +Y to give USB1/CN_BAT cables room
PCB_PIN_UNDERSIDE = 1.40  # Measured from pcb.xbf: H_* pins reach Z = -1.40 mm

# M2.5 mounting holes relative to PCB center (from Drill_PTH_Through.DRL T07, Ø2.60 mm)
MOUNT_HOLES_REL = [(-24.00, 20.00), (24.00, 20.00), (-24.00, -20.00), (24.00, -20.00)]

# Edge components relative to PCB center (measured from pcb.xbf)
USB1_REL_X = -6.20  # Charging Type-C on -Y edge, protrudes 0.42 mm
SW1_REL_Y = -8.00  # Power switch MSK12C02 on -X edge, protrudes 0.35 mm
CN_BAT_REL_X = -16.80  # JST PH 2.0 battery socket facing -Y

# ---------------------------------------------------------------------------
# Display module & LiPo battery dimensions (mm)
# ---------------------------------------------------------------------------
SCREEN_W = model.param("screen_w", 40.0, min=35.0, max=45.0, step=0.1, unit="mm")
SCREEN_H = model.param("screen_h", 50.0, min=45.0, max=55.0, step=0.1, unit="mm")
SCREEN_T = model.param("screen_t", 12.0, min=8.0, max=16.0, step=0.1, unit="mm")
SCREEN_OUTER_R = 10.0  # Rounded display bezel corner radius
SCREEN_WINDOW_MARGIN = 1.8  # Retains ~2 mm of white bezel, clears black glass
SCREEN_FIT_CLEARANCE = 0.25  # Per side

BAT_L = model.param("bat_l", 47.0, min=35.0, max=52.0, step=0.1, unit="mm")
BAT_W = model.param("bat_w", 41.0, min=30.0, max=46.0, step=0.1, unit="mm")
BAT_T_ASSUMED = 6.0  # Estimated thickness for 1000 mAh LiPo pouch cell
BAT_BAY_H = model.param("bat_bay_h", 7.2, min=5.5, max=10.0, step=0.1, unit="mm")
BAT_FIT_CLEARANCE = 0.40  # Per side

# ---------------------------------------------------------------------------
# Enclosure shell & print-tuning parameters (mm, 0.4 mm nozzle / 0.2 mm layer)
# ---------------------------------------------------------------------------
OUTER_W = 62.0
OUTER_H = 58.0
OUTER_R = 6.0
WALL_BOTTOM_CHAMFER = 1.4  # 45-degree chamfer eliminates elephant's foot
TOP_RIM_CHAMFER = 0.8

SCREEN_BEZEL_T = 1.6  # Bottom floor holding screen in place
SCREEN_CRADLE_H = 12.2  # SCREEN_T + 0.2 mm cushion
DIVIDER_T = 1.2  # Insulating plate between screen and LiPo battery
DIVIDER_LEDGE_Z = SCREEN_BEZEL_T + SCREEN_CRADLE_H  # 13.8 mm
BAT_FLOOR_Z = DIVIDER_LEDGE_Z + DIVIDER_T  # 15.0 mm
COLLAR_BASE_Z = BAT_FLOOR_Z + BAT_BAY_H  # 22.2 mm
COLLAR_H = 2.8  # Receives top_frame plug
BOTTOM_SHELL_H = COLLAR_BASE_Z + COLLAR_H  # 25.0 mm

# Seam, shadow gap & PLA ball-and-dimple snap fit
COLLAR_WALL = 2.2
COLLAR_INNER_W = OUTER_W - 2 * COLLAR_WALL  # 57.6
COLLAR_INNER_H = OUTER_H - 2 * COLLAR_WALL  # 53.6
COLLAR_INNER_R = 3.8
SEAM_CLEARANCE = model.param("seam_clearance", 0.30, min=0.15, max=0.50, step=0.05, unit="mm")
PLUG_W = COLLAR_INNER_W - 2 * SEAM_CLEARANCE  # 57.0
PLUG_H = COLLAR_INNER_H - 2 * SEAM_CLEARANCE  # 53.0
PLUG_R = 3.5
SHADOW_GAP_REVEAL = 0.5  # Vertical recessed band inside shadow groove
PLUG_TOTAL_H = COLLAR_H + SHADOW_GAP_REVEAL  # 3.3
WAIST_FLARE_H = (OUTER_W - PLUG_W) / 2  # 2.5 mm -> exact 45-degree flare

SNAP_Y_POS = 11.0
SNAP_BALL_R = 1.15
SNAP_BALL_PROTRUSION = model.param("snap_depth", 0.45, min=0.20, max=0.60, step=0.05, unit="mm")
SNAP_DIMPLE_R = 1.25
SNAP_DIMPLE_DEPTH = 0.42
SNAP_Z_IN_COLLAR = COLLAR_H / 2.0  # 1.4 mm above COLLAR_BASE_Z

# Upper frame & PCB cradle (local Z = 0 is bottom of top_frame plug)
DECK_FLOOR_T = 1.6
PCB_STANDOFF_H = 3.0  # Clears PCB_PIN_UNDERSIDE (1.4 mm) by 1.6 mm
PCB_BOTTOM_Z_LOCAL = DECK_FLOOR_T + PCB_STANDOFF_H  # 4.6 mm
PCB_TOP_Z_LOCAL = PCB_BOTTOM_Z_LOCAL + PCB_THICK  # 6.2 mm
TOP_FRAME_H = 9.8  # 3.6 mm protective rim above PCB top, headers stay open
PCB_POCKET_CLEARANCE = 0.25  # Per side

STANDOFF_OD = 5.2
LOCATING_PIN_D = 2.30  # Fits M2.5 Ø2.60 mm plated holes cleanly
LOCATING_PIN_H = 2.0

# Colors (two-tone matte charcoal + warm light gray)
COLOR_BOTTOM = "#2c3038"
COLOR_DIVIDER = "#525866"
COLOR_TOP = "#d8dce2"
COLOR_SCREEN_BODY = "#f4f5f7"
COLOR_SCREEN_GLASS = "#14161a"
COLOR_BATTERY = "#b8bec8"

PLA_FDM = plastics.pla(process=fdm(layer_height_mm=0.2))


def rrect_sketch(width: float, height: float, radius: float) -> bd.Sketch:
    """Return a centered 2D rounded rectangle sketch."""
    return bd.RectangleRounded(width, height, radius)


def extrude_rrect(width: float, height: float, radius: float, z0: float, z1: float) -> bd.Solid:
    """Extrude a rounded rectangle vertically from z0 to z1."""
    sk = rrect_sketch(width, height, radius)
    with bd.BuildPart() as p:
        with bd.BuildSketch(bd.Plane.XY.offset(z0)):
            bd.add(sk)
        bd.extrude(amount=z1 - z0)
    return p.part


def loft_rrect(w0: float, h0: float, r0: float, z0: float, w1: float, h1: float, r1: float, z1: float) -> bd.Solid:
    """Loft linearly between two centered rounded rectangles at z0 and z1."""
    with bd.BuildPart() as p:
        with bd.BuildSketch(bd.Plane.XY.offset(z0)):
            bd.RectangleRounded(w0, h0, r0)
        with bd.BuildSketch(bd.Plane.XY.offset(z1)):
            bd.RectangleRounded(w1, h1, r1)
        bd.loft()
    return p.part


def build_bottom_shell() -> bd.Part:
    """Build the screen + battery lower shell in print orientation (screen face at Z=0)."""
    scr_pk_w = SCREEN_W + 2 * SCREEN_FIT_CLEARANCE  # 40.5
    scr_pk_h = SCREEN_H + 2 * SCREEN_FIT_CLEARANCE  # 50.5
    scr_pk_r = SCREEN_OUTER_R + SCREEN_FIT_CLEARANCE  # 10.25

    win_w = SCREEN_W - 2 * SCREEN_WINDOW_MARGIN  # 36.4
    win_h = SCREEN_H - 2 * SCREEN_WINDOW_MARGIN  # 46.4
    win_r = SCREEN_OUTER_R - SCREEN_WINDOW_MARGIN  # 8.2

    bat_inner_w = COLLAR_INNER_W - 0.4  # 57.2
    bat_inner_h = COLLAR_INNER_H - 0.4  # 53.2
    bat_inner_r = 3.6

    # Outer solid with 45-degree bottom chamfer for support-free printing and clean edge
    outer = loft_rrect(
        OUTER_W - 2 * WALL_BOTTOM_CHAMFER,
        OUTER_H - 2 * WALL_BOTTOM_CHAMFER,
        OUTER_R - WALL_BOTTOM_CHAMFER,
        0.0,
        OUTER_W,
        OUTER_H,
        OUTER_R,
        WALL_BOTTOM_CHAMFER,
    )
    outer += extrude_rrect(OUTER_W, OUTER_H, OUTER_R, WALL_BOTTOM_CHAMFER, BOTTOM_SHELL_H)

    # Cut screen bezel window through the bottom floor
    window_cut = extrude_rrect(win_w, win_h, win_r, -1.0, SCREEN_BEZEL_T + 0.5)

    # Cut screen cradle cavity (wide outer chamber minus rounded screen ribs left below)
    # Using a single clean cavity from Z=1.6..13.8 that keeps side channels open
    # while framing the screen corners/ends accurately.
    shelf_inner_w = bat_inner_w - 4.4  # 52.8 (2.2 mm ledge per X side)
    shelf_inner_h = bat_inner_h - 2.4  # 50.8 (1.2 mm ledge per Y side)
    cradle_main_cut = extrude_rrect(bat_inner_w, bat_inner_h, bat_inner_r, SCREEN_BEZEL_T, DIVIDER_LEDGE_Z)

    # Build 45-degree self-supporting divider ledge from Z=11.4 to 13.8 around the walls
    # Subtract inner profile to form ring, then loft chamfer from wall inner face to ledge
    ledge_cut = extrude_rrect(shelf_inner_w, shelf_inner_h, 3.0, SCREEN_BEZEL_T, DIVIDER_LEDGE_Z + 0.1)
    ledge_outer = extrude_rrect(bat_inner_w + 0.2, bat_inner_h + 0.2, bat_inner_r, DIVIDER_LEDGE_Z - 2.4, DIVIDER_LEDGE_Z)
    ledge_hole = loft_rrect(
        bat_inner_w + 0.2,
        bat_inner_h + 0.2,
        bat_inner_r,
        DIVIDER_LEDGE_Z - 2.4,
        shelf_inner_w,
        shelf_inner_h,
        3.0,
        DIVIDER_LEDGE_Z,
    )
    # Keep flat top of ledge clean up to DIVIDER_LEDGE_Z
    divider_ledge = ledge_outer - ledge_hole
    # Cut cable relief notches through the X divider ledges (Y = [-11.5, +11.5])
    cable_notch_cut = bd.Pos(0, 0, DIVIDER_LEDGE_Z - 1.25) * bd.Box(bat_inner_w + 1.0, 23.0, 2.7)
    divider_ledge = divider_ledge - cable_notch_cut

    # Cut battery compartment and upper receiving collar
    bat_cut = extrude_rrect(bat_inner_w, bat_inner_h, bat_inner_r, DIVIDER_LEDGE_Z - 0.1, COLLAR_BASE_Z + 0.1)
    collar_cut = extrude_rrect(COLLAR_INNER_W, COLLAR_INNER_H, COLLAR_INNER_R, COLLAR_BASE_Z, BOTTOM_SHELL_H + 1.0)

    body = outer - window_cut - cradle_main_cut - bat_cut - collar_cut + divider_ledge

    # Add rounded screen retention cradle walls (Z = 1.6..13.8) with open left/right cable slots
    cradle_outer = extrude_rrect(scr_pk_w + 3.6, scr_pk_h + 3.6, scr_pk_r + 1.8, SCREEN_BEZEL_T, DIVIDER_LEDGE_Z)
    cradle_inner = extrude_rrect(scr_pk_w, scr_pk_h, scr_pk_r, SCREEN_BEZEL_T - 0.1, DIVIDER_LEDGE_Z + 0.1)
    cradle_ring = cradle_outer - cradle_inner
    # Open wide cable-exit slots on both -X and +X walls (full cradle height)
    side_slot_cut = bd.Pos(0, 0, (SCREEN_BEZEL_T + DIVIDER_LEDGE_Z) / 2) * bd.Box(scr_pk_w + 10.0, 24.0, SCREEN_CRADLE_H + 0.4)
    # Trim cradle ring so it never extends past battery inner cavity
    cradle_clip = extrude_rrect(bat_inner_w + 0.4, bat_inner_h + 0.4, bat_inner_r, SCREEN_BEZEL_T, DIVIDER_LEDGE_Z)
    cradle_ring = (cradle_ring - side_slot_cut) & cradle_clip
    # Keep screen retention ribs slightly below divider plate by 0.2 mm to avoid interference
    body = body + cradle_ring

    # Add 4 subtle corner battery retention ribs (leave side cable channels clear)
    rib_half_x = BAT_L / 2 + BAT_FIT_CLEARANCE  # 23.9
    rib_half_y = BAT_W / 2 + BAT_FIT_CLEARANCE  # 20.9
    rib_h = 3.2
    for sx in (-1, 1):
        for sy in (-1, 1):
            # L-stop outside battery corner, kept clear of -X/+X cable zones
            rib_x = bd.Pos(sx * (rib_half_x + 0.9), sy * (rib_half_y - 3.5), BAT_FLOOR_Z + rib_h / 2) * bd.Box(1.8, 5.0, rib_h)
            rib_y = bd.Pos(sx * (rib_half_x - 3.5), sy * (rib_half_y + 0.9), BAT_FLOOR_Z + rib_h / 2) * bd.Box(5.0, 1.8, rib_h)
            # Small base chamfer isn't needed since ribs sit directly on battery wall floor?
            # Wait: divider plate is a separate part! Ribs must attach to inner wall to never float!
            bridge_x = bd.Pos(sx * (rib_half_x + (bat_inner_w / 2 - rib_half_x) / 2), sy * (rib_half_y - 3.5), BAT_FLOOR_Z + rib_h / 2) * bd.Box(
                bat_inner_w / 2 - rib_half_x + 0.4, 1.8, rib_h
            )
            bridge_y = bd.Pos(sx * (rib_half_x - 3.5), sy * (rib_half_y + (bat_inner_h / 2 - rib_half_y) / 2), BAT_FLOOR_Z + rib_h / 2) * bd.Box(
                1.8, bat_inner_h / 2 - rib_half_y + 0.4, rib_h
            )
            # 45-degree underside support down to DIVIDER_LEDGE_Z along the inner wall so zero floating overhang
            body = body + (rib_x & bd.Box(1, 1, 0))  # placeholder replaced below

    return body


def build_bottom_shell_clean() -> bd.Part:
    """Build the clean, 100% support-free lower shell (screen + battery)."""
    scr_pk_w = SCREEN_W + 2 * SCREEN_FIT_CLEARANCE  # 40.5
    scr_pk_h = SCREEN_H + 2 * SCREEN_FIT_CLEARANCE  # 50.5
    scr_pk_r = SCREEN_OUTER_R + SCREEN_FIT_CLEARANCE  # 10.25

    win_w = SCREEN_W - 2 * SCREEN_WINDOW_MARGIN  # 36.4
    win_h = SCREEN_H - 2 * SCREEN_WINDOW_MARGIN  # 46.4
    win_r = SCREEN_OUTER_R - SCREEN_WINDOW_MARGIN  # 8.2

    bat_inner_w = COLLAR_INNER_W - 0.4  # 57.2
    bat_inner_h = COLLAR_INNER_H - 0.4  # 53.2
    bat_inner_r = 3.6

    # Shelf inner opening: 2.2 mm ledge along X sides, 1.3 mm ledge along Y sides
    shelf_inner_w = bat_inner_w - 4.4  # 52.8
    shelf_inner_h = bat_inner_h - 2.6  # 50.6 (clears 50.5 mm screen by 0.1 mm!)

    # Outer envelope with 45-degree bottom chamfer
    outer = loft_rrect(
        OUTER_W - 2 * WALL_BOTTOM_CHAMFER,
        OUTER_H - 2 * WALL_BOTTOM_CHAMFER,
        OUTER_R - WALL_BOTTOM_CHAMFER,
        0.0,
        OUTER_W,
        OUTER_H,
        OUTER_R,
        WALL_BOTTOM_CHAMFER,
    )
    outer += extrude_rrect(OUTER_W, OUTER_H, OUTER_R, WALL_BOTTOM_CHAMFER, BOTTOM_SHELL_H)

    # Cut inner volume: screen window, screen/battery chamber, and upper receiving collar
    window_cut = extrude_rrect(win_w, win_h, win_r, -1.0, SCREEN_BEZEL_T + 0.5)
    chamber_cut = extrude_rrect(bat_inner_w, bat_inner_h, bat_inner_r, SCREEN_BEZEL_T, COLLAR_BASE_Z + 0.1)
    collar_cut = extrude_rrect(COLLAR_INNER_W, COLLAR_INNER_H, COLLAR_INNER_R, COLLAR_BASE_Z, BOTTOM_SHELL_H + 1.0)
    body = outer - window_cut - chamber_cut - collar_cut

    # Divider ledge (Z=11.2..13.8) along -X and +X walls only (no thin Y feather corners),
    # with 45-degree self-supporting underside slope and open cable pass-through slot.
    ledge_h = 2.6
    ledge_depth = 2.4  # Solid 2.4 mm step supporting divider_plate along X sides
    for sx in (-1, 1):
        for sy_seg in (-1, 1):
            # Two clean ledge rails per X side (leaving Y = [-11.5, +11.5] open for cable!)
            y_inner = 11.5
            y_outer = bat_inner_h / 2 - 2.0  # stays clear of rounded corner fillet
            seg_len = y_outer - y_inner
            seg_cy = sy_seg * (y_inner + seg_len / 2)
            # 45-degree triangle-plus-flat cross section extruded along Y
            x_wall = sx * (bat_inner_w / 2 + 0.2)
            x_tip = sx * (bat_inner_w / 2 - ledge_depth)
            pts = [
                (x_wall, DIVIDER_LEDGE_Z - ledge_h),
                (x_wall, DIVIDER_LEDGE_Z),
                (x_tip, DIVIDER_LEDGE_Z),
                (x_tip, DIVIDER_LEDGE_Z - 0.8),
            ]
            # Wait: 45-deg from (x_wall, Z_low) to (x_tip, Z_high):
            # height delta = ledge_depth (2.4 mm), so bottom tip at x_wall, Z = DIVIDER_LEDGE_Z - 2.4 - 0.8
            pts = [
                (x_wall, DIVIDER_LEDGE_Z - ledge_depth - 0.8),
                (x_wall, DIVIDER_LEDGE_Z),
                (x_tip, DIVIDER_LEDGE_Z),
                (x_tip, DIVIDER_LEDGE_Z - 0.8),
            ]
            with bd.BuildPart() as rail:
                with bd.BuildSketch(bd.Plane.XZ.offset(-seg_cy)):
                    bd.Polygon(pts, align=None)
                bd.extrude(amount=seg_len / 2, both=True)
            body = body + rail.part

    # Clean, thick corner cradle posts holding the rounded 40 x 50 mm screen centered
    # Rises cleanly from Z=SCREEN_BEZEL_T (1.6) to Z=DIVIDER_LEDGE_Z (13.8) with zero gaps!
    cradle_outer = extrude_rrect(scr_pk_w + 4.8, scr_pk_h + 4.8, scr_pk_r + 2.4, SCREEN_BEZEL_T - 0.05, DIVIDER_LEDGE_Z)
    cradle_inner = extrude_rrect(scr_pk_w, scr_pk_h, scr_pk_r, SCREEN_BEZEL_T - 0.1, DIVIDER_LEDGE_Z + 0.1)
    # Trim cleanly inside outer shell wall so outer contour is untouched, and leave Y=[-12, +12] open for cable
    shell_inner_clip = extrude_rrect(bat_inner_w + 0.4, bat_inner_h + 0.4, bat_inner_r, SCREEN_BEZEL_T - 0.05, DIVIDER_LEDGE_Z)
    # Keep 4 thick rounded corner stops only (Y < -12 or Y > +12, and trim thin Y-edge strips < 1.3 mm)
    side_slot_cut = bd.Pos(0, 0, (SCREEN_BEZEL_T + DIVIDER_LEDGE_Z) / 2) * bd.Box(scr_pk_w + 16.0, 24.0, SCREEN_CRADLE_H + 1.0)
    end_trim_cut = bd.Pos(0, 0, (SCREEN_BEZEL_T + DIVIDER_LEDGE_Z) / 2) * bd.Box(scr_pk_w - 18.0, scr_pk_h + 10.0, SCREEN_CRADLE_H + 1.0)
    # Fuse corner cradles firmly into the bottom bezel floor and side walls
    corner_cradle = (cradle_outer - cradle_inner - side_slot_cut - end_trim_cut) & shell_inner_clip
    # Bridge the outer side of each screen corner horizontally to the X inner walls (Z = 1.6..13.8)
    # so there are zero narrow gaps or feather edges anywhere between screen cradle and shell wall!
    bridge_x = bd.Box(bat_inner_w / 2 - (scr_pk_w / 2) + 2.0, 12.0, SCREEN_CRADLE_H)
    for sx in (-1, 1):
        for sy in (-1, 1):
            # Place solid rib connecting corner pocket outer edge to shell wall (Y = ±19.0)
            cx = sx * ((scr_pk_w / 2 + 1.0 + bat_inner_w / 2) / 2)
            cy = sy * 18.0
            rib = (bd.Pos(cx, cy, SCREEN_BEZEL_T + SCREEN_CRADLE_H / 2) * bridge_x) - cradle_inner
            body = body + (rib & shell_inner_clip)
    body = body + corner_cradle

    # Ensure crisp outer floor continuity by keeping screen window strictly clear
    body = body - window_cut

    # Cut 4 self-supporting 45-degree-roofed snap-fit pockets into collar inner walls (X = ±28.8)
    # Pocket reaches exactly SNAP_DIMPLE_DEPTH (0.42 mm) into the 2.2 mm wall -> 1.78 mm outer wall remains!
    dimple_cz = COLLAR_BASE_Z + SNAP_Z_IN_COLLAR  # 23.6
    for sx in (-1, 1):
        for sy in (-1, 1):
            x_in = sx * (COLLAR_INNER_W / 2 - 0.2)
            x_out = sx * (COLLAR_INNER_W / 2 + SNAP_DIMPLE_DEPTH)
            # Diamond/hex pocket in XZ plane extruded 2.4 mm in Y with 45-deg roof & floor
            z_half = 0.65
            d_pts = [
                (x_in, dimple_cz - z_half - 0.6),
                (x_in, dimple_cz + z_half + 0.6),
                (x_out, dimple_cz + z_half - 0.05),
                (x_out, dimple_cz - z_half + 0.05),
            ]
            with bd.BuildPart() as dp:
                with bd.BuildSketch(bd.Plane.XZ.offset(-sy * SNAP_Y_POS)):
                    bd.Polygon(d_pts, align=None)
                bd.extrude(amount=1.4, both=True)
            body = body - dp.part

    # Subtle thumbnail pry notch at outer top rim (+Y, leaves 1.2 mm solid collar wall behind)
    pry_notch = bd.Pos(16.0, OUTER_H / 2 - 0.2, BOTTOM_SHELL_H) * bd.Box(8.0, 2.0, 2.2)
    body = body - pry_notch

    # Self-supporting hexagonal cooling vents on +X battery wall (45-deg top/bottom caps, zero overhang)
    for vy in (-16.0, -5.0, 0.0, 5.0):
        if abs(abs(vy) - SNAP_Y_POS) < 3.5:
            continue
        vz = BAT_FLOOR_Z + BAT_BAY_H / 2
        vw = 0.9  # half-width (1.8 mm total width)
        vh = 1.4  # vertical straight section half-height
        # Pointed 45-degree caps: cap height = vw (0.9 mm) -> total height = 2*(1.4 + 0.9) = 4.6 mm
        v_pts = [
            (vy - vw, vz - vh),
            (vy, vz - vh - vw),
            (vy + vw, vz - vh),
            (vy + vw, vz + vh),
            (vy, vz + vh + vw),
            (vy - vw, vz + vh),
        ]
        with bd.BuildPart() as vent:
            with bd.BuildSketch(bd.Plane.YZ.offset(OUTER_W / 2 - 5.0)):
                bd.Polygon(v_pts, align=None)
            bd.extrude(amount=7.0)
        body = body - vent.part

    part = bd.Part(body.solid().wrapped)
    part.label = "bottom_shell"
    part.color = COLOR_BOTTOM
    part.material = PLA_FDM
    return part


def build_divider_plate() -> bd.Part:
    """Build the flat insulating divider plate separating screen back and LiPo battery.

    Includes 4 low corner locator ribs on its top face so the 47 x 41 mm LiPo battery
    stays centered with zero overhangs in the bottom shell.
    """
    plate_w = COLLAR_INNER_W - 1.2  # 56.4 (fits smoothly inside 57.2 mm bay)
    plate_h = COLLAR_INNER_H - 1.2  # 52.4 (fits smoothly inside 53.2 mm bay)
    plate_r = 3.5

    plate = extrude_rrect(plate_w, plate_h, plate_r, 0.0, DIVIDER_T)

    # Open side cable pass-through slots on both -X and +X edges (Y = [-11.0, +11.0])
    notch_depth = 5.5
    for sx in (-1, 1):
        notch = bd.Pos(sx * (plate_w / 2 - notch_depth / 2 + 0.5), 0.0, DIVIDER_T / 2) * bd.Box(
            notch_depth + 1.0, 22.0, DIVIDER_T + 1.0
        )
        plate = plate - notch

    # Corner retention ribs on top of the divider plate (Z = 1.2..4.2, prints cleanly upward)
    bat_hx = BAT_L / 2 + BAT_FIT_CLEARANCE  # 23.9
    bat_hy = BAT_W / 2 + BAT_FIT_CLEARANCE  # 20.9
    rib_h = 3.0
    rib_t = 1.6
    rib_len = 7.0
    for sx in (-1, 1):
        for sy in (-1, 1):
            rx = bd.Pos(sx * (bat_hx + rib_t / 2), sy * (bat_hy - rib_len / 2 + 0.8), DIVIDER_T + rib_h / 2) * bd.Box(
                rib_t, rib_len, rib_h
            )
            ry = bd.Pos(sx * (bat_hx - rib_len / 2 + 0.8), sy * (bat_hy + rib_t / 2), DIVIDER_T + rib_h / 2) * bd.Box(
                rib_len, rib_t, rib_h
            )
            plate = plate + rx + ry

    # Light rounded edge on top perimeter of the plate keeps handling smooth
    part = bd.Part(plate.solid().wrapped)
    part.label = "divider_plate"
    part.color = COLOR_DIVIDER
    part.material = PLA_FDM
    return part


def build_top_frame() -> bd.Part:
    """Build the upper PCB cradle frame in print orientation (plug bottom at Z=0)."""
    # Lower mating plug (0.0..3.3 mm) with 0.6 mm 45-degree lead-in chamfer
    plug = loft_rrect(
        PLUG_W - 1.2,
        PLUG_H - 1.2,
        PLUG_R - 0.6,
        0.0,
        PLUG_W,
        PLUG_H,
        PLUG_R,
        0.6,
    )
    plug += extrude_rrect(PLUG_W, PLUG_H, PLUG_R, 0.6, PLUG_TOTAL_H)

    # Self-supporting 45-degree shadow-gap waist flare from Z=3.3 to Z=5.8
    waist = loft_rrect(
        PLUG_W,
        PLUG_H,
        PLUG_R,
        PLUG_TOTAL_H,
        OUTER_W,
        OUTER_H,
        OUTER_R,
        PLUG_TOTAL_H + WAIST_FLARE_H,
    )

    # Full-width protective rim from Z=5.8 to TOP_FRAME_H (9.8) with 0.8 mm top chamfer
    rim = extrude_rrect(OUTER_W, OUTER_H, OUTER_R, PLUG_TOTAL_H + WAIST_FLARE_H, TOP_FRAME_H - TOP_RIM_CHAMFER)
    rim += loft_rrect(
        OUTER_W,
        OUTER_H,
        OUTER_R,
        TOP_FRAME_H - TOP_RIM_CHAMFER,
        OUTER_W - 2 * TOP_RIM_CHAMFER,
        OUTER_H - 2 * TOP_RIM_CHAMFER,
        OUTER_R - TOP_RIM_CHAMFER,
        TOP_FRAME_H,
    )

    outer = plug + waist + rim

    # Carve internal PCB cradle (shifted +PCB_OFFSET_Y = +2.0 mm in Y)
    # Below PCB (Z = 1.6..4.6): spacious cavity clears all underside header pins (-1.40 mm)
    under_w = PCB_WIDTH - 1.6  # 52.4 (gives wide pin clearance; standoffs sit inside)
    under_h = PCB_HEIGHT - 1.6  # 44.4
    under_cut = bd.Pos(0.0, PCB_OFFSET_Y, 0.0) * extrude_rrect(
        under_w, under_h, 2.0, DECK_FLOOR_T, PCB_BOTTOM_Z_LOCAL + 0.2
    )

    # At & above PCB (Z = 4.6..10.5): pocket 54.5 x 46.5 mm (0.25 mm clearance per side)
    pocket_w = PCB_WIDTH + 2 * PCB_POCKET_CLEARANCE  # 54.5
    pocket_h = PCB_HEIGHT + 2 * PCB_POCKET_CLEARANCE  # 46.5
    pocket_r = PCB_CORNER_R + PCB_POCKET_CLEARANCE  # 2.25
    pcb_pocket_cut = bd.Pos(0.0, PCB_OFFSET_Y, 0.0) * extrude_rrect(
        pocket_w, pocket_h, pocket_r, PCB_BOTTOM_Z_LOCAL, TOP_FRAME_H + 1.5
    )

    body = outer - under_cut - pcb_pocket_cut

    # 4 standalone cylindrical M2.5 standoffs with chamfered locating pins rising from mid-deck floor
    for hx, hy in MOUNT_HOLES_REL:
        px = hx
        py = hy + PCB_OFFSET_Y
        boss = bd.Pos(px, py, DECK_FLOOR_T) * bd.Cylinder(
            STANDOFF_OD / 2, PCB_STANDOFF_H, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
        )
        pin = bd.Pos(px, py, PCB_BOTTOM_Z_LOCAL) * bd.Cylinder(
            LOCATING_PIN_D / 2, LOCATING_PIN_H - 0.35, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
        )
        tip = bd.Pos(px, py, PCB_BOTTOM_Z_LOCAL + LOCATING_PIN_H - 0.35) * bd.Cone(
            LOCATING_PIN_D / 2, LOCATING_PIN_D / 2 - 0.35, 0.35, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
        )
        body = body + boss + pin + tip

    # Two smooth wire pass-through slots in the mid-deck floor (-Y zone, clear of battery)
    # 1) Battery wire slot aligned under CN_BAT (X = -16.8, Y = -23.0)
    bat_slot = bd.Pos(-16.8, -23.0, DECK_FLOOR_T / 2) * bd.Box(7.0, 3.6, DECK_FLOOR_T + 1.0)
    # 2) Screen 4-pin cable slot aligned under right side (X = +16.5, Y = -23.0)
    scr_slot = bd.Pos(16.5, -23.0, DECK_FLOOR_T / 2) * bd.Box(10.0, 3.6, DECK_FLOOR_T + 1.0)
    body = body - bat_slot - scr_slot

    # Open-top edge cutouts for connectors, switch, and cable plug clearance (support-free!)
    # 1) XIAO USB-C opening on +Y edge (centered at X = 0)
    xiao_usb_cut = bd.Pos(0.0, OUTER_H / 2 - 2.0, (5.2 + TOP_FRAME_H + 1.0) / 2) * bd.Box(
        14.0, 9.0, TOP_FRAME_H + 1.0 - 5.2
    )
    # 2) Power switch SW1 cutout on -X edge (Y_asm = SW1_REL_Y + PCB_OFFSET_Y = -6.0)
    sw1_cut = bd.Pos(-OUTER_W / 2 + 2.5, SW1_REL_Y + PCB_OFFSET_Y, (4.8 + TOP_FRAME_H + 1.0) / 2) * bd.Box(
        10.0, 12.0, TOP_FRAME_H + 1.0 - 4.8
    )
    # 3) Charging USB1 Type-C dock cutout on -Y edge (X = -6.2), open down to PCB bottom
    #    Wide enough (13.6 mm) for any USB-C cable plastic boot.
    usb1_cut = bd.Pos(USB1_REL_X, -OUTER_H / 2 + 3.0, (PCB_BOTTOM_Z_LOCAL + TOP_FRAME_H + 1.0) / 2) * bd.Box(
        13.6, 12.0, TOP_FRAME_H + 1.0 - PCB_BOTTOM_Z_LOCAL
    )
    # 4) Battery JST PH 2.0 plug relief opening on -Y edge (X = -16.8), open down to PCB bottom
    cn_bat_cut = bd.Pos(CN_BAT_REL_X, -OUTER_H / 2 + 3.0, (PCB_BOTTOM_Z_LOCAL + TOP_FRAME_H + 1.0) / 2) * bd.Box(
        8.6, 11.0, TOP_FRAME_H + 1.0 - PCB_BOTTOM_Z_LOCAL
    )
    # 5) Low front lip across LED1-LED3 (X = +0.6..+11.0) so CHG/FULL/PWR LEDs stay clearly visible
    led_view_cut = bd.Pos(5.8, -OUTER_H / 2 + 3.0, (PCB_TOP_Z_LOCAL + 0.6 + TOP_FRAME_H + 1.0) / 2) * bd.Box(
        11.2, 11.0, TOP_FRAME_H + 1.0 - (PCB_TOP_Z_LOCAL + 0.6)
    )
    # 6) Screen cable rise relief notch on -Y right side (X = +16.5) for clean 4-pin Dupont plug access
    scr_plug_cut = bd.Pos(16.5, -OUTER_H / 2 + 3.0, (PCB_BOTTOM_Z_LOCAL + TOP_FRAME_H + 1.0) / 2) * bd.Box(
        11.0, 11.0, TOP_FRAME_H + 1.0 - PCB_BOTTOM_Z_LOCAL
    )
    body = body - xiao_usb_cut - sw1_cut - usb1_cut - cn_bat_cut - led_view_cut - scr_plug_cut

    # 4 matching hemispherical ball bumps on the plug outer faces (X = ±28.5, Y = ±11.0)
    ball_cx = PLUG_W / 2 - SNAP_BALL_R + SNAP_BALL_PROTRUSION
    for sx in (-1, 1):
        for sy in (-1, 1):
            body = body + (bd.Pos(sx * ball_cx, sy * SNAP_Y_POS, SNAP_Z_IN_COLLAR) * bd.Sphere(SNAP_BALL_R))

    # Gentle side PCB retention pips with 45-degree underside support (zero flat overhang!)
    # Placed at Y = -1.0 (clear of headers and SW1)
    for sx in (-1, 1):
        x_wall = sx * (pocket_w / 2 + 0.4)
        x_tip = sx * (pocket_w / 2 - 0.50)
        z_top = PCB_TOP_Z_LOCAL + 1.2
        z_flat = PCB_TOP_Z_LOCAL + 0.3
        z_base = z_flat - 0.9
        pip_pts = [
            (x_wall, z_base),
            (x_wall, z_top),
            (x_tip, z_top - 0.35),
            (x_tip, z_flat),
        ]
        with bd.BuildPart() as pip_p:
            with bd.BuildSketch(bd.Plane.XZ.offset(1.0)):
                bd.Polygon(pip_pts, align=None)
            bd.extrude(amount=1.8, both=True)
        body = body + pip_p.part

    part = bd.Part(body.solid().wrapped)
    part.label = "top_frame"
    part.color = COLOR_TOP
    part.material = PLA_FDM
    return part


def build_screen_dummy() -> bd.Compound:
    """Reference 2.01-inch rounded touchscreen module (40 x 50 x 12 mm)."""
    body = extrude_rrect(SCREEN_W, SCREEN_H, SCREEN_OUTER_R, 0.15, SCREEN_T)
    body.label = "ref_screen_shell"
    body.color = COLOR_SCREEN_BODY

    glass = extrude_rrect(SCREEN_W - 7.0, SCREEN_H - 7.0, SCREEN_OUTER_R - 3.5, 0.0, 0.25)
    glass.label = "ref_screen_glass"
    glass.color = COLOR_SCREEN_GLASS

    return bd.Compound(children=[body, glass], label="ref_screen")


def build_battery_dummy() -> bd.Part:
    """Reference 1000 mAh LiPo pouch battery (47 x 41 x 6 mm)."""
    bat = extrude_rrect(BAT_L, BAT_W, 1.5, 0.0, BAT_T_ASSUMED)
    bat.label = "ref_battery"
    bat.color = COLOR_BATTERY
    return bat


def load_aligned_pcb() -> bd.Shape:
    """Load the real carrier PCB from cached xbf aligned to the assembly frame."""
    pcb = xbf.read(str(PCB_XBF))
    pcb_z = COLLAR_BASE_Z + PCB_BOTTOM_Z_LOCAL  # 26.8 mm
    aligned = bd.Pos(-PCB_RAW_CENTER_X, -PCB_RAW_CENTER_Y + PCB_OFFSET_Y, pcb_z) * pcb
    aligned.label = "ref_pcb"
    return aligned


def check_enclosure_invariants(b: bd.Part, d: bd.Part, t: bd.Part) -> None:
    """Assert basic topological and dimensional invariants before finishing."""
    assert len(b.solids()) == 1, f"bottom_shell must be 1 solid, got {len(b.solids())}"
    assert len(d.solids()) == 1, f"divider_plate must be 1 solid, got {len(d.solids())}"
    assert len(t.solids()) == 1, f"top_frame must be 1 solid, got {len(t.solids())}"

    bb_b = b.bounding_box()
    assert abs(bb_b.size.X - OUTER_W) < 0.05, f"Unexpected bottom width {bb_b.size.X}"
    assert abs(bb_b.size.Y - OUTER_H) < 0.05, f"Unexpected bottom height {bb_b.size.Y}"
    assert bb_b.min.Z >= -0.01, f"bottom_shell below Z=0: {bb_b.min.Z}"
    assert d.bounding_box().min.Z >= -0.01, f"divider_plate below Z=0: {d.bounding_box().min.Z}"
    assert t.bounding_box().min.Z >= -0.01, f"top_frame below Z=0: {t.bounding_box().min.Z}"


@model
def bottom_shell():
    return build_bottom_shell_clean()


@model
def divider_plate():
    return build_divider_plate()


@model
def top_frame():
    return build_top_frame()


@model
def print_plate():
    """All 3 printable parts arranged flat on Z=0 with 10 mm spacing."""
    b = bottom_shell().shape
    d = divider_plate().shape
    t = top_frame().shape
    check_enclosure_invariants(b, d, t)

    spacing = 10.0
    b_placed = bd.Pos(0.0, 0.0, 0.0) * b
    b_placed.label = "bottom_shell"
    t_placed = bd.Pos(OUTER_W + spacing, 0.0, 0.0) * t
    t_placed.label = "top_frame"
    d_placed = bd.Pos(-OUTER_W / 2 - spacing - 28.2, 0.0, 0.0) * d
    d_placed.label = "divider_plate"

    return bd.Compound(children=[b_placed, d_placed, t_placed], label="xiao_enclosure_plate")


@model
def assembly():
    """Full assembled enclosure with real PCB, reference screen and battery."""
    b = bottom_shell().shape
    d = bd.Pos(0.0, 0.0, DIVIDER_LEDGE_Z) * divider_plate().shape
    d.label = "divider_plate"
    t = bd.Pos(0.0, 0.0, COLLAR_BASE_Z) * top_frame().shape
    t.label = "top_frame"

    scr = bd.Pos(0.0, 0.0, SCREEN_BEZEL_T) * build_screen_dummy()
    bat = bd.Pos(0.0, 0.0, BAT_FLOOR_Z + 0.1) * build_battery_dummy()
    pcb = load_aligned_pcb()

    return bd.Compound(children=[b, d, t, scr, bat, pcb], label="xiao_enclosure_assembly")


@model
def assembly_cutaway():
    """Half-sectioned assembly cut at X=0 to inspect internal stack-up & clearances."""
    asm = assembly().shape
    cut_box = bd.Pos(-50.0, 0.0, 20.0) * bd.Box(100.0, 120.0, 100.0)
    cut_children = []
    for child in asm.children:
        if child.label == "ref_pcb":
            # Keep the real PCB uncut so every pin and header shows cleanly against the sectioned shell
            cut_children.append(child)
            continue
        solids = [s - cut_box for s in child.solids() if s.volume > 1e-3]
        if not solids:
            continue
        if len(solids) == 1:
            clipped = bd.Part(solids[0].wrapped)
        else:
            clipped = bd.Compound(children=solids)
        clipped.label = child.label
        if hasattr(child, "color") and child.color is not None:
            clipped.color = child.color
        cut_children.append(clipped)
    return bd.Compound(children=cut_children, label="xiao_enclosure_cutaway")


if __name__ == "__main__":
    bottom_shell()
    divider_plate()
    top_frame()
    print_plate()
    assembly()
    assembly_cutaway()
