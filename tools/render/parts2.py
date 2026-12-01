import sys, math
sys.path.insert(0, "/home/claude/render")
import bpy
from studio import *
from parts import roller, pulley, spring as tension_spring, door_shoe, liner, limit_switch, reed, d_lock
D = math.radians

def curve(name, pts, r, material, closed=False, bezier=True):
    cv = bpy.data.curves.new(name, "CURVE"); cv.dimensions = "3D"; cv.bevel_depth = r; cv.bevel_resolution = 6
    if bezier:
        sp = cv.splines.new("BEZIER"); sp.bezier_points.add(len(pts) - 1)
        for bp, co in zip(sp.bezier_points, pts):
            bp.co = co; bp.handle_left_type = bp.handle_right_type = "AUTO"
    else:
        sp = cv.splines.new("POLY"); sp.points.add(len(pts) - 1)
        for p, co in zip(sp.points, pts): p.co = (*co, 1)
    sp.use_cyclic_u = closed
    ob = bpy.data.objects.new(name, cv); bpy.context.collection.objects.link(ob); cv.materials.append(material)
    return ob

def coil(M, mat_name="rubber", r=0.004, flat=False, loops=4, R0=0.034, z=None):
    """cable coil lying on the floor"""
    for i in range(loops):
        R = R0 + i * r * 2.15
        if flat:
            lathe(f"flat{i}", [(R, 0), (R + 0.0035, 0), (R + 0.0035, 0.024), (R, 0.024)], M[mat_name], segs=96)
        else:
            pts = [(R * math.cos(2 * math.pi * k / 24), R * math.sin(2 * math.pi * k / 24), r) for k in range(24)]
            curve(f"loop{i}", pts, r, M[mat_name], closed=True, bezier=False).data.splines[0].use_smooth = True
    Rl = R0 + (loops - 1) * r * 2.15
    end = curve("end", [(Rl, 0, r if not flat else 0.012), (Rl + 0.03, -0.03, r if not flat else 0.012), (Rl + 0.06, -0.035, r if not flat else 0.012)], r if not flat else 0.003, M[mat_name])
    return Rl

def cores(M, x, y, z, n=5):
    cols = ["red", "green", "blue", "yellow", "nylon", "orange"]
    for i in range(n):
        a = 2 * math.pi * i / n
        cyl(f"core{i}", 0.0011, 0.010, M[cols[i % len(cols)]], loc=(x + 0.006, y + math.cos(a) * 0.0018, z + math.sin(a) * 0.0018), rot=(0, D(90), 0), bevel=0)

def eboxx(M, body, w=0.090, d=0.060, h=0.120):
    return box("box", (w, d, h), M[body], loc=(0, 0, h / 2), bevel=0.004)

# ---------------- models ----------------
def magnet_tray(M):
    box("strip", (0.240, 0.040, 0.003), M["zinc"], loc=(0, 0, 0.0015), rot=(0, 0, D(-15)))
    box("flange", (0.240, 0.003, 0.020), M["zinc"], loc=(0.005, 0.019, 0.010), rot=(0, 0, D(-15)))
    for i in range(7):
        x = -0.096 + i * 0.032
        box(f"slot{i}", (0.016, 0.008, 0.0034), M["black_plastic"], loc=(x * math.cos(D(-15)), x * math.sin(D(-15)), 0.0016), rot=(0, 0, D(-15)), bevel=0.0035)

def scissor_switch(M):
    box("base", (0.090, 0.050, 0.006), M["zinc"], loc=(0, 0.010, 0.003))
    box("body", (0.050, 0.035, 0.045), M["yellow"], loc=(0, 0.012, 0.028), bevel=0.003)
    for s in (-1, 1):
        box(f"arm{s}", (0.070, 0.006, 0.008), M["steel"], loc=(s * 0.022, -0.012, 0.060), rot=(0, D(s * 35), 0), bevel=0.001)
        cyl(f"rol{s}", 0.009, 0.008, M["rubber"], loc=(s * 0.050, -0.012, 0.080), rot=(D(90), 0, 0))
    cyl("pivot", 0.005, 0.014, M["chrome"], loc=(0, -0.012, 0.050), rot=(D(90), 0, 0))

def mechanical_lock(M):
    box("plate", (0.140, 0.005, 0.080), M["zinc"], loc=(0, 0.008, 0.040), bevel=0.001)
    pts = [(0, 0), (0.060, 0), (0.070, 0.010), (0.070, 0.024), (0.058, 0.024), (0.058, 0.012), (0.012, 0.012), (0.012, 0.020), (0, 0.020)]
    extrude("hook", pts, 0.006, M["steel"], loc=(-0.055, -0.002, 0.030))
    cyl("pivot", 0.006, 0.014, M["chrome"], loc=(-0.050, -0.004, 0.040), rot=(D(90), 0, 0))
    cyl("roller", 0.012, 0.010, M["rubber"], loc=(0.035, -0.010, 0.060), rot=(D(90), 0, 0))
    box("arm", (0.006, 0.006, 0.040), M["steel"], loc=(0.035, -0.004, 0.044), bevel=0.0008)
    curve("spr", [(-0.020, -0.004, 0.064), (0.000, -0.006, 0.070), (0.020, -0.004, 0.064)], 0.0012, M["chrome"])
    for x in (-0.060, 0.060):
        cyl(f"s{x}", 0.004, 0.004, M["chrome"], loc=(x, 0.004, 0.012), rot=(D(90), 0, 0))

def gate_lock_roller(M):
    rot = (D(90), 0, 0)
    lathe("tyre", [(0.006, -0.007), (0.014, -0.007), (0.0155, -0.004), (0.0155, 0.004), (0.014, 0.007), (0.006, 0.007)], M["rubber"], loc=(0, 0, 0.0155), rot=rot)
    lathe("brg", [(0.006, 0.0072), (0.0035, 0.0072), (0.0035, -0.0072), (0.006, -0.0072)], M["steel"], loc=(0, 0, 0.0155), rot=rot)
    thread_rod("pin", 0.004, 0.024, 0.0009, M["chrome"], loc=(0, -0.007, 0.0155), rot=rot)
    hexprism("nut", 0.011, 0.005, M["chrome"], loc=(0, -0.026, 0.0155), rot=rot)

def door_drive(M):
    box("base", (0.200, 0.080, 0.005), M["zinc"], loc=(0, 0.010, 0.0025))
    cyl("motor", 0.032, 0.090, M["dark_paint"], loc=(-0.045, 0.000, 0.038), rot=(0, D(90), 0))
    cyl("cap", 0.033, 0.008, M["black_plastic"], loc=(-0.094, 0.000, 0.038), rot=(0, D(90), 0))
    box("gear", (0.050, 0.060, 0.070), M["alu"], loc=(0.025, 0.000, 0.040), bevel=0.004)
    pulley(M, R=0.022, W=0.007) if False else None
    cyl("shaft", 0.005, 0.030, M["chrome"], loc=(0.025, -0.040, 0.050), rot=(D(90), 0, 0))
    cyl("pul", 0.020, 0.014, M["black_plastic"], loc=(0.025, -0.052, 0.050), rot=(D(90), 0, 0))
    box("board", (0.060, 0.050, 0.004), M["pcb"], loc=(0.072, 0.010, 0.012), bevel=0.0006)
    for i in range(6):
        box(f"chip{i}", (0.008, 0.006, 0.004), M["black_plastic"], loc=(0.056 + (i % 3) * 0.014, 0.000 + (i // 3) * 0.016, 0.016), bevel=0.0005)
    curve("wire", [(-0.060, 0.030, 0.050), (0.000, 0.045, 0.060), (0.060, 0.030, 0.016)], 0.002, M["red"])

def round_cable(M):
    Rl = coil(M, "rubber", r=0.004, loops=4)
    cores(M, Rl + 0.06, -0.035, 0.004)

def travelling_cable(M):
    coil(M, "rubber", flat=True, loops=4, R0=0.040)

def wire_rope(M):
    coil(M, "steel", r=0.004, loops=5, R0=0.032)

def osg(M, double=False):
    box("base", (0.140, 0.090, 0.010), M["dark_paint"], loc=(0, 0.010, 0.005), bevel=0.002)
    for x in (-0.045, 0.045):
        box(f"post{x}", (0.012, 0.060, 0.090), M["dark_paint"], loc=(x, 0.010, 0.055), bevel=0.002)
    R = 0.080
    rot = (0, D(90), 0)
    prof = [(0.015, -0.014), (R, -0.014), (R, -0.010), (R - 0.008, -0.004), (R - 0.008, 0.004), (R, 0.010), (R, 0.014), (0.015, 0.014)]
    if double:
        prof = [(0.015, -0.022), (R, -0.022), (R - 0.008, -0.012), (R, -0.003), (R, 0.003), (R - 0.008, 0.012), (R, 0.022), (0.015, 0.022)]
    lathe("sheave", prof, M["yellow"], loc=(0, 0.010, 0.095), rot=rot)
    for i in range(4):
        box(f"fly{i}", (0.004, 0.030, 0.012), M["steel"], loc=(0.016, 0.010 + math.cos(i * 1.57) * 0.040, 0.095 + math.sin(i * 1.57) * 0.040), rot=(i * 1.57, 0, 0), bevel=0.0008)
    cyl("axle", 0.008, 0.120, M["chrome"], loc=(0, 0.010, 0.095), rot=rot)
    box("switch", (0.030, 0.025, 0.040), M["red"], loc=(0.060, -0.040, 0.030), bevel=0.003)

def landing_header(M):
    box("track", (0.400, 0.030, 0.040), M["steel"], loc=(0, 0.010, 0.120), bevel=0.002)
    box("lip", (0.400, 0.008, 0.010), M["chrome"], loc=(0, -0.006, 0.104), bevel=0.001)
    for x in (-0.110, 0.110):
        box(f"hanger{x}", (0.140, 0.006, 0.090), M["zinc"], loc=(x, -0.016, 0.065), bevel=0.0015)
        for dx in (-0.045, 0.045):
            cyl(f"r{x}{dx}", 0.016, 0.010, M["pu"], loc=(x + dx, -0.024, 0.104), rot=(D(90), 0, 0))
            cyl(f"h{x}{dx}", 0.005, 0.014, M["chrome"], loc=(x + dx, -0.024, 0.104), rot=(D(90), 0, 0))
    box("belt", (0.380, 0.004, 0.010), M["rubber"], loc=(0, -0.022, 0.140))

def gate_lock(M):
    box("base", (0.060, 0.030, 0.006), M["zinc"], loc=(0, 0, 0.003))
    cyl("rod", 0.006, 0.300, M["steel"], loc=(0, 0, 0.156))
    box("bracket", (0.040, 0.030, 0.020), M["zinc"], loc=(0, 0, 0.240), bevel=0.0015)
    box("lever", (0.090, 0.008, 0.012), M["steel"], loc=(0.040, -0.016, 0.200), rot=(0, D(-20), 0), bevel=0.001)
    cyl("rol", 0.012, 0.010, M["rubber"], loc=(0.082, -0.020, 0.215), rot=(D(90), 0, 0))
    box("contact", (0.040, 0.030, 0.050), M["black_plastic"], loc=(-0.028, 0.004, 0.120), bevel=0.003)

def pu_bolt_cap(M):
    rot = (0, 0, 0)
    lathe("bush", [(0.004, 0), (0.012, 0), (0.012, 0.010), (0.009, 0.014), (0.009, 0.022), (0.004, 0.022)], M["nylon"], loc=(0, 0, 0), rot=rot)
    lathe("bush2", [(0.004, 0), (0.012, 0), (0.012, 0.010), (0.009, 0.014), (0.009, 0.022), (0.004, 0.022)], M["nylon"], loc=(0.034, -0.010, 0), rot=rot)

def junction_box(M, body="yellow", buttons=True):
    eboxx(M, body)
    box("lid", (0.092, 0.062, 0.006), M[body], loc=(0, 0, 0.122), bevel=0.002)
    if buttons:
        cyl("estop", 0.013, 0.010, M["red"], loc=(0, -0.034, 0.085), rot=(D(90), 0, 0))
        lathe("mush", [(0, 0), (0.016, 0), (0.017, 0.004), (0.012, 0.010), (0, 0.011)], M["red"], loc=(0, -0.039, 0.085), rot=(D(90), 0, 0))
        for x, c in ((-0.022, "green"), (0.022, "blue")):
            cyl(f"b{x}", 0.007, 0.006, M[c], loc=(x, -0.032, 0.045), rot=(D(90), 0, 0))
    cyl("gland", 0.008, 0.012, M["black_plastic"], loc=(0, 0, -0.0))

def fireman(M):
    eboxx(M, "red", w=0.100, d=0.050, h=0.100)
    box("window", (0.060, 0.004, 0.050), M["clear"], loc=(0, -0.026, 0.060), bevel=0.001)
    cyl("key", 0.010, 0.010, M["chrome"], loc=(0, -0.028, 0.022), rot=(D(90), 0, 0))
    box("slot", (0.002, 0.004, 0.010), M["black_plastic"], loc=(0, -0.034, 0.022), bevel=0)

def emergency_alarm(M):
    eboxx(M, "steel", w=0.090, d=0.040, h=0.090)
    for i in range(6):
        for j in range(6):
            cyl(f"h{i}{j}", 0.0025, 0.004, M["black_plastic"], loc=(-0.025 + i * 0.010, -0.0205, 0.020 + j * 0.010), rot=(D(90), 0, 0), bevel=0)
    cyl("btn", 0.008, 0.006, M["yellow"], loc=(0, -0.022, 0.078), rot=(D(90), 0, 0))

def announcer(M):
    eboxx(M, "cream", w=0.110, d=0.035, h=0.080)
    for i in range(7):
        for j in range(4):
            cyl(f"h{i}{j}", 0.0022, 0.004, M["dark_paint"], loc=(-0.030 + i * 0.010, -0.018, 0.024 + j * 0.010), rot=(D(90), 0, 0), bevel=0)

def hooter(M):
    cyl("body", 0.030, 0.050, M["black_plastic"], loc=(0, 0, 0.040), rot=(D(90), 0, 0))
    lathe("horn", [(0.030, 0), (0.026, 0.004), (0.012, 0.010), (0, 0.010)], M["black_plastic"], loc=(0, -0.025, 0.040), rot=(D(90), 0, 0))
    box("bracket", (0.060, 0.050, 0.004), M["steel"], loc=(0, 0, 0.002))
    box("upright", (0.004, 0.030, 0.012), M["steel"], loc=(0, 0, 0.010))

def speaker(M):
    rot = (D(-65), 0, 0)
    lathe("frame", [(0.044, 0), (0.051, 0), (0.051, 0.003), (0.045, 0.004), (0.020, 0.026), (0.016, 0.034), (0, 0.034)], M["brass"], loc=(0, 0, 0.052), rot=rot)
    lathe("cone", [(0.044, 0.0042), (0.020, 0.020), (0.012, 0.022), (0, 0.020)], M["black_plastic"], loc=(0, 0, 0.052), rot=rot)
    lathe("dome", [(0.012, 0.022), (0.006, 0.026), (0, 0.027)], M["black_plastic"], loc=(0, 0, 0.052), rot=rot)

def key_switch(M):
    lathe("bezel", [(0, 0), (0.016, 0), (0.016, 0.004), (0.011, 0.006), (0, 0.006)], M["chrome"], loc=(0, 0, 0.0), rot=(0, 0, 0))
    box("slot", (0.002, 0.008, 0.002), M["black_plastic"], loc=(0, 0, 0.0065), bevel=0)
    for i, x in enumerate((0.040, 0.065)):
        box(f"kb{i}", (0.020, 0.004, 0.022), M["chrome"], loc=(x, -0.010, 0.002), rot=(D(90), 0, D(20)), bevel=0.002)
        box(f"kt{i}", (0.006, 0.002, 0.025), M["chrome"], loc=(x - 0.004, -0.030, 0.002), rot=(D(90), 0, D(20)), bevel=0.0004)

def encoder(M):
    cyl("body", 0.020, 0.030, M["alu"], loc=(0, 0, 0.020), rot=(D(90), 0, 0))
    cyl("shaft", 0.003, 0.015, M["chrome"], loc=(0, -0.022, 0.020), rot=(D(90), 0, 0))
    lathe("flange", [(0, 0), (0.024, 0), (0.024, 0.003), (0, 0.003)], M["alu"], loc=(0, -0.015, 0.020), rot=(D(90), 0, 0))
    curve("cable", [(0, 0.015, 0.020), (0.020, 0.050, 0.008), (0.070, 0.060, 0.003)], 0.0025, M["dark_paint"])

def photoelectric(M):
    pts = [(-0.020, 0), (0.020, 0), (0.020, 0.040), (0.008, 0.040), (0.008, 0.012), (-0.008, 0.012), (-0.008, 0.040), (-0.020, 0.040)]
    extrude("fork", pts, 0.012, M["orange"], rot=(0, 0, D(-25)), bevel=0.0012)
    curve("cable", [(0, 0.006, 0.004), (0.030, 0.040, 0.003), (0.070, 0.040, 0.0025)], 0.0022, M["grey_plastic"])

def lamp_grill(M):
    for i in range(10):
        a = 2 * math.pi * i / 10
        curve(f"w{i}", [(math.cos(a) * 0.040, math.sin(a) * 0.040, 0.0), (math.cos(a) * 0.040, math.sin(a) * 0.040, 0.050), (math.cos(a) * 0.020, math.sin(a) * 0.020, 0.075), (0, 0, 0.080)], 0.0012, M["chrome"])
    for zz, rr in ((0.002, 0.041), (0.030, 0.041), (0.060, 0.034)):
        lathe(f"ring{zz}", [(rr - 0.0012, zz), (rr + 0.0012, zz), (rr + 0.0012, zz + 0.0024), (rr - 0.0012, zz + 0.0024)], M["chrome"], segs=64)

def magnet(M):
    box("mag", (0.040, 0.025, 0.010), M["ferrite"], loc=(0, 0, 0.005), rot=(0, 0, D(-20)), bevel=0.0008)
    box("mag2", (0.040, 0.025, 0.010), M["ferrite"], loc=(0.035, -0.020, 0.005), rot=(0, 0, D(10)), bevel=0.0008)

def weco_sensor(M):
    for x in (-0.020, 0.020):
        box(f"bar{x}", (0.014, 0.010, 0.300), M["black_plastic"], loc=(x, 0, 0.150), rot=(0, 0, D(-15)), bevel=0.002)
        box(f"lens{x}", (0.006, 0.0105, 0.280), M["red_lens"], loc=(x, -0.0004, 0.150), rot=(0, 0, D(-15)), bevel=0.001)

def fan(M):
    cyl("ring", 0.150, 0.040, M["dark_paint"], loc=(0, 0, 0.150), rot=(D(80), 0, 0), bevel=0.002)
    cyl("hole", 0.135, 0.044, M["shadow"], loc=(0, 0, 0.150), rot=(D(80), 0, 0), bevel=0)
    for i in range(5):
        a = 2 * math.pi * i / 5
        box(f"blade{i}", (0.110, 0.004, 0.050), M["grey_plastic"], loc=(math.cos(a) * 0.060, -0.010, 0.150 + math.sin(a) * 0.060), rot=(D(20), -a, 0), bevel=0.004)
    cyl("hub", 0.030, 0.050, M["dark_paint"], loc=(0, -0.004, 0.150), rot=(D(80), 0, 0))
    for rr in (0.050, 0.090, 0.130):
        lathe(f"g{rr}", [(rr - 0.0012, 0), (rr + 0.0012, 0), (rr + 0.0012, 0.0024), (rr - 0.0012, 0.0024)], M["chrome"], segs=96, loc=(0, -0.024, 0.150), rot=(D(80), 0, 0))
    box("foot", (0.160, 0.060, 0.008), M["dark_paint"], loc=(0, 0.010, 0.004))

def blower(M):
    cyl("drum", 0.040, 0.240, M["dark_paint"], loc=(0, 0, 0.042), rot=(0, D(90), D(-15)))
    for i in range(24):
        a = 2 * math.pi * i / 24
        box(f"vane{i}", (0.236, 0.002, 0.012), M["grey_plastic"], loc=(0, math.cos(a) * 0.041 * math.cos(D(-15)), 0.042 + math.sin(a) * 0.041), rot=(a, 0, D(-15)), bevel=0)
    cyl("motor", 0.028, 0.060, M["black_plastic"], loc=(0.150 * math.cos(D(-15)), 0.150 * math.sin(D(-15)), 0.042), rot=(0, D(90), D(-15)))

def grille(M):
    box("frame", (0.160, 0.160, 0.008), M["black_plastic"], loc=(0, 0, 0.004), rot=(0, 0, D(-15)), bevel=0.003)
    for i in range(9):
        y = -0.060 + i * 0.015
        box(f"s{i}", (0.130, 0.004, 0.009), M["grey_plastic"], loc=(-y * math.sin(D(-15)), y * math.cos(D(-15)), 0.0046), rot=(0, 0, D(-15)), bevel=0.001)

def clip_plate(M, mat_name="zinc", holes=2, size=(0.060, 0.025, 0.003), bend=True):
    box("p", size, M[mat_name], loc=(0, 0, size[2] / 2), rot=(0, 0, D(-20)), bevel=0.0008)
    if bend:
        box("tab", (0.015, size[1], 0.020), M[mat_name], loc=(0.028 * math.cos(D(-20)), 0.028 * math.sin(D(-20)), 0.010), rot=(0, 0, D(-20)), bevel=0.0008)
    for i in range(holes):
        x = -0.015 + i * 0.020
        cyl(f"h{i}", 0.0035, size[2] + 0.0006, M["shadow"], loc=(x * math.cos(D(-20)), x * math.sin(D(-20)), size[2] / 2), bevel=0)

def forged_clip(M):
    pts = [(-0.025, 0), (0.025, 0), (0.025, 0.010), (0.008, 0.016), (-0.008, 0.016), (-0.025, 0.010)]
    extrude("clip", pts, 0.030, M["darksteel"], rot=(0, 0, D(-25)), bevel=0.002)
    thread_rod("bolt", 0.006, 0.040, 0.0012, M["chrome"], loc=(0, 0, 0.0))
    hexprism("nut", 0.017, 0.008, M["chrome"], loc=(0, 0, 0.020))

def cable_hanger(M):
    pts = [(-0.040, 0), (0.040, 0), (0.040, 0.030), (0.030, 0.030), (0.030, 0.010), (0.010, 0.010), (0.010, 0.030), (-0.010, 0.030), (-0.010, 0.010), (-0.030, 0.010), (-0.030, 0.030), (-0.040, 0.030)]
    extrude("hanger", pts, 0.030, M["orange"], rot=(0, 0, D(-25)), bevel=0.0015)

def i_bolt(M):
    thread_rod("rod", 0.006, 0.090, 0.0012, M["chrome"], loc=(0, 0, 0.006), rot=(0, D(90), D(-20)))
    lathe("eye", [(0.010, -0.004), (0.016, -0.004), (0.016, 0.004), (0.010, 0.004)], M["chrome"], loc=(-0.012 * math.cos(D(-20)), -0.012 * math.sin(D(-20)), 0.016), rot=(D(90), 0, D(-20)))
    curve("spring", [((0.030 + t * 0.040) * math.cos(D(-20)) - 0.008 * math.sin(D(-20)) * math.cos(t * 50), (0.030 + t * 0.040) * math.sin(D(-20)) + 0.008 * math.cos(D(-20)) * math.cos(t * 50), 0.006 + 0.008 * math.sin(t * 50)) for t in [i / 120 for i in range(121)]], 0.0016, M["steel"], bezier=False)
    hexprism("nut", 0.017, 0.008, M["chrome"], loc=(0.085 * math.cos(D(-20)), 0.085 * math.sin(D(-20)), 0.006), rot=(0, D(90), D(-20)))

def thimble(M):
    pts = []
    for i in range(41):
        t = i / 40 * 2 * math.pi
        pts.append((0.018 * math.sin(t) * (1 - 0.35 * (1 + math.cos(t)) / 2) , 0, 0.022 + 0.022 * math.cos(t)))
    curve("th", pts, 0.004, M["steel"], closed=True, bezier=False).rotation_euler = (0, 0, D(-30))

def bulldog(M):
    for k, x in enumerate((-0.025, 0.025)):
        pts = [(x - 0.010, 0, 0.004), (x - 0.010, 0, 0.030), (x, 0, 0.040), (x + 0.010, 0, 0.030), (x + 0.010, 0, 0.004)]
        curve(f"u{k}", pts, 0.0028, M["steel"])
        box(f"saddle{k}", (0.030, 0.010, 0.008), M["darksteel"], loc=(x, 0, 0.010), bevel=0.001)
        for s in (-1, 1): hexprism(f"n{k}{s}", 0.010, 0.006, M["chrome"], loc=(x + s * 0.010, 0, 0.003))

def rope_clamp(M):
    box("block", (0.080, 0.040, 0.030), M["orange"], loc=(0, 0, 0.015), rot=(0, 0, D(-20)), bevel=0.003)
    for dx in (-0.025, 0, 0.025):
        hexprism(f"b{dx}", 0.013, 0.008, M["chrome"], loc=(dx * math.cos(D(-20)), dx * math.sin(D(-20)), 0.034))

def anchor(M):
    thread_rod("rod", 0.006, 0.100, 0.0012, M["chrome"], loc=(0, 0, 0.007), rot=(0, D(90), D(-20)))
    cyl("sleeve", 0.008, 0.050, M["zinc"], loc=(0.020 * math.cos(D(-20)), 0.020 * math.sin(D(-20)), 0.008), rot=(0, D(90), D(-20)))
    hexprism("nut", 0.017, 0.008, M["chrome"], loc=(0.090 * math.cos(D(-20)), 0.090 * math.sin(D(-20)), 0.008), rot=(0, D(90), D(-20)))
    lathe("washer", [(0.006, 0), (0.014, 0), (0.014, 0.002), (0.006, 0.002)], M["chrome"], loc=(0.082 * math.cos(D(-20)), 0.082 * math.sin(D(-20)), 0.008), rot=(0, D(90), D(-20)))

def pin(M):
    cyl("pin", 0.004, 0.040, M["brass"], loc=(0, 0, 0.004), rot=(0, D(90), D(-20)))
    cyl("head", 0.006, 0.004, M["brass"], loc=(-0.020 * math.cos(D(-20)), -0.020 * math.sin(D(-20)), 0.006), rot=(0, D(90), D(-20)))

def d_lock_rod(M):
    curve("rod", [(-0.080, 0, 0.003), (0.030, 0, 0.003), (0.050, 0.020, 0.003), (0.060, 0.050, 0.003)], 0.0025, M["steel"])
    cyl("tip", 0.006, 0.020, M["black_plastic"], loc=(-0.085, 0, 0.006), rot=(0, D(90), 0))

def buffer_rubber(M):
    lathe("rub", [(0, 0), (0.015, 0), (0.015, 0.012), (0.012, 0.018), (0, 0.019)], M["rubber"])
    thread_rod("stud", 0.004, 0.012, 0.0009, M["chrome"], loc=(0.040, -0.010, 0.004), rot=(0, D(90), 0)) if False else None

def rubber_pad(M):
    box("pad", (0.075, 0.150, 0.025), M["rubber"], loc=(0, 0, 0.0125), rot=(0, 0, D(-25)), bevel=0.003)
    for dy in (-0.045, 0.045):
        cyl(f"h{dy}", 0.006, 0.026, M["shadow"], loc=(-dy * math.sin(D(-25)), dy * math.cos(D(-25)), 0.0125), bevel=0)

def cam_coil(M):
    lathe("coil", [(0.012, 0), (0.030, 0), (0.030, 0.050), (0.012, 0.050)], M["coil_tape"])
    lathe("bob", [(0.010, 0), (0.034, 0), (0.034, 0.004), (0.010, 0.004)], M["black_plastic"])
    lathe("bob2", [(0.010, 0.050), (0.034, 0.050), (0.034, 0.054), (0.010, 0.054)], M["black_plastic"])
    box("label", (0.020, 0.002, 0.022), M["nylon"], loc=(0, -0.030, 0.026), bevel=0)
    for x in (-0.006, 0.006):
        curve(f"lead{x}", [(x, -0.034, 0.050), (x * 3, -0.050, 0.060), (x * 6, -0.070, 0.004)], 0.0011, M["red"])

def trunking(M):
    t, w, h = 0.002, 0.040, 0.035
    pts = [(-w / 2, 0), (w / 2, 0), (w / 2, h), (w / 2 - t, h), (w / 2 - t, t), (-w / 2 + t, t), (-w / 2 + t, h), (-w / 2, h)]
    extrude("trunk", pts, 0.220, M["grey_plastic"], rot=(0, 0, D(-25)), bevel=0.0005)
    box("lid", (0.042, 0.120, 0.003), M["grey_plastic"], loc=(0.040, 0.050, 0.0015), rot=(0, 0, D(-25)), bevel=0.0006)

def v_belt(M):
    lathe("vb", [(0.060, 0), (0.068, 0), (0.066, 0.008), (0.062, 0.008)], M["rubber"], segs=128)

def co_door(M):
    box("panel", (0.120, 0.012, 0.300), M["brushed"], loc=(0, 0, 0.150), rot=(0, 0, D(-25)), bevel=0.0015)
    box("panel2", (0.120, 0.012, 0.300), M["brushed"], loc=(0.118, -0.055, 0.150), rot=(0, 0, D(-25)), bevel=0.0015)

def oil_tank(M):
    box("tank", (0.050, 0.040, 0.070), M["nylon"], loc=(0, 0, 0.035), bevel=0.004)
    cyl("capb", 0.010, 0.010, M["red"], loc=(0, 0, 0.074))
    box("bracket", (0.006, 0.050, 0.090), M["zinc"], loc=(-0.028, 0, 0.045), bevel=0.0008)
    box("felt", (0.020, 0.008, 0.030), M["cream"], loc=(0.020, -0.024, 0.060), bevel=0.001)

def buffer_spring(M):
    box("plate", (0.120, 0.120, 0.010), M["dark_paint"], loc=(0, 0, 0.005), bevel=0.002)
    pts = []
    for i in range(8 * 24 + 1):
        a = 2 * math.pi * i / 24
        pts.append((0.040 * math.cos(a), 0.040 * math.sin(a), 0.015 + 0.130 * i / (8 * 24)))
    curve("coil", pts, 0.0075, M["blackzinc"], bezier=False)
    box("top", (0.090, 0.090, 0.008), M["dark_paint"], loc=(0, 0, 0.150), bevel=0.002)

def door_handle(M):
    curve("h", [(-0.060, 0, 0.004), (-0.055, 0, 0.040), (0.0, 0, 0.050), (0.055, 0, 0.040), (0.060, 0, 0.004)], 0.007, M["blue"])
    for x in (-0.060, 0.060): cyl(f"f{x}", 0.012, 0.006, M["zinc"], loc=(x, 0, 0.003))

def door_key(M):
    box("shaft", (0.090, 0.006, 0.006), M["chrome"], loc=(0, 0, 0.003), rot=(0, 0, D(-20)), bevel=0.0008)
    box("handle", (0.012, 0.050, 0.008), M["black_plastic"], loc=(-0.045 * math.cos(D(-20)), -0.045 * math.sin(D(-20)), 0.004), rot=(0, 0, D(-20)), bevel=0.003)
    cyl("tri", 0.007, 0.012, M["chrome"], loc=(0.050 * math.cos(D(-20)), 0.050 * math.sin(D(-20)), 0.006), rot=(0, D(90), D(-20)), verts=3, bevel=0.0005)

def coupler_clamp(M):
    clip_plate(M, "zinc", holes=2, size=(0.050, 0.020, 0.003))

def hanger_clip(M):
    clip_plate(M, "zinc", holes=1, size=(0.035, 0.015, 0.002))

C = lambda t, dist, elev=24, azim=-35: dict(target=t, dist=dist, elev=elev, azim=azim)
MODELS = {
 "magnet-tray": (magnet_tray, C((0, 0, 0.006), 0.66, 34, -25)),
 "scissor-switch": (scissor_switch, C((0, 0, 0.045), 0.36)),
 "mechanical-lock": (mechanical_lock, C((0, 0, 0.040), 0.40, 18, -28)),
 "gate-lock-roller": (gate_lock_roller, C((0, -0.008, 0.015), 0.16, 20, -40)),
 "door-drive": (door_drive, C((0.005, 0, 0.040), 0.48, 26, -32)),
 "round-cable": (round_cable, C((0.02, -0.01, 0.004), 0.40, 45, -20)),
 "travelling-cable": (travelling_cable, C((0.02, -0.01, 0.010), 0.42, 42, -20)),
 "wire-rope": (wire_rope, C((0.02, -0.01, 0.004), 0.40, 45, -20)),
 "osg": (osg, C((0, 0, 0.085), 0.55, 18, -40)),
 "osg-double-groove": (lambda M: osg(M, True), C((0, 0, 0.085), 0.55, 18, -40)),
 "landing-header": (landing_header, C((0, 0, 0.090), 0.85, 16, -28)),
 "gate-lock": (gate_lock, C((0.010, 0, 0.150), 0.80, 14, -32)),
 "pu-bolt-cap": (pu_bolt_cap, C((0.017, -0.005, 0.010), 0.20, 30, -30)),
 "junction-box": (junction_box, C((0, -0.010, 0.065), 0.45, 20, -30)),
 "pit-switch": (junction_box, C((0, -0.010, 0.065), 0.45, 20, -30)),
 "fireman": (fireman, C((0, -0.010, 0.055), 0.40, 18, -28)),
 "emergency-alarm": (emergency_alarm, C((0, -0.010, 0.048), 0.36, 18, -28)),
 "door-announcer": (announcer, C((0, -0.010, 0.042), 0.36, 18, -28)),
 "hooter": (hooter, C((0, -0.010, 0.040), 0.30, 20, -35)),
 "speaker": (speaker, C((0, 0, 0.050), 0.34, 22, -15)),
 "auto-attendant-lock": (key_switch, C((0.030, -0.010, 0.004), 0.24, 40, -20)),
 "encoder": (encoder, C((0.020, 0.010, 0.016), 0.26, 26, -35)),
 "photoelectric": (photoelectric, C((0.010, 0.010, 0.016), 0.26, 28, -30)),
 "lamp-grill": (lamp_grill, C((0, 0, 0.040), 0.32, 24, -30)),
 "magnet": (magnet, C((0.017, -0.010, 0.005), 0.20, 36, -25)),
 "weco-door-sensor": (weco_sensor, C((0, 0, 0.150), 0.95, 10, -30)),
 "fan": (fan, C((0, 0, 0.140), 0.90, 14, -25)),
 "blower": (blower, C((0.050, -0.012, 0.040), 0.98, 24, -25)),
 "blower-grill": (grille, C((0, 0, 0.004), 0.48, 42, -20)),
 "forged-clip": (forged_clip, C((0, 0, 0.014), 0.22, 30, -30)),
 "cable-hanger": (cable_hanger, C((0, 0, 0.014), 0.28, 30, -30)),
 "i-bolt-thimble": (i_bolt, C((0.030, -0.010, 0.010), 0.30, 34, -25)),
 "thimble": (thimble, C((0, 0, 0.022), 0.22, 20, -30)),
 "bulldog-clip": (bulldog, C((0, 0, 0.020), 0.24, 24, -25)),
 "rope-sturdy-clamp": (rope_clamp, C((0, 0, 0.018), 0.30, 28, -30)),
 "anchor-fastener": (anchor, C((0.040, -0.010, 0.008), 0.30, 30, -25)),
 "rope-lock-pin": (pin, C((0, 0, 0.004), 0.14, 34, -25)),
 "d-lock-rod": (d_lock_rod, C((0, 0.015, 0.004), 0.34, 44, -15)),
 "buffer-rubber": (buffer_rubber, C((0, 0, 0.009), 0.12, 26, -30)),
 "machine-rubber-pad": (rubber_pad, C((0, 0, 0.012), 0.42, 32, -25)),
 "cam-coil": (cam_coil, C((0, -0.010, 0.030), 0.28, 22, -30)),
 "trunking": (trunking, C((0.010, 0.010, 0.012), 0.48, 32, -25)),
 "v-belt": (v_belt, C((0, 0, 0.004), 0.36, 48, -20)),
 "co-door": (co_door, C((0.060, -0.030, 0.150), 0.95, 12, -25)),
 "oil-tank": (oil_tank, C((0, 0, 0.040), 0.34, 22, -35)),
 "buffer-spring": (buffer_spring, C((0, 0, 0.075), 0.65, 16, -30)),
 "door-handle": (door_handle, C((0, 0, 0.025), 0.30, 26, -25)),
 "auto-door-key": (door_key, C((0, 0, 0.005), 0.26, 40, -20)),
 "coupler-lock-clamp": (coupler_clamp, C((0.005, 0, 0.006), 0.18, 34, -25)),
 "hanger-clip": (hanger_clip, C((0.005, 0, 0.006), 0.14, 34, -25)),
 "osg-rubber-roller": (lambda M: roller(M, R=0.030, W=0.012, tyre="rubber", groove=True), C((0, -0.012, 0.03), 0.30, 20, -40)),
 "ms-bearing": (lambda M: roller(M, R=0.025, W=0.010, tyre="steel", groove=True, z=0.025), C((0, -0.012, 0.025), 0.26, 20, -40)),
 "roller": (lambda M: roller(M, R=0.028, W=0.011, tyre="darksteel", groove=True, z=0.028), C((0, -0.012, 0.028), 0.28, 20, -40)),
 "6301-roller": (lambda M: roller(M, R=0.022, W=0.009, tyre="cream", z=0.022), C((0, -0.012, 0.022), 0.24, 20, -40)),
 "escalator-step-roller": (lambda M: roller(M, R=0.035, W=0.0125, tyre="red", z=0.035), C((0, -0.012, 0.035), 0.34, 20, -40)),
 "handrail-roller": (lambda M: roller(M, R=0.030, W=0.020, tyre="rubber"), C((0, -0.015, 0.03), 0.32, 20, -40)),
 "diverter-pulley": (lambda M: roller(M, R=0.045, W=0.014, tyre="yellow", groove=True, z=0.045), C((0, -0.012, 0.045), 0.44, 20, -40)),
 "induction-motor": (lambda M: (pulley(M, R=0.018, W=0.006), None), C((0, 0, 0.02), 0.2)),
}

def induction_motor(M):
    cyl("motor", 0.035, 0.090, M["dark_paint"], loc=(0, 0.010, 0.038), rot=(D(90), 0, 0))
    for i in range(10):
        a = 2 * math.pi * i / 10
        box(f"fin{i}", (0.002, 0.080, 0.008), M["dark_paint"], loc=(math.cos(a) * 0.036, 0.010, 0.038 + math.sin(a) * 0.036), rot=(0, -a, 0), bevel=0)
    cyl("cap", 0.036, 0.008, M["black_plastic"], loc=(0, 0.058, 0.038), rot=(D(90), 0, 0))
    cyl("shaft", 0.005, 0.030, M["chrome"], loc=(0, -0.045, 0.038), rot=(D(90), 0, 0))
    cyl("pul", 0.016, 0.014, M["black_plastic"], loc=(0, -0.055, 0.038), rot=(D(90), 0, 0))
    box("feet", (0.070, 0.070, 0.006), M["dark_paint"], loc=(0, 0.010, 0.003), bevel=0.001)
MODELS["induction-motor"] = (induction_motor, C((0, -0.005, 0.038), 0.34, 22, -40))


# ---------- round 2: distinct shapes ----------
def wheel(M, R, W, tyre, z=None, groove=False, flat=False, bore=True, rot=(D(90), 0, 0), loc=(0, 0, None)):
    z = R if loc[2] is None else loc[2]
    if groove:
        prof = [(R * 0.55, -W), (R, -W), (R, -W * 0.7), (R - W * 0.6, -W * 0.1), (R - W * 0.6, W * 0.1), (R, W * 0.7), (R, W), (R * 0.55, W)]
    elif flat:
        prof = [(R * 0.55, -W), (R - 0.002, -W), (R, -W + 0.002), (R, W - 0.002), (R - 0.002, W), (R * 0.55, W)]
    else:
        prof = [(R * 0.55, -W), (R * 0.8, -W), (R - 0.0015, -W * 0.92), (R, -W * 0.55), (R, W * 0.55), (R - 0.0015, W * 0.92), (R * 0.8, W), (R * 0.55, W)]
    lathe("tyre", prof, M[tyre], loc=(loc[0], loc[1], z), rot=rot)
    ri = R * 0.55
    lathe("hub", [(ri, -W * 0.98), (ri, W * 0.98), (ri * 0.8, W * 0.98), (ri * 0.8, -W * 0.98)], M["steel"], loc=(loc[0], loc[1], z), rot=rot)
    lathe("seal", [(ri * 0.8, W * 0.9), (ri * 0.45, W * 0.9), (ri * 0.45, -W * 0.9), (ri * 0.8, -W * 0.9)], M["black_plastic"], loc=(loc[0], loc[1], z), rot=rot)
    if bore:
        lathe("inner", [(ri * 0.45, W), (ri * 0.28, W), (ri * 0.28, -W), (ri * 0.45, -W)], M["steel"], loc=(loc[0], loc[1], z), rot=rot)

def ecc_roller(M):
    box("bracket", (0.070, 0.004, 0.060), M["zinc"], loc=(0, 0.014, 0.030), bevel=0.001)
    for x in (-0.026, 0.026): box(f"sl{x}", (0.006, 0.0045, 0.018), M["shadow"], loc=(x, 0.014, 0.040), bevel=0.002)
    wheel(M, 0.020, 0.008, "pu", loc=(0.006, 0.0, 0.026))
    lathe("eccbush", [(0, 0), (0.008, 0), (0.008, 0.006), (0, 0.006)], M["brass"], loc=(0.006, -0.008, 0.026), rot=(D(90), 0, 0))
    hexprism("nut", 0.013, 0.006, M["chrome"], loc=(0.006, -0.016, 0.026), rot=(D(90), 0, 0))

def plain_bearing(M):
    rot = (D(80), 0, D(-20)); z = 0.03
    lathe("outer", [(0.024, -0.008), (0.030, -0.008), (0.030, 0.008), (0.024, 0.008)], M["steel"], loc=(0, 0, z), rot=rot)
    lathe("shield", [(0.012, 0.0075), (0.024, 0.0075), (0.024, -0.0075), (0.012, -0.0075)], M["blackzinc"], loc=(0, 0, z), rot=rot)
    lathe("inner", [(0.008, -0.008), (0.012, -0.008), (0.012, 0.008), (0.008, 0.008)], M["steel"], loc=(0, 0, z), rot=rot)

def roller_6301(M):
    wheel(M, 0.022, 0.009, "cream", rot=(D(70), 0, D(-15)), loc=(0, 0, 0.024))

def step_roller(M):
    wheel(M, 0.035, 0.0125, "red", loc=(0, 0, 0.035))
    cyl("axle", 0.006, 0.070, M["chrome"], loc=(0, -0.020, 0.035), rot=(D(90), 0, 0))
    lathe("clip", [(0.006, 0), (0.010, 0), (0.010, 0.002), (0.006, 0.002)], M["blackzinc"], loc=(0, -0.052, 0.035), rot=(D(90), 0, 0))

def handrail_roller(M):
    cyl("shaft", 0.006, 0.160, M["chrome"], loc=(0, 0, 0.032), rot=(0, D(90), D(-20)))
    for dx in (-0.045, 0, 0.045):
        wheel(M, 0.030, 0.012, "rubber", flat=True, rot=(0, D(90), D(-20)), loc=(dx * math.cos(D(-20)), dx * math.sin(D(-20)), 0.032))

def osg_rubber_roller(M):
    wheel(M, 0.035, 0.010, "rubber", groove=True, rot=(D(75), 0, D(-10)), loc=(0, 0, 0.036))
    cyl("pin", 0.006, 0.040, M["chrome"], loc=(0, -0.010, 0.036), rot=(D(75), 0, D(-10)))

def gate_roller(M):
    wheel(M, 0.024, 0.008, "darksteel", groove=True, loc=(0, 0, 0.040), rot=(0, 0, 0))
    thread_rod("bolt", 0.006, 0.050, 0.0012, M["chrome"], loc=(0, 0, 0.012), rot=(0, 0, 0))
    hexprism("head", 0.016, 0.007, M["chrome"], loc=(0, 0, 0.060))
    hexprism("nut", 0.016, 0.007, M["chrome"], loc=(0, 0, 0.022))

def door_shoe2(M):
    # L-shaped steel bracket on top, black nylon gib block sliding in the sill below
    box("top", (0.080, 0.035, 0.004), M["darksteel"], loc=(0, 0.004, 0.046), bevel=0.0008)
    box("upright", (0.080, 0.004, 0.030), M["darksteel"], loc=(0, 0.020, 0.062), bevel=0.0008)
    for x in (-0.025, 0.025):
        hexprism(f"b{x}", 0.012, 0.005, M["chrome"], loc=(x, 0.004, 0.0505))
        cyl(f"h{x}", 0.004, 0.005, M["shadow"], loc=(x, 0.023, 0.066), rot=(D(90), 0, 0), bevel=0)
    box("gib", (0.075, 0.010, 0.040), M["nylon_blue"], loc=(0, 0.0, 0.024), bevel=0.003)
    box("gib_base", (0.080, 0.012, 0.006), M["nylon_blue"], loc=(0, 0.0, 0.004), bevel=0.002)

def pit_switch(M):
    box("box", (0.070, 0.050, 0.070), M["yellow"], loc=(0, 0, 0.035), bevel=0.004)
    lathe("guard", [(0.020, 0), (0.024, 0), (0.024, 0.012), (0.020, 0.012)], M["yellow"], loc=(0, -0.025, 0.040), rot=(D(90), 0, 0))
    lathe("mush", [(0, 0), (0.019, 0), (0.020, 0.006), (0.014, 0.014), (0, 0.015)], M["red"], loc=(0, -0.030, 0.040), rot=(D(90), 0, 0))
    box("label", (0.040, 0.002, 0.008), M["black_plastic"], loc=(0, -0.026, 0.008), bevel=0)

def osg_double(M):
    box("base", (0.160, 0.100, 0.010), M["dark_paint"], loc=(0, 0, 0.005), bevel=0.002)
    for x in (-0.055, 0.055): box(f"post{x}", (0.012, 0.050, 0.100), M["blue"], loc=(x, 0, 0.055), bevel=0.002)
    R = 0.075; rot = (0, D(90), 0)
    prof = [(0.015, -0.030), (R, -0.030), (R - 0.010, -0.018), (R, -0.006), (R, 0.006), (R - 0.010, 0.018), (R, 0.030), (0.015, 0.030)]
    lathe("sheave", prof, M["steel"], loc=(0, 0, 0.100), rot=rot)
    cyl("axle", 0.008, 0.130, M["chrome"], loc=(0, 0, 0.100), rot=rot)
    for z0 in (-0.018, 0.018):
        lathe(f"rope{z0}", [(R - 0.010, z0 - 0.004), (R - 0.004, z0 - 0.004), (R - 0.004, z0 + 0.004), (R - 0.010, z0 + 0.004)], M["darksteel"], loc=(0, 0, 0.100), rot=rot)

def hanger_clip2(M):
    pts = [(-0.020, 0, 0.003), (0.015, 0, 0.003), (0.022, 0, 0.010), (0.015, 0, 0.018), (-0.010, 0, 0.018), (-0.016, 0, 0.012)]
    curve("clip", pts, 0.0018, M["blackzinc"]).rotation_euler = (0, 0, D(-25))
    curve("clip2", [(p[0] + 0.030, p[1] - 0.025, p[2]) for p in pts], 0.0018, M["blackzinc"]).rotation_euler = (0, 0, D(15))

def co_door2(M):
    for i, x in enumerate((-0.062, 0.062)):
        box(f"p{i}", (0.120, 0.010, 0.300), M["brushed_dark"], loc=(x, 0, 0.152), bevel=0.0015)
    box("gap", (0.004, 0.011, 0.300), M["shadow"], loc=(0, 0, 0.152), bevel=0)
    box("sill", (0.270, 0.040, 0.006), M["alu"], loc=(0, -0.005, 0.003), bevel=0.001)
    box("frame", (0.270, 0.020, 0.012), M["blackzinc"], loc=(0, 0.002, 0.308), bevel=0.001)

def blower2(M):
    pts = [(-0.040, 0), (0.040, 0), (0.040, 0.060), (0.010, 0.080), (-0.040, 0.080)]
    extrude("housing", pts, 0.220, M["dark_paint"], rot=(0, 0, D(-20)), bevel=0.002)
    box("outlet", (0.020, 0.200, 0.040), M["shadow"], loc=(0.040 * math.cos(D(-20)) + 0.001, 0.040 * math.sin(D(-20)), 0.030), rot=(0, 0, D(-20)), bevel=0)
    cyl("motor", 0.030, 0.050, M["black_plastic"], loc=(0.130 * math.sin(D(20)), -0.130 * math.cos(D(20)), 0.040), rot=(D(90), 0, D(-20)))

def limit2(M):
    box("body", (0.032, 0.032, 0.060), M["blue"], loc=(0, 0, 0.030), bevel=0.002)
    box("head", (0.032, 0.032, 0.014), M["dark_paint"], loc=(0, 0, 0.067), bevel=0.002)
    cyl("shaft", 0.005, 0.010, M["chrome"], loc=(0, -0.020, 0.067), rot=(D(90), 0, 0))
    box("lever", (0.008, 0.004, 0.050), M["darksteel"], loc=(0, -0.027, 0.088), bevel=0.001)
    cyl("roller", 0.011, 0.009, M["rubber"], loc=(0, -0.027, 0.112), rot=(D(90), 0, 0))
    cyl("gland", 0.007, 0.012, M["black_plastic"], loc=(0, 0, -0.0))

def gate_lock2(M):
    box("plate", (0.080, 0.006, 0.160), M["blackzinc"], loc=(0, 0.010, 0.080), bevel=0.001)
    cyl("rod", 0.007, 0.160, M["darksteel"], loc=(-0.020, -0.004, 0.090))
    box("lever", (0.070, 0.008, 0.012), M["darksteel"], loc=(0.010, -0.010, 0.140), rot=(0, D(-20), 0), bevel=0.001)
    cyl("rol", 0.012, 0.010, M["rubber"], loc=(0.042, -0.016, 0.152), rot=(D(90), 0, 0))
    box("contact", (0.035, 0.025, 0.045), M["red"], loc=(0.020, -0.006, 0.060), bevel=0.003)
    for zz in (0.020, 0.140): cyl(f"s{zz}", 0.004, 0.004, M["chrome"], loc=(-0.030, 0.006, zz), rot=(D(90), 0, 0))

def key_switch2(M):
    box("face", (0.050, 0.008, 0.070), M["black_plastic"], loc=(0, 0, 0.035), bevel=0.002)
    lathe("bezel", [(0, 0), (0.012, 0), (0.012, 0.004), (0.008, 0.006), (0, 0.006)], M["chrome"], loc=(0, -0.004, 0.040), rot=(D(90), 0, 0))
    box("key", (0.016, 0.003, 0.022), M["brass"], loc=(0, -0.012, 0.040), bevel=0.002)

def d_lock_rod2(M):
    curve("rod", [(-0.080, 0, 0.004), (0.030, 0, 0.004), (0.050, 0.020, 0.004), (0.060, 0.050, 0.004)], 0.0035, M["darksteel"])
    cyl("tip", 0.008, 0.026, M["red"], loc=(-0.090, 0, 0.008), rot=(0, D(90), 0))

def anchor2(M):
    thread_rod("rod", 0.006, 0.100, 0.0012, M["darksteel"], loc=(0, 0, 0.007), rot=(0, D(90), D(-20)))
    cyl("sleeve", 0.008, 0.050, M["zinc"], loc=(0.020 * math.cos(D(-20)), 0.020 * math.sin(D(-20)), 0.008), rot=(0, D(90), D(-20)))
    hexprism("nut", 0.017, 0.008, M["darksteel"], loc=(0.090 * math.cos(D(-20)), 0.090 * math.sin(D(-20)), 0.008), rot=(0, D(90), D(-20)))

MODELS.update({
 "eccentric-roller": (ecc_roller, C((0.003, 0, 0.030), 0.24, 20, -35)),
 "ms-bearing": (plain_bearing, C((0, 0, 0.030), 0.22, 22, -30)),
 "6301-roller": (roller_6301, C((0, 0, 0.024), 0.20, 24, -30)),
 "escalator-step-roller": (step_roller, C((0, -0.015, 0.035), 0.34, 20, -50)),
 "handrail-roller": (handrail_roller, C((0, 0, 0.032), 0.42, 22, -35)),
 "osg-rubber-roller": (osg_rubber_roller, C((0, -0.005, 0.036), 0.26, 18, -25)),
 "roller": (gate_roller, C((0, 0, 0.038), 0.26, 22, -35)),
 "door-shoe": (door_shoe2, C((0, 0, 0.040), 0.30, 18, -32)),
 "pit-switch": (pit_switch, C((0, -0.010, 0.040), 0.30, 18, -30)),
 "osg-double-groove": (osg_double, C((0, 0, 0.085), 0.55, 18, -55)),
 "hanger-clip": (hanger_clip2, C((0.015, -0.010, 0.010), 0.18, 34, -25)),
 "co-door": (co_door2, C((0, 0, 0.155), 0.95, 10, -28)),
 "blower": (blower2, C((0.020, -0.040, 0.040), 0.62, 26, -30)),
 "limit-switch": (limit2, C((0, -0.01, 0.060), 0.36, 16, -35)),
 "gate-lock": (gate_lock2, C((0.010, 0, 0.085), 0.50, 14, -32)),
 "auto-attendant-lock": (key_switch2, C((0, -0.005, 0.038), 0.24, 16, -28)),
 "d-lock-rod": (d_lock_rod2, C((-0.010, 0.015, 0.004), 0.36, 44, -15)),
 "anchor-fastener": (anchor2, C((0.040, -0.010, 0.008), 0.30, 30, -25)),
})

if __name__ == "__main__":
    kind = sys.argv[-2]; out = sys.argv[-1]
    reset(); M = materials()
    for k, v in {"dark_paint": ((0.12, 0.13, 0.14), 0.2, 0.45), "cream": ((0.86, 0.82, 0.72), 0, 0.45), "alu": ((0.62, 0.64, 0.67), 1, 0.38),
                 "grey_plastic": ((0.35, 0.36, 0.38), 0, 0.45), "blackzinc": ((0.06, 0.06, 0.065), 0.8, 0.35), "darksteel": ((0.45, 0.46, 0.48), 1, 0.3),
                 "green": ((0.05, 0.45, 0.12), 0, 0.4), "blue": ((0.06, 0.25, 0.65), 0, 0.4), "pcb": ((0.05, 0.32, 0.12), 0, 0.5),
                 "ferrite": ((0.05, 0.05, 0.055), 0.2, 0.6), "red_lens": ((0.35, 0.02, 0.02), 0, 0.2), "shadow": ((0.02, 0.02, 0.02), 0, 0.9),
                 "coil_tape": ((0.55, 0.32, 0.12), 0, 0.5), "brushed": ((0.70, 0.71, 0.72), 1, 0.32), "brushed_dark": ((0.42, 0.43, 0.45), 1, 0.3), "nylon_blue": ((0.08, 0.22, 0.55), 0, 0.4)}.items():
        M[k] = mat(k, *v)
    build, cam = MODELS[kind]
    build(M); studio(**cam)
    render(out)
