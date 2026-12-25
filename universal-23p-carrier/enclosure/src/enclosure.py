"""Parametric support-free PLA enclosure (V3, Concept A) for Seeed Studio XIAO Universal 23P Carrier.

Compact rounded pebble sandwich (64.0 x 60.0 mm, R = 8.5 mm, 2.2 mm palm bevels):
  - Bare body height: 28.0 mm (24.4 mm outer waist, 7.4 mm slimmer than V2).
  - With removable top sensor cap (20.5 mm clear above PCB top surface): 46.2 mm (11.2 mm slimmer than V2).
  - Nearly flush screen: 0.45 mm hairline front lip + 1.5 mm reduced cradle depth so divider_plate
    backs the display solidly with zero touch sink.
  - 3-point clamped divider_plate with raised-free direct seating for 45 x 39 x 6 mm LiPo battery,
    leaving wide continuous -X/+X internal wire corridors into the front wire troughs.
  - Zero-rattle PLA snap architecture: through-wall catch windows + 45-deg ramped hooks + 45-deg
    conical axial rim stop on the lower seam, plus PCB slide-under front hood & rear snap catches.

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
PCB_OFFSET_Y = 2.70  # Balances -Y wire chutes & +Y collar wall within 60 mm outer height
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
SCREEN_T = model.param("screen_t", 10.8, min=8.0, max=14.0, step=0.1, unit="mm")
SCREEN_OUTER_R = 10.0  # Rounded display bezel corner radius
SCREEN_WINDOW_MARGIN = 0.90  # Exposes ~2.3 mm of white bezel around glass, traps screen securely
SCREEN_FIT_CLEARANCE = 0.30  # Per side

BAT_L = model.param("bat_l", 45.0, min=35.0, max=52.0, step=0.1, unit="mm")
BAT_W = model.param("bat_w", 39.0, min=30.0, max=46.0, step=0.1, unit="mm")
BAT_T = model.param("bat_t", 6.0, min=4.0, max=8.5, step=0.1, unit="mm")
BAT_BAY_H = model.param("bat_bay_h", 6.25, min=5.5, max=10.0, step=0.05, unit="mm")
BAT_FIT_CLEARANCE = 0.25  # Per side -> 45.5 x 39.5 mm snug battery pocket
BAT_OFFSET_Y = 0.80  # Balances -Y front wire trough and +Y rear wire trough around battery
DIVIDER_HOLD_CLEARANCE = 0.05  # Vertical clamp clearance from 3 pillars to top_frame

SIDE_PORT_W = model.param("side_port_w", 20.0, min=10.0, max=28.0, step=1.0, unit="mm")
SIDE_PORT_H = model.param("side_port_h", 5.4, min=4.0, max=6.0, step=0.2, unit="mm")

# ---------------------------------------------------------------------------
# Enclosure shell & print-tuning parameters (mm, 0.4 mm nozzle / 0.2 mm layer)
# ---------------------------------------------------------------------------
OUTER_W = 64.0
OUTER_H = 60.0
OUTER_R = 8.5
WALL_BOTTOM_CHAMFER = 2.2  # 45-deg ergonomic palm bevel on sensor_cap roof
BOTTOM_SHELL_CHAMFER = 1.0  # Keeps >= 1.0 mm wall behind 0.45 mm flush screen lip & hides elephant's foot
TOP_RIM_CHAMFER = 0.6

SCREEN_BEZEL_T = 0.45  # Hairline virtually-flush rim (2+ layers at 0.2 mm, DFM OK)
SCREEN_CRADLE_H = 10.90  # Reduced 1.5 mm from V2 so divider_plate backs screen against touch sink
DIVIDER_T = 1.00  # Rigid insulating plate separating screen back and LiPo battery
DIVIDER_LEDGE_Z = SCREEN_BEZEL_T + SCREEN_CRADLE_H  # 11.35 mm
BAT_FLOOR_Z = DIVIDER_LEDGE_Z + DIVIDER_T  # 12.35 mm
COLLAR_BASE_Z = BAT_FLOOR_Z + BAT_BAY_H  # 18.60 mm
COLLAR_H = 3.60  # Compact sleeve for positive zero-rattle latch engagement
BOTTOM_SHELL_H = COLLAR_BASE_Z + COLLAR_H  # 22.20 mm

# Seam, shadow gap & 4x positive through-wall snap-lock latches
COLLAR_WALL = 1.8
COLLAR_INNER_W = OUTER_W - 2 * COLLAR_WALL  # 60.4
COLLAR_INNER_H = OUTER_H - 2 * COLLAR_WALL  # 56.4
COLLAR_INNER_R = OUTER_R - COLLAR_WALL  # 6.7
SEAM_CLEARANCE = model.param("seam_clearance", 0.20, min=0.10, max=0.40, step=0.05, unit="mm")
PLUG_W = COLLAR_INNER_W - 2 * SEAM_CLEARANCE  # 60.0
PLUG_H = COLLAR_INNER_H - 2 * SEAM_CLEARANCE  # 56.0
PLUG_R = COLLAR_INNER_R - SEAM_CLEARANCE  # 6.5

PLUG_RIM_CLEARANCE = 0.02  # Radial clearance at Z_local = COLLAR_H before 45-deg conical rim stop
PLUG_STOP_Z = COLLAR_H - (SEAM_CLEARANCE - PLUG_RIM_CLEARANCE)  # 3.42 mm -> seats on 3.60 mm rim
WAIST_FLARE_H = (OUTER_W - PLUG_W) / 2  # 2.00 mm -> exact 45-deg flare (3.42..5.42 mm)

SNAP_X_POSITIONS = (-4.2, 4.2)  # Clustered near flexible midpoint of long walls
SNAP_HOOK_W = 3.6
SNAP_WIN_W = 4.4  # Under 5.0 mm FDM bridge limit -> support-free
SNAP_UNDERCUT = model.param("snap_undercut", 0.70, min=0.35, max=0.90, step=0.05, unit="mm")
SNAP_LOCK_CLEARANCE = 0.02  # Axial clearance below SNAP_WIN_Z1 (2.60 mm) window ceiling
SNAP_WIN_Z0 = 0.70  # Below hook insertion ramp crossing collar inner wall (Z ~ 0.84 mm)
SNAP_WIN_Z1 = 2.60  # Leaves 1.00 mm solid upper bridge beam to COLLAR_H (3.60 mm)

# Upper frame & PCB cradle (local Z = 0 is bottom of top_frame plug)
DECK_FLOOR_T = 1.20
PCB_STANDOFF_H = 2.30  # Clears PCB_PIN_UNDERSIDE (1.40 mm) by 0.90 mm
PCB_BOTTOM_Z_LOCAL = DECK_FLOOR_T + PCB_STANDOFF_H  # 3.50 mm (Z_asm = 22.10 mm)
PCB_TOP_Z_LOCAL = PCB_BOTTOM_Z_LOCAL + PCB_THICK  # 5.10 mm (Z_asm = 23.70 mm)
CAP_SHOULDER_Z = 5.80  # Full-width belt runs 5.42..5.80 mm (Z_asm = 24.40 mm)
TOP_FRAME_H = 9.40  # Upper collar (Z=5.80..9.40, 3.60 mm skirt) -> bare body height 28.00 mm
PCB_POCKET_CLEARANCE = model.param("pcb_clearance", 0.22, min=0.10, max=0.50, step=0.02, unit="mm")

# Removable top sensor cap (prints roof-down at Z=0)
CAP_SKIRT_H = TOP_FRAME_H - CAP_SHOULDER_Z  # 3.60 mm engagement skirt
CAP_ROOF_T = 2.00
PCB_TO_CAP_ROOF = model.param("pcb_to_cap_roof", 20.5, min=14.0, max=30.0, step=0.5, unit="mm")
CAP_TOTAL_H = (PCB_TOP_Z_LOCAL + PCB_TO_CAP_ROOF + CAP_ROOF_T) - CAP_SHOULDER_Z  # 21.80 mm
CAP_SNAP_UNDERCUT = model.param("cap_snap_undercut", 0.60, min=0.35, max=0.85, step=0.05, unit="mm")
CAP_WIN_Z0_LOCAL = 6.80
CAP_WIN_Z1_LOCAL = 8.80
CAP_HOOK_W = 3.6
CAP_WIN_W = 4.4
CAP_SIDE_HOOKS_Y = (-14.5, 17.5)

STANDOFF_OD = 5.2

# Colors (two-tone matte charcoal + warm light gray)
COLOR_BOTTOM = "#2c3038"
COLOR_DIVIDER = "#525866"
COLOR_TOP = "#d8dce2"
COLOR_SCREEN_BODY = "#f4f5f7"
COLOR_SCREEN_GLASS = "#101216"
COLOR_BATTERY = "#b8bec8"

PLA_FDM = plastics.pla(process=fdm(layer_height_mm=0.2))


def extrude_rrect(width: float, height: float, radius: float, z0: float, z1: float) -> bd.Solid:
    """Extrude a centered rounded rectangle vertically from z0 to z1."""
    with bd.BuildPart() as p:
        with bd.BuildSketch(bd.Plane.XY.offset(z0)):
            bd.RectangleRounded(width, height, radius)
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
    """Build the compact lower shell (nearly-flush screen bezel + tight battery bay + locking collar)."""
    scr_pk_w = SCREEN_W + 2 * SCREEN_FIT_CLEARANCE  # 40.6
    scr_pk_h = SCREEN_H + 2 * SCREEN_FIT_CLEARANCE  # 50.6
    scr_pk_r = SCREEN_OUTER_R + SCREEN_FIT_CLEARANCE  # 10.3

    win_w = SCREEN_W - 2 * SCREEN_WINDOW_MARGIN  # 38.2
    win_h = SCREEN_H - 2 * SCREEN_WINDOW_MARGIN  # 48.2
    win_r = SCREEN_OUTER_R - SCREEN_WINDOW_MARGIN  # 9.1

    bat_inner_w = PLUG_W  # 60.0
    bat_inner_h = PLUG_H  # 56.0
    bat_inner_r = PLUG_R  # 6.5

    # Outer envelope with 1.0 mm 45-deg bottom chamfer (preserves > 1.0 mm wall behind flush lip)
    outer = loft_rrect(
        OUTER_W - 2 * BOTTOM_SHELL_CHAMFER,
        OUTER_H - 2 * BOTTOM_SHELL_CHAMFER,
        OUTER_R - BOTTOM_SHELL_CHAMFER,
        0.0,
        OUTER_W,
        OUTER_H,
        OUTER_R,
        BOTTOM_SHELL_CHAMFER,
    )
    outer += extrude_rrect(OUTER_W, OUTER_H, OUTER_R, BOTTOM_SHELL_CHAMFER, BOTTOM_SHELL_H)

    window_cut = extrude_rrect(win_w, win_h, win_r, -1.0, SCREEN_BEZEL_T + 0.5)
    chamber_cut = extrude_rrect(bat_inner_w, bat_inner_h, bat_inner_r, SCREEN_BEZEL_T, COLLAR_BASE_Z + 0.1)
    collar_cut = extrude_rrect(COLLAR_INNER_W, COLLAR_INNER_H, COLLAR_INNER_R, COLLAR_BASE_Z, BOTTOM_SHELL_H + 1.0)
    body = outer - window_cut - chamber_cut - collar_cut

    # Divider support rails along -X and +X walls (leave Y = [-13.0, +13.0] wide open for cables;
    # 45-degree underside slope ensures zero overhang).
    ledge_depth = 2.4
    for sx in (-1, 1):
        for sy_seg in (-1, 1):
            y_inner = 13.0
            y_outer = bat_inner_h / 2 - 4.5
            seg_len = y_outer - y_inner
            seg_cy = sy_seg * (y_inner + seg_len / 2)
            x_wall = sx * (bat_inner_w / 2 + 0.2)
            x_tip = sx * (bat_inner_w / 2 - ledge_depth)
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

    # Rounded corner screen cradle walls (Z = 0.45..11.35) bridged cleanly to -X/+X walls,
    # leaving Y = [-13.0, +13.0] completely open on both sides for screen cable exit.
    cradle_outer = extrude_rrect(scr_pk_w + 4.4, scr_pk_h + 4.4, scr_pk_r + 2.2, SCREEN_BEZEL_T - 0.05, DIVIDER_LEDGE_Z)
    cradle_inner = extrude_rrect(scr_pk_w, scr_pk_h, scr_pk_r, SCREEN_BEZEL_T - 0.1, DIVIDER_LEDGE_Z + 0.1)
    shell_inner_clip = extrude_rrect(bat_inner_w + 0.4, bat_inner_h + 0.4, bat_inner_r, SCREEN_BEZEL_T - 0.05, DIVIDER_LEDGE_Z)

    side_slot_cut = bd.Pos(0, 0, (SCREEN_BEZEL_T + DIVIDER_LEDGE_Z) / 2) * bd.Box(
        scr_pk_w + 20.0, 26.0, SCREEN_CRADLE_H + 1.0
    )
    end_trim_cut = bd.Pos(0, 0, (SCREEN_BEZEL_T + DIVIDER_LEDGE_Z) / 2) * bd.Box(
        scr_pk_w - 18.0, scr_pk_h + 10.0, SCREEN_CRADLE_H + 1.0
    )
    corner_cradle = (cradle_outer - cradle_inner - side_slot_cut - end_trim_cut) & shell_inner_clip

    bridge_w = bat_inner_w / 2 - (scr_pk_w / 2) + 2.0
    bridge_box = bd.Box(bridge_w, 10.0, SCREEN_CRADLE_H)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx = sx * ((scr_pk_w / 2 + 1.0 + bat_inner_w / 2) / 2)
            cy = sy * 19.5
            rib = (bd.Pos(cx, cy, SCREEN_BEZEL_T + SCREEN_CRADLE_H / 2) * bridge_box) - cradle_inner
            body = body + (rib & shell_inner_clip)
    body = body + corner_cradle
    body = body - window_cut

    # 4x through-wall rectangular catch windows on +Y / -Y collars (4.4 x 1.9 mm, support-free bridge)
    win_z_mid = COLLAR_BASE_Z + (SNAP_WIN_Z0 + SNAP_WIN_Z1) / 2.0
    win_h_snap = SNAP_WIN_Z1 - SNAP_WIN_Z0
    for sy in (-1, 1):
        for sx in SNAP_X_POSITIONS:
            catch = bd.Pos(sx, sy * (COLLAR_INNER_H / 2 + COLLAR_WALL / 2), win_z_mid) * bd.Box(
                SNAP_WIN_W, COLLAR_WALL + 1.6, win_h_snap
            )
            body = body - catch

    # Clean closed horizontal rectangular port on +X wall (20.0 x 5.4 mm, keeps upper rim unbroken)
    side_port = bd.Pos(OUTER_W / 2 - 1.0, 0.0, BAT_FLOOR_Z + BAT_BAY_H / 2.0) * bd.Box(
        6.0, SIDE_PORT_W, SIDE_PORT_H
    )
    body = body - side_port

    # Discreet thumbnail pry notch on +Y outer rim (leaves 0.9 mm solid inner collar wall)
    pry_notch = bd.Pos(16.0, OUTER_H / 2 - 0.1, BOTTOM_SHELL_H) * bd.Box(9.0, 1.8, 2.0)
    body = body - pry_notch

    part = bd.Part(body.solid().wrapped)
    part.label = "bottom_shell"
    part.color = COLOR_BOTTOM
    part.material = PLA_FDM
    return part


def build_divider_plate() -> bd.Part:
    """Build the 3-point clamped divider tray backing the screen directly and cradling the 45 x 39 x 6 mm battery."""
    plate_w = COLLAR_INNER_W - 0.9  # 59.50 (0.25 mm/side slip fit inside 60.0 chamber)
    plate_h = COLLAR_INNER_H - 0.9  # 55.50 (0.25 mm/side slip fit inside 56.0 chamber)
    plate_r = PLUG_R - 0.25  # 6.25

    total_cavity_h = COLLAR_BASE_Z - DIVIDER_LEDGE_Z  # 7.25 mm
    pillar_top_z = total_cavity_h - DIVIDER_HOLD_CLEARANCE  # 7.20 mm
    rib_top_z = min(DIVIDER_T + BAT_T - 0.8, pillar_top_z - 1.0)  # 6.20 mm

    bat_hx = BAT_L / 2 + BAT_FIT_CLEARANCE  # 22.75
    bat_hy = BAT_W / 2 + BAT_FIT_CLEARANCE  # 19.75
    rib_t = 1.6
    rx_side_t = 1.4  # Raised rear X-stops act as left/right clamp pillars while opening side corridors
    rx_bot_t = 1.2  # Compact front X-stops leave >= 6.05 mm corner wire corridors on both sides

    plate = extrude_rrect(plate_w, plate_h, plate_r, 0.0, DIVIDER_T)

    # Wide side cable pass-through cutouts on -X and +X (6.95 x 26.0 mm open channels inside shell)
    notch_inner_x = bat_hx + 0.05  # 22.80
    notch_w = plate_w / 2 - notch_inner_x + 1.0
    notch_len = 26.0
    for sx in (-1, 1):
        notch = bd.Pos(sx * (notch_inner_x + notch_w / 2), 0.0, DIVIDER_T / 2) * bd.Box(
            notch_w, notch_len, DIVIDER_T + 1.0
        )
        plate = plate - notch

    # 4-corner L-retaining walls lock battery in +X/-X/+Y/-Y with wide wire openings on all 4 edges.
    # 4-point hold-down pillars (raised rear rx_top pair + front-center + back-center pillars) kiss
    # top_frame underside at Z_asm = 18.55 mm while leaving both -X/+X side wire highways unobstructed.
    y_top_outer = BAT_OFFSET_Y + bat_hy + rib_t  # +22.15
    y_top_inner = 15.50  # 2.5 mm clear of Y = +13.0 side notch
    len_top = y_top_outer - y_top_inner

    y_bot_outer = BAT_OFFSET_Y - bat_hy - rib_t  # -20.55
    y_bot_inner = -16.55
    len_bot = y_bot_inner - y_bot_outer

    rib_len_x = 8.0  # Leaves wide central wire exits on both -Y and +Y edges

    for sx in (-1, 1):
        ry_top = bd.Pos(
            sx * (bat_hx + rx_side_t - rib_len_x / 2),
            BAT_OFFSET_Y + bat_hy + rib_t / 2,
            rib_top_z / 2,
        ) * bd.Box(rib_len_x, rib_t, rib_top_z)
        ry_bot = bd.Pos(
            sx * (bat_hx + rx_bot_t - rib_len_x / 2),
            BAT_OFFSET_Y - bat_hy - rib_t / 2,
            rib_top_z / 2,
        ) * bd.Box(rib_len_x, rib_t, rib_top_z)
        rx_top = bd.Pos(
            sx * (bat_hx + rx_side_t / 2),
            (y_top_inner + y_top_outer) / 2,
            pillar_top_z / 2,
        ) * bd.Box(rx_side_t, len_top, pillar_top_z)
        rx_bot = bd.Pos(
            sx * (bat_hx + rx_bot_t / 2),
            (y_bot_outer + y_bot_inner) / 2,
            rib_top_z / 2,
        ) * bd.Box(rx_bot_t, len_bot, rib_top_z)
        plate = plate + ry_top + ry_bot + rx_top + rx_bot

    # Front-center hold-down pillar between bat_slot (X <= -11.5) and scr_slot (X >= +8.5)
    pil_front = bd.Pos(-1.0, -24.40, pillar_top_z / 2) * bd.Box(11.0, 3.6, pillar_top_z)
    # Back-center hold-down pillar between rear_slot_l (X <= -9.5) and rear_slot_r (X >= +9.5)
    pil_back = bd.Pos(0.0, 24.50, pillar_top_z / 2) * bd.Box(11.0, 3.4, pillar_top_z)
    plate = plate + pil_front + pil_back

    part = bd.Part(plate.solid().wrapped)
    part.label = "divider_plate"
    part.color = COLOR_DIVIDER
    part.material = PLA_FDM
    return part


def build_top_frame() -> bd.Part:
    """Build the slim upper PCB cradle frame with positive locks, wire chutes & tool-free retention."""
    # Lower mating plug (0.0..3.42 mm) with 0.8 mm 45-degree lead-in chamfer
    plug = loft_rrect(
        PLUG_W - 1.6,
        PLUG_H - 1.6,
        PLUG_R - 0.8,
        0.0,
        PLUG_W,
        PLUG_H,
        PLUG_R,
        0.8,
    )
    plug += extrude_rrect(PLUG_W, PLUG_H, PLUG_R, 0.8, PLUG_STOP_Z)

    # Self-supporting 45-deg conical rim stop & waist flare (3.42..5.42 mm)
    waist = loft_rrect(
        PLUG_W,
        PLUG_H,
        PLUG_R,
        PLUG_STOP_Z,
        OUTER_W,
        OUTER_H,
        OUTER_R,
        PLUG_STOP_Z + WAIST_FLARE_H,
    )

    # Full-width belt (5.42..5.80 mm), then stepped upper collar (60.0 x 56.0, 5.80..9.40 mm)
    belt = extrude_rrect(OUTER_W, OUTER_H, OUTER_R, PLUG_STOP_Z + WAIST_FLARE_H, CAP_SHOULDER_Z)
    upper_step = extrude_rrect(PLUG_W, PLUG_H, PLUG_R, CAP_SHOULDER_Z, TOP_FRAME_H - TOP_RIM_CHAMFER)
    upper_step += loft_rrect(
        PLUG_W,
        PLUG_H,
        PLUG_R,
        TOP_FRAME_H - TOP_RIM_CHAMFER,
        PLUG_W - 2 * TOP_RIM_CHAMFER,
        PLUG_H - 2 * TOP_RIM_CHAMFER,
        PLUG_R - TOP_RIM_CHAMFER,
        TOP_FRAME_H,
    )

    outer = plug + waist + belt + upper_step

    # Internal PCB cradle shifted +PCB_OFFSET_Y = +2.70 mm
    under_w = PCB_WIDTH - 1.6  # 52.4
    under_h = PCB_HEIGHT - 1.6  # 44.4
    under_cut = bd.Pos(0.0, PCB_OFFSET_Y, 0.0) * extrude_rrect(
        under_w, under_h, 2.0, DECK_FLOOR_T, PCB_BOTTOM_Z_LOCAL + 0.2
    )

    pocket_w = PCB_WIDTH + 2 * PCB_POCKET_CLEARANCE  # 54.36
    pocket_h = PCB_HEIGHT + 2 * PCB_POCKET_CLEARANCE  # 46.36
    pocket_r = PCB_CORNER_R + PCB_POCKET_CLEARANCE  # 2.18
    pcb_pocket_cut = bd.Pos(0.0, PCB_OFFSET_Y, 0.0) * extrude_rrect(
        pocket_w, pocket_h, pocket_r, PCB_BOTTOM_Z_LOCAL, TOP_FRAME_H + 1.5
    )

    body = outer - under_cut - pcb_pocket_cut

    # 4 flat-topped cylindrical M2.5 corner standoffs (PCB aligns directly via snug pocket walls)
    for hx, hy in MOUNT_HOLES_REL:
        px = hx
        py = hy + PCB_OFFSET_Y
        boss = bd.Pos(px, py, DECK_FLOOR_T) * bd.Cylinder(
            STANDOFF_OD / 2, PCB_STANDOFF_H, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
        )
        body = body + boss

    # Central Ø14 mm finger push-out hole through mid-deck floor
    push_hole = bd.Pos(0.0, PCB_OFFSET_Y, -0.5) * bd.Cylinder(
        7.0, DECK_FLOOR_T + 1.0, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
    )
    body = body - push_hole

    # Full-height open-front U-channels on -Y allow slipping pre-wired harnesses straight in sideways
    u_ch_h = TOP_FRAME_H + 1.5
    bat_slot = bd.Pos(CN_BAT_REL_X, -26.00, u_ch_h / 2 - 0.5) * bd.Box(10.6, 14.0, u_ch_h)
    scr_slot = bd.Pos(16.00, -26.00, u_ch_h / 2 - 0.5) * bd.Box(15.0, 14.0, u_ch_h)
    body = body - bat_slot - scr_slot

    # Two opposite +Y floor pass-throughs paired with open rim slip-in slits and rear flex-arm reliefs
    y_back_wall = PCB_OFFSET_Y + pocket_h / 2  # +25.92
    flex_arm_t = 1.05  # Thin horizontal cantilever arm (~2.5 perimeters at 0.4 mm nozzle)
    rear_floor_h = PCB_BOTTOM_Z_LOCAL + 0.5
    for sx in (-1, 1):
        rear_floor = bd.Pos(sx * 15.10, (19.50 + y_back_wall) / 2, rear_floor_h / 2 - 0.5) * bd.Box(
            11.8, y_back_wall - 19.50, rear_floor_h
        )
        rear_slit = bd.Pos(sx * 19.10, 26.25, u_ch_h / 2 - 0.5) * bd.Box(3.8, 13.5, u_ch_h)
        flex_back_relief = bd.Pos(sx * 13.20, (y_back_wall + flex_arm_t + 33.0) / 2, u_ch_h / 2 - 0.5) * bd.Box(
            8.0, 33.0 - (y_back_wall + flex_arm_t), u_ch_h
        )
        flex_top_trim = bd.Pos(sx * 13.20, (y_back_wall - 0.5 + 33.0) / 2, (7.80 + TOP_FRAME_H + 1.0) / 2) * bd.Box(
            8.0, 33.0 - (y_back_wall - 0.5), TOP_FRAME_H + 1.0 - 7.80
        )
        body = body - rear_floor - rear_slit - flex_back_relief - flex_top_trim

    # Open-top edge cutouts starting above bottom_shell rim (Z >= 3.85 mm) to preserve unbroken seating ring
    xiao_usb_cut = bd.Pos(0.0, OUTER_H / 2 - 2.0, (4.30 + TOP_FRAME_H + 1.0) / 2) * bd.Box(
        15.0, 10.0, TOP_FRAME_H + 1.0 - 4.30
    )
    cut_z0 = 3.85
    left_open_cut = bd.Pos(-OUTER_W / 2 + 2.5, 1.5, (cut_z0 + TOP_FRAME_H + 1.0) / 2) * bd.Box(
        12.0, 25.0, TOP_FRAME_H + 1.0 - cut_z0
    )
    scoop_right = bd.Pos(OUTER_W / 2 - 2.5, 5.0, (cut_z0 + TOP_FRAME_H + 1.0) / 2) * bd.Box(
        12.0, 18.0, TOP_FRAME_H + 1.0 - cut_z0
    )
    usb1_cut = bd.Pos(USB1_REL_X, -OUTER_H / 2 + 5.5, (cut_z0 + TOP_FRAME_H + 1.0) / 2) * bd.Box(
        14.0, 13.0, TOP_FRAME_H + 1.0 - cut_z0
    )
    cn_bat_cut = bd.Pos(CN_BAT_REL_X, -OUTER_H / 2 + 5.5, (cut_z0 + TOP_FRAME_H + 1.0) / 2) * bd.Box(
        10.6, 13.0, TOP_FRAME_H + 1.0 - cut_z0
    )
    led_view_cut = bd.Pos(4.65, -OUTER_H / 2 + 5.5, (PCB_TOP_Z_LOCAL + 0.6 + TOP_FRAME_H + 1.0) / 2) * bd.Box(
        7.7, 13.0, TOP_FRAME_H + 1.0 - (PCB_TOP_Z_LOCAL + 0.6)
    )
    scr_plug_cut = bd.Pos(16.00, -OUTER_H / 2 + 5.5, (cut_z0 + TOP_FRAME_H + 1.0) / 2) * bd.Box(
        15.0, 13.0, TOP_FRAME_H + 1.0 - cut_z0
    )
    body = body - xiao_usb_cut - left_open_cut - scoop_right - usb1_cut - cn_bat_cut - led_view_cut - scr_plug_cut

    # 4x lower positive-locking snap hooks on +Y / -Y plug walls
    hook_tip_y = COLLAR_INNER_H / 2 + SNAP_UNDERCUT  # 28.90
    hook_base_y = PLUG_H / 2 - 0.05  # 27.95
    z_lock = SNAP_WIN_Z1 - SNAP_LOCK_CLEARANCE  # 2.58
    z_top = z_lock + (COLLAR_INNER_H / 2 - hook_base_y)  # 2.83 (45-deg upper retention ramp)
    z_crest_top = z_lock - SNAP_UNDERCUT  # 1.88
    z_crest_bot = 1.50
    z_bot = 0.60
    for sy in (-1, 1):
        h_pts = [
            (sy * hook_base_y, z_bot),
            (sy * hook_tip_y, z_crest_bot),
            (sy * hook_tip_y, z_crest_top),
            (sy * hook_base_y, z_top),
        ]
        for sx in SNAP_X_POSITIONS:
            with bd.BuildPart() as hk:
                with bd.BuildSketch(bd.Plane.YZ.offset(sx)):
                    bd.Polygon(h_pts, align=None)
                bd.extrude(amount=SNAP_HOOK_W / 2, both=True)
            body = body + hk.part

    # 4x upper positive-locking snap hooks on -X / +X stepped collars (engage removable sensor_cap)
    cap_tip_x = COLLAR_INNER_W / 2 + CAP_SNAP_UNDERCUT  # 30.80
    cap_base_x = PLUG_W / 2 - 0.05  # 29.95
    for sx in (-1, 1):
        cap_h_pts_x = [
            (sx * cap_base_x, 6.60),
            (sx * cap_tip_x, 7.50),
            (sx * cap_tip_x, 7.90),
            (sx * cap_base_x, 8.95),
        ]
        for sy_hook in CAP_SIDE_HOOKS_Y:
            with bd.BuildPart() as chk_s:
                with bd.BuildSketch(bd.Plane.XZ.offset(-sy_hook)):
                    bd.Polygon(cap_h_pts_x, align=None)
                bd.extrude(amount=CAP_HOOK_W / 2, both=True)
            body = body + chk_s.part

    # PCB Z-retention system (slide -Y edge under front hood, press +Y edge past horizontal flex arms)
    y_front_wall = PCB_OFFSET_Y - pocket_h / 2  # -20.52
    front_hood_overhang = 1.42  # Reaches Y = -19.10 (1.20 mm over -20.30 PCB edge)
    z_hood_base = PCB_TOP_Z_LOCAL - 0.08  # 5.02 -> Z = 5.20 at Y = -20.30 PCB edge
    z_hood_tip = z_hood_base + front_hood_overhang  # 6.44 (exact 45-deg self-supporting underside)
    front_hood_pts = [
        (y_front_wall - 3.20, z_hood_base),
        (y_front_wall, z_hood_base),
        (y_front_wall + front_hood_overhang, z_hood_tip),
        (y_front_wall + front_hood_overhang, z_hood_tip + 0.50),
        (y_front_wall + 0.15, z_hood_tip + 0.50),
        (y_front_wall - 1.40, PCB_TOP_Z_LOCAL + 0.60),
        (y_front_wall - 3.20, PCB_TOP_Z_LOCAL + 0.60),
    ]
    with bd.BuildPart() as front_hood:
        with bd.BuildSketch(bd.Plane.YZ.offset(4.65)):
            bd.Polygon(front_hood_pts, align=None)
        bd.extrude(amount=7.70 / 2, both=True)
    body = body + front_hood.part

    y_back_root = y_back_wall + 0.55  # Embedded inside 1.05 mm horizontal flex arm without poking through
    back_catch_depth = 0.72  # Reaches Y = +25.20 (0.50 mm nominal overlap on +25.70 PCB edge)
    y_back_tip = y_back_wall - back_catch_depth
    z_catch_base = 5.05  # Z = 5.27 mm at +25.70 PCB edge (accommodates 1.60 +- 0.16 mm FR4)
    z_catch_shoulder = z_catch_base + back_catch_depth  # 5.77 mm (exact 45-deg underside)
    pip_pts = [
        (y_back_root, z_catch_base),
        (y_back_wall, z_catch_base),
        (y_back_tip, z_catch_shoulder),
        (y_back_tip, z_catch_shoulder + 0.40),
        (y_back_wall, 7.60),
        (y_back_root, 7.60),
    ]
    for sx in (-15.6, 15.6):
        with bd.BuildPart() as pip_p:
            with bd.BuildSketch(bd.Plane.YZ.offset(sx)):
                bd.Polygon(pip_pts, align=None)
            bd.extrude(amount=1.4, both=True)
        body = body + pip_p.part

    part = bd.Part(body.solid().wrapped)
    part.label = "top_frame"
    part.color = COLOR_TOP
    part.material = PLA_FDM
    return part


def build_sensor_cap() -> bd.Part:
    """Build the removable top sensor cap in print orientation (roof flat at Z=0).

    Provides 20.5 mm clear height directly above PCB top surface (excluding pin headers),
    5 x 4 Grove-compatible Ø2.7 mm mounting grid, cross-ventilation slots, and port cutouts.
    When assembled, the cap rotates 180 deg about X (y_cap = -y_asm).
    """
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
    outer += extrude_rrect(OUTER_W, OUTER_H, OUTER_R, WALL_BOTTOM_CHAMFER, CAP_TOTAL_H)
    inner_cut = extrude_rrect(COLLAR_INNER_W, COLLAR_INNER_H, COLLAR_INNER_R, CAP_ROOF_T, CAP_TOTAL_H + 1.0)
    body = outer - inner_cut

    # 4x through-wall catch windows matching top_frame's -X / +X upper hooks (y_cap = -y_asm)
    z_cap_0 = CAP_TOTAL_H - (CAP_WIN_Z1_LOCAL - CAP_SHOULDER_Z)  # 18.80
    z_cap_1 = CAP_TOTAL_H - (CAP_WIN_Z0_LOCAL - CAP_SHOULDER_Z)  # 20.70
    z_cap_mid = (z_cap_0 + z_cap_1) / 2.0
    win_h = z_cap_1 - z_cap_0
    for sy_hook in CAP_SIDE_HOOKS_Y:
        for sx in (-1, 1):
            catch_x = bd.Pos(sx * (COLLAR_INNER_W / 2 + COLLAR_WALL / 2), -sy_hook, z_cap_mid) * bd.Box(
                COLLAR_WALL + 1.6, CAP_WIN_W, win_h
            )
            body = body - catch_x

    # Open-rim port cutouts (zero overhangs)
    xiao_cut = bd.Pos(0.0, -(OUTER_H / 2 - 1.0), CAP_TOTAL_H - 2.6 + 0.5) * bd.Box(15.0, 6.0, 6.2)
    usb1_cut = bd.Pos(USB1_REL_X, OUTER_H / 2 - 1.0, CAP_TOTAL_H - 2.6 + 0.5) * bd.Box(14.4, 6.0, 6.2)
    led_cut = bd.Pos(4.65, OUTER_H / 2 - 1.0, CAP_TOTAL_H - 1.3 + 0.5) * bd.Box(7.8, 6.0, 3.6)
    sw1_y_cap = -(SW1_REL_Y + PCB_OFFSET_Y)
    sw1_cut = bd.Pos(-(OUTER_W / 2 - 1.0), sw1_y_cap, CAP_TOTAL_H - 1.4 + 0.5) * bd.Box(6.0, 12.0, 3.8)
    body = body - xiao_cut - usb1_cut - led_cut - sw1_cut

    # 5 x 4 Grove-compatible M2.5 mounting & vent grid on roof (10 mm pitch)
    for gx in (-20.0, -10.0, 0.0, 10.0, 20.0):
        for gy in (-15.0, -5.0, 5.0, 15.0):
            hole = bd.Pos(gx, gy, -0.5) * bd.Cylinder(
                1.35, CAP_ROOF_T + 1.0, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
            )
            body = body - hole

    # Self-supporting 45-deg-capped hexagonal cross-ventilation slots on both -X and +X walls
    vz = 9.5
    vw = 1.0
    vh = 2.8
    for sx in (-1, 1):
        for vy in (-8.0, -3.0, 2.0):
            v_pts = [
                (vy - vw, vz - vh),
                (vy, vz - vh - vw),
                (vy + vw, vz - vh),
                (vy + vw, vz + vh),
                (vy, vz + vh + vw),
                (vy - vw, vz + vh),
            ]
            with bd.BuildPart() as vent:
                with bd.BuildSketch(bd.Plane.YZ.offset(sx * (OUTER_W / 2 - 4.0))):
                    bd.Polygon(v_pts, align=None)
                bd.extrude(amount=sx * 6.0)
            body = body - vent.part

    part = bd.Part(body.solid().wrapped)
    part.label = "sensor_cap"
    part.color = COLOR_BOTTOM
    part.material = PLA_FDM
    return part


def build_screen_dummy() -> bd.Compound:
    """Reference 2.01-inch rounded touchscreen module (40 x 50 x 10.8 mm)."""
    body = extrude_rrect(SCREEN_W, SCREEN_H, SCREEN_OUTER_R, 0.15, SCREEN_T)
    body.label = "ref_screen_shell"
    body.color = COLOR_SCREEN_BODY

    glass = extrude_rrect(SCREEN_W - 6.8, SCREEN_H - 6.8, SCREEN_OUTER_R - 3.4, 0.0, 0.25)
    glass.label = "ref_screen_glass"
    glass.color = COLOR_SCREEN_GLASS

    return bd.Compound(children=[body, glass], label="ref_screen")


def build_battery_dummy() -> bd.Part:
    """Reference 1000 mAh LiPo pouch battery (45 x 39 x 6 mm)."""
    bat = extrude_rrect(BAT_L, BAT_W, 1.5, 0.0, BAT_T)
    bat.label = "ref_battery"
    bat.color = COLOR_BATTERY
    return bat


def load_aligned_pcb() -> bd.Shape:
    """Load the real carrier PCB from cached xbf aligned to the assembly frame."""
    pcb = xbf.read(str(PCB_XBF))
    pcb_z = COLLAR_BASE_Z + PCB_BOTTOM_Z_LOCAL  # 22.10 mm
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
    return build_bottom_shell()


@model
def divider_plate():
    return build_divider_plate()


@model
def top_frame():
    return build_top_frame()


@model
def sensor_cap():
    return build_sensor_cap()


@model
def print_plate():
    """Core 3 printable parts arranged flat on Z=0 with 10 mm spacing."""
    b = bottom_shell().shape
    d = divider_plate().shape
    t = top_frame().shape
    check_enclosure_invariants(b, d, t)

    spacing = 10.0
    b_placed = bd.Pos(0.0, 0.0, 0.0) * b
    b_placed.label = "bottom_shell"
    t_placed = bd.Pos(OUTER_W + spacing, 0.0, 0.0) * t
    t_placed.label = "top_frame"
    d_placed = bd.Pos(-OUTER_W / 2 - spacing - (COLLAR_INNER_W - 0.9) / 2, 0.0, 0.0) * d
    d_placed.label = "divider_plate"

    return bd.Compound(children=[b_placed, d_placed, t_placed], label="xiao_enclosure_plate")


@model
def print_plate_with_cap():
    """All 4 printable parts (including removable 20.5 mm sensor cap) laid flat on a 2x2 Bambu plate."""
    b = bottom_shell().shape
    d = divider_plate().shape
    t = top_frame().shape
    c = sensor_cap().shape
    check_enclosure_invariants(b, d, t)
    assert len(c.solids()) == 1, f"sensor_cap must be 1 solid, got {len(c.solids())}"

    sx, sy = 37.0, 35.0
    b_p = bd.Pos(-sx, -sy, 0.0) * b
    b_p.label = "bottom_shell"
    t_p = bd.Pos(sx, -sy, 0.0) * t
    t_p.label = "top_frame"
    d_p = bd.Pos(-sx, sy, 0.0) * d
    d_p.label = "divider_plate"
    c_p = bd.Pos(sx, sy, 0.0) * c
    c_p.label = "sensor_cap"

    return bd.Compound(children=[b_p, d_p, t_p, c_p], label="xiao_enclosure_full_4part_plate")


@model
def assembly():
    """Assembled V3 enclosure body with real PCB, flush screen and 45 x 39 x 6 mm battery."""
    b = bottom_shell().shape
    d = bd.Pos(0.0, 0.0, DIVIDER_LEDGE_Z) * divider_plate().shape
    d.label = "divider_plate"
    t = bd.Pos(0.0, 0.0, COLLAR_BASE_Z) * top_frame().shape
    t.label = "top_frame"

    scr = bd.Pos(0.0, 0.0, SCREEN_BEZEL_T) * build_screen_dummy()
    bat = bd.Pos(0.0, BAT_OFFSET_Y, BAT_FLOOR_Z + 0.05) * build_battery_dummy()
    pcb = load_aligned_pcb()

    return bd.Compound(children=[b, d, t, scr, bat, pcb], label="xiao_enclosure_assembly")


@model
def assembly_with_cap():
    """Full 4-part assembled V3 enclosure including 20.5 mm clear-height top sensor cap."""
    asm = assembly().shape
    z_cap_top = COLLAR_BASE_Z + CAP_SHOULDER_Z + CAP_TOTAL_H  # 46.20 mm
    cap_placed = bd.Pos(0.0, 0.0, z_cap_top) * bd.Rot(180, 0, 0) * sensor_cap().shape
    cap_placed.label = "sensor_cap"
    return bd.Compound(children=list(asm.children) + [cap_placed], label="xiao_enclosure_with_cap")


@model
def assembly_cutaway():
    """Half-sectioned assembly cut at X=0 to inspect internal stack-up & clearances."""
    asm = assembly().shape
    cut_box = bd.Pos(-50.0, 0.0, 20.0) * bd.Box(100.0, 120.0, 100.0)
    cut_children = []
    for child in asm.children:
        if child.label == "ref_pcb":
            cut_children.append(child)
            continue
        solids = [s - cut_box for s in child.solids() if s.volume > 1e-3]
        if not solids:
            continue
        clipped = bd.Part(solids[0].wrapped) if len(solids) == 1 else bd.Compound(children=solids)
        clipped.label = child.label
        if hasattr(child, "color") and child.color is not None:
            clipped.color = child.color
        cut_children.append(clipped)
    return bd.Compound(children=cut_children, label="xiao_enclosure_cutaway")


@model
def assembly_with_cap_cutaway():
    """Half-sectioned 4-part assembly cut at X=0 to inspect full stack-up & 20.5 mm sensor headroom."""
    asm = assembly_with_cap().shape
    cut_box = bd.Pos(-50.0, 0.0, 30.0) * bd.Box(100.0, 120.0, 120.0)
    cut_children = []
    for child in asm.children:
        if child.label == "ref_pcb":
            cut_children.append(child)
            continue
        solids = [s - cut_box for s in child.solids() if s.volume > 1e-3]
        if not solids:
            continue
        clipped = bd.Part(solids[0].wrapped) if len(solids) == 1 else bd.Compound(children=solids)
        clipped.label = child.label
        if hasattr(child, "color") and child.color is not None:
            clipped.color = child.color
        cut_children.append(clipped)
    return bd.Compound(children=cut_children, label="xiao_enclosure_cap_cutaway")


if __name__ == "__main__":
    bottom_shell()
    divider_plate()
    top_frame()
    sensor_cap()
    print_plate()
    print_plate_with_cap()
    assembly()
    assembly_with_cap()
    assembly_cutaway()
    assembly_with_cap_cutaway()
