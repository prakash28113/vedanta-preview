import sys, math
sys.path.insert(0, "/home/claude/render")
import bpy
from studio import *
D = math.radians

def roller(M, R=0.030, W=0.012, tyre="pu", ecc=False, groove=False, z=None):
    rot = (D(90), 0, 0); z = R if z is None else z
    if groove:   # grooved rope pulley: V-groove in the rim
        prof = [(0.0205, -W), (R, -W), (R, -W * 0.7), (R - 0.006, -W * 0.15), (R - 0.006, W * 0.15), (R, W * 0.7), (R, W), (0.0205, W)]
    else:
        prof = [(0.0205, -W), (0.024, -W), (R - 0.0015, -W * 0.92), (R, -W * 0.55), (R, W * 0.55), (R - 0.0015, W * 0.92), (0.024, W), (0.0205, W)]
    lathe("tyre", prof, M[tyre], loc=(0, 0, z), rot=rot)
    lathe("outer", [(0.0205, -W * 0.98), (0.0205, W * 0.98)], M["steel"], loc=(0, 0, z), rot=rot)
    lathe("race", [(0.0205, W * 0.98), (0.017, W * 0.98), (0.017, W * 0.9)], M["steel"], loc=(0, 0, z), rot=rot)
    lathe("seal", [(0.017, W * 0.9), (0.0105, W * 0.9)], M["black_plastic"], loc=(0, 0, z), rot=rot)
    lathe("inner", [(0.0105, W * 0.95), (0.0062, W * 0.95), (0.0062, -W * 0.95), (0.0105, -W * 0.95)], M["steel"], loc=(0, 0, z), rot=rot)
    off = 0.0045 if ecc else 0
    if ecc:   # eccentric bush
        lathe("ecc", [(0, 0), (0.0095, 0), (0.0095, 0.006), (0, 0.006)], M["chrome"], loc=(0, -W * 0.95, z), rot=rot)
    thread_rod("stud", 0.006, 0.030, 0.0012, M["chrome"], loc=(off, -W * 0.95, z + off), rot=rot)
    hexprism("collar", 0.019, 0.006, M["chrome"], loc=(off, -W - 0.002 - (0.006 if ecc else 0), z + off), rot=rot)
    lathe("washer", [(0.0062, 0), (0.0115, 0), (0.0115, 0.0016), (0.0062, 0.0016)], M["chrome"], loc=(off, -W - 0.017, z + off), rot=rot)
    hexprism("nut", 0.017, 0.0075, M["chrome"], loc=(off, -W - 0.023, z + off), rot=rot)

def door_shoe(M, body="cream"):
    box("plate", (0.090, 0.030, 0.004), M["steel"], loc=(0, 0, 0.026))
    for x in (-0.032, 0.032):
        box(f"slot{x}", (0.012, 0.007, 0.0045), M["black_plastic"], loc=(x, 0, 0.0262), bevel=0.0025)
        hexprism(f"bolt{x}", 0.010, 0.004, M["chrome"], loc=(x, 0, 0.0305))
    box("block", (0.070, 0.012, 0.022), M[body], loc=(0, 0, 0.013), bevel=0.0025)
    box("core", (0.040, 0.0125, 0.008), M["steel"], loc=(0, 0, 0.020), bevel=0.0008)

def liner(M, color="yellow"):
    t, w, h = 0.003, 0.022, 0.018
    pts = [(-w/2, 0), (w/2, 0), (w/2, h), (w/2 - t, h), (w/2 - t, t), (-w/2 + t, t), (-w/2 + t, h), (-w/2, h)]
    extrude("liner", pts, 0.110, M[color], rot=(0, 0, D(-25)))

def guide_shoe(M):
    box("base", (0.130, 0.060, 0.008), M["dark_paint"], loc=(0, 0, 0.004))
    for x in (-0.050, 0.050):
        box(f"slot{x}", (0.010, 0.022, 0.0085), M["black_plastic"], loc=(x, 0, 0.0042), bevel=0.004)
    # cast holder with U opening facing camera
    pts = [(-0.035, 0), (0.035, 0), (0.035, 0.070), (0.012, 0.070), (0.012, 0.020), (-0.012, 0.020), (-0.012, 0.070), (-0.035, 0.070)]
    extrude("holder", pts, 0.050, M["dark_paint"], loc=(0, 0, 0.008), rot=(0, 0, 0), bevel=0.002)
    t = 0.003
    lp = [(-0.012, 0.020), (0.012, 0.020), (0.012, 0.070), (0.012 - t, 0.070), (0.012 - t, 0.020 + t), (-0.012 + t, 0.020 + t), (-0.012 + t, 0.070), (-0.012, 0.070)]
    extrude("liner", lp, 0.052, M["yellow"], loc=(0, 0, 0.008))
    thread_rod("stud", 0.005, 0.030, 0.0012, M["chrome"], loc=(0, 0.032, 0.035), rot=(D(-90), 0, 0))
    hexprism("nut", 0.014, 0.006, M["chrome"], loc=(0, 0.045, 0.035), rot=(D(90), 0, 0))

def contact_switch(M):
    box("base", (0.050, 0.030, 0.008), M["black_plastic"], loc=(0, 0.015, 0.004))
    box("body", (0.046, 0.026, 0.020), M["clear"], loc=(0, 0.015, 0.018), bevel=0.002)
    for x in (-0.012, 0.012):
        box(f"contact{x}", (0.008, 0.010, 0.012), M["chrome"], loc=(x, 0.012, 0.018), bevel=0.0008)
    # contact blade (bridge) floating in front
    pts = [(-0.020, 0), (0.020, 0), (0.020, 0.004), (0.004, 0.004), (0.004, 0.026), (-0.004, 0.026), (-0.004, 0.004), (-0.020, 0.004)]
    extrude("blade", pts, 0.010, M["black_plastic"], loc=(0, -0.035, 0.002))
    for x in (-0.015, 0.015):
        box(f"bridge{x}", (0.008, 0.011, 0.002), M["chrome"], loc=(x, -0.035, 0.006), bevel=0.0004)

def door_cam(M):
    # retiring cam: base plate, parallelogram arms, long cam blade on top, solenoid box
    box("base", (0.240, 0.050, 0.004), M["zinc"], loc=(0, 0.010, 0.002))
    box("solenoid", (0.050, 0.040, 0.035), M["black_plastic"], loc=(0, 0.012, 0.0215), bevel=0.003)
    cyl("plunger", 0.006, 0.040, M["chrome"], loc=(0.040, 0.012, 0.022), rot=(0, D(90), 0))
    for x in (-0.085, 0.085):
        box(f"brk{x}", (0.016, 0.040, 0.016), M["zinc"], loc=(x, 0.010, 0.010), bevel=0.001)
        box(f"arm{x}", (0.012, 0.008, 0.075), M["steel"], loc=(x + 0.012, -0.006, 0.045), rot=(0, D(18), 0), bevel=0.001)
        cyl(f"pin{x}", 0.004, 0.020, M["chrome"], loc=(x, -0.006, 0.012), rot=(D(90), 0, 0))
    box("blade", (0.300, 0.008, 0.026), M["zinc"], loc=(0.024, -0.010, 0.088), bevel=0.0015)
    box("lip", (0.300, 0.020, 0.004), M["zinc"], loc=(0.024, -0.004, 0.100), bevel=0.001)
    cyl("roller", 0.012, 0.012, M["pu"], loc=(0.150, -0.016, 0.060), rot=(D(90), 0, 0))

def coupler(M):
    # car door coupler: vertical backplate with two black vanes on parallel links
    box("back", (0.110, 0.004, 0.230), M["zinc"], loc=(0, 0.010, 0.115))
    for x in (-0.032, 0.032):
        box(f"vane{x}", (0.016, 0.008, 0.200), M["black_plastic"], loc=(x, -0.010, 0.115), bevel=0.0015)
    for zz in (0.050, 0.180):
        box(f"link{zz}", (0.080, 0.006, 0.010), M["steel"], loc=(0, -0.004, zz), rot=(0, D(-10), 0), bevel=0.001)
        for x in (-0.032, 0.032):
            cyl(f"piv{x}{zz}", 0.0045, 0.022, M["chrome"], loc=(x, -0.004, zz), rot=(D(90), 0, 0))
    box("spring_post", (0.010, 0.010, 0.040), M["steel"], loc=(0.048, -0.002, 0.115), bevel=0.001)
    cyl("roll", 0.011, 0.012, M["pu"], loc=(0.046, -0.018, 0.215), rot=(D(90), 0, 0))
    for zz in (0.020, 0.210):
        for x in (-0.045, 0.045):
            cyl(f"screw{x}{zz}", 0.004, 0.006, M["chrome"], loc=(x, 0.006, zz), rot=(D(90), 0, 0))

def pulley(M, R=0.040, W=0.010, teeth=True, color="black_plastic"):
    rot = (D(90), 0, 0); z = R + 0.001
    prof = [(0.008, -W), (R + 0.002, -W), (R + 0.002, -W * 0.8), (R, -W * 0.8), (R, W * 0.8), (R + 0.002, W * 0.8), (R + 0.002, W), (0.008, W)]
    ob = lathe("pulley", prof, M[color], segs=120 if teeth else 96, loc=(0, 0, z), rot=rot)
    if teeth:
        n = 40
        for i in range(n):
            a = 2 * math.pi * i / n
            box(f"t{i}", (0.0022, W * 1.55, 0.0018), M[color], loc=(math.cos(a) * (R - 0.0004), 0, z + math.sin(a) * (R - 0.0004)), rot=(0, -a, 0), bevel=0)
    lathe("hub", [(0.004, W + 0.008), (0.014, W + 0.008), (0.014, -W), (0.004, -W)], M["steel"], loc=(0, 0, z), rot=rot)
    cyl("setscrew", 0.0025, 0.006, M["black_plastic"], loc=(0, -W - 0.004, z + 0.014), rot=(0, 0, 0))

def hanger_bolt(M):
    rot = (D(90), 0, 0); z = 0.014
    lathe("ecc_head", [(0, 0), (0.014, 0), (0.014, 0.010), (0, 0.010)], M["darksteel"], loc=(0.004, 0.010, z), rot=rot)
    thread_rod("thread", 0.006, 0.050, 0.0012, M["darksteel"], loc=(0, 0.0, z), rot=rot)
    hexprism("nut1", 0.017, 0.007, M["darksteel"], loc=(0, -0.030, z), rot=rot)
    hexprism("nut2", 0.017, 0.007, M["darksteel"], loc=(0, -0.040, z), rot=rot)

def spring(M, coils=12, r=0.006, wire=0.0012, length=0.060):
    import bmesh as _b
    me = bpy.data.curves.new("spring", "CURVE"); me.dimensions = "3D"; me.bevel_depth = wire; me.bevel_resolution = 6
    sp = me.splines.new("POLY"); pts = []
    # hook, coil, hook
    for i in range(10): a = math.pi * i / 9; pts.append((-length / 2 - r * math.sin(a) - 0.002, r * math.cos(a) * 0 , r + r * math.cos(a)))
    N = coils * 24
    for i in range(N + 1):
        a = 2 * math.pi * i / 24; x = -length / 2 + length * i / N
        pts.append((x, r * math.sin(a), r + r * math.cos(a)))
    for i in range(10): a = math.pi * i / 9; pts.append((length / 2 + r * math.sin(a) + 0.002, 0, r + r * math.cos(a)))
    sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts): p.co = (*c, 1)
    ob = bpy.data.objects.new("spring", me); bpy.context.collection.objects.link(ob)
    me.materials.append(M["chrome"]); ob.location = (0, 0, wire)
    ob.rotation_euler = (0, 0, D(-20))

def belt(M):
    # coiled toothed belt: several loops with teeth texture via dashes
    for i, rr in enumerate((0.050, 0.044, 0.038, 0.032)):
        lathe(f"loop{i}", [(rr, 0), (rr + 0.0035, 0), (rr + 0.0035, 0.010), (rr, 0.010)], M["rubber"], segs=96, loc=(0, 0, 0.0))
    n = 64
    for i in range(n):
        a = 2 * math.pi * i / n
        box(f"tooth{i}", (0.0018, 0.0026, 0.010), M["rubber"], loc=(math.cos(a) * 0.0305, math.sin(a) * 0.0305, 0.005), rot=(0, 0, a), bevel=0)

def belt_lock(M):
    # toothed belt piece clamped between a black zinc bracket and plate
    box("belt", (0.120, 0.012, 0.0035), M["rubber"], loc=(0, 0, 0.0018), rot=(0, 0, D(-20)), bevel=0.0004)
    for i in range(24):
        x = -0.055 + i * 0.0048
        box(f"bt{i}", (0.0018, 0.012, 0.0012), M["rubber"], loc=(x * math.cos(D(-20)), x * math.sin(D(-20)), 0.0040), rot=(0, 0, D(-20)), bevel=0)
    box("clamp", (0.040, 0.030, 0.006), M["blackzinc"], loc=(0, 0, 0.0075), rot=(0, 0, D(-20)), bevel=0.0012)
    box("ear", (0.040, 0.004, 0.022), M["blackzinc"], loc=(0.0045, 0.0135, 0.018), rot=(0, 0, D(-20)), bevel=0.001)
    for dx in (-0.012, 0.012):
        x, y = dx * math.cos(D(-20)), dx * math.sin(D(-20))
        hexprism(f"bolt{dx}", 0.008, 0.005, M["chrome"], loc=(x, y, 0.013))

def sill(M):
    pts = [(-0.040, 0), (0.040, 0), (0.040, 0.012), (0.028, 0.012), (0.028, 0.006), (0.020, 0.006), (0.020, 0.012), (-0.004, 0.012), (-0.004, 0.006), (-0.012, 0.006), (-0.012, 0.012), (-0.040, 0.012)]
    extrude("sill", pts, 0.200, M["alu"], rot=(0, 0, D(-28)), bevel=0.0006)

def limit_switch(M):
    box("body", (0.032, 0.032, 0.060), M["steel"], loc=(0, 0, 0.030), bevel=0.002)
    box("cover", (0.033, 0.033, 0.012), M["dark_paint"], loc=(0, 0, 0.066), bevel=0.002)
    cyl("gland", 0.007, 0.012, M["black_plastic"], loc=(0, 0, -0.0), rot=(0, 0, 0))
    cyl("shaft", 0.005, 0.010, M["chrome"], loc=(0, -0.020, 0.060), rot=(D(90), 0, 0))
    box("lever", (0.008, 0.004, 0.050), M["chrome"], loc=(0, -0.027, 0.080), bevel=0.001)
    cyl("roller", 0.010, 0.008, M["rubber"], loc=(0, -0.027, 0.106), rot=(D(90), 0, 0))
    cyl("axle", 0.003, 0.012, M["chrome"], loc=(0, -0.027, 0.106), rot=(D(90), 0, 0))
    for x in (-0.010, 0.010):
        cyl(f"screw{x}", 0.0025, 0.002, M["chrome"], loc=(x, -0.0166, 0.010), rot=(D(90), 0, 0))

def reed(M):
    cyl("body", 0.006, 0.050, M["black_plastic"], loc=(0, 0, 0.006), rot=(0, D(90), D(-25)))
    thread_rod("thr", 0.006, 0.020, 0.0010, M["chrome"], loc=(0.004, -0.002, 0.006), rot=(0, D(90), D(-25)))
    hexprism("nut", 0.015, 0.004, M["chrome"], loc=(0.018, -0.008, 0.006), rot=(0, D(90), D(-25)))
    cv = bpy.data.curves.new("cable", "CURVE"); cv.dimensions = "3D"; cv.bevel_depth = 0.0025; cv.bevel_resolution = 4
    sp = cv.splines.new("BEZIER"); sp.bezier_points.add(2)
    for bp, co in zip(sp.bezier_points, [(-0.023, 0.011, 0.006), (-0.060, 0.030, 0.003), (-0.080, -0.010, 0.0025)]):
        bp.co = co; bp.handle_left_type = bp.handle_right_type = "AUTO"
    ob = bpy.data.objects.new("cable", cv); bpy.context.collection.objects.link(ob); cv.materials.append(M["dark_paint"])

def d_lock(M):
    box("plate", (0.110, 0.006, 0.060), M["zinc"], loc=(0, 0.006, 0.030), bevel=0.001)
    box("body", (0.060, 0.022, 0.034), M["black_plastic"], loc=(0.010, -0.010, 0.030), bevel=0.002)
    pts = [(0, 0), (0.030, 0), (0.036, 0.008), (0.036, 0.018), (0.028, 0.018), (0.028, 0.008), (0.006, 0.008), (0.006, 0.014), (0, 0.014)]
    extrude("hook", pts, 0.008, M["steel"], loc=(-0.050, -0.012, 0.022), rot=(0, 0, 0))
    box("contact", (0.024, 0.016, 0.014), M["clear"], loc=(0.030, -0.024, 0.040), bevel=0.0015)
    for x in (-0.045, 0.045):
        cyl(f"screw{x}", 0.004, 0.004, M["chrome"], loc=(x, 0.0, 0.010), rot=(D(90), 0, 0))
    cyl("roller", 0.010, 0.010, M["rubber"], loc=(-0.030, -0.020, 0.052), rot=(D(90), 0, 0))

MODELS = {
 "track-roller": (lambda M: roller(M), dict(target=(0, -0.012, 0.03), dist=0.30, elev=20, azim=-40)),
 "eccentric-roller": (lambda M: roller(M, R=0.022, W=0.010, ecc=True, z=0.022), dict(target=(0, -0.012, 0.022), dist=0.24, elev=20, azim=-40)),
 "rope-roller": (lambda M: roller(M, R=0.028, W=0.011, tyre="cream", groove=True, z=0.028), dict(target=(0, -0.012, 0.028), dist=0.28, elev=20, azim=-40)),
 "door-shoe": (door_shoe, dict(target=(0, 0, 0.016), dist=0.28, elev=26, azim=-35)),
 "counterweight-shoe-liner": (liner, dict(target=(0, 0, 0.009), dist=0.30, elev=30, azim=-30)),
 "guide-shoe": (guide_shoe, dict(target=(0, 0, 0.035), dist=0.42, elev=24, azim=-32)),
 "contact-switch": (contact_switch, dict(target=(0, -0.008, 0.014), dist=0.24, elev=30, azim=-35)),
 "auto-door-cam": (door_cam, dict(target=(0.024, 0, 0.05), dist=0.80, elev=20, azim=-28)),
 "coupler-knife": (coupler, dict(target=(0, 0, 0.11), dist=0.66, elev=14, azim=-30)),
 "belt-lock": (belt_lock, dict(target=(0, 0, 0.008), dist=0.26, elev=34, azim=-30)),
 "motor-pulley": (lambda M: pulley(M, R=0.025, W=0.008), dict(target=(0, -0.005, 0.026), dist=0.26, elev=20, azim=-38)),
 "idle-pulley": (lambda M: pulley(M, R=0.032, W=0.008, color="grey_plastic"), dict(target=(0, -0.005, 0.033), dist=0.30, elev=20, azim=-38)),
 "hanger-bolt": (hanger_bolt, dict(target=(0, -0.015, 0.014), dist=0.26, elev=24, azim=-55)),
 "re-closing-spring": (spring, dict(target=(0, 0, 0.007), dist=0.24, elev=30, azim=-25)),
 "belt-m5": (belt, dict(target=(0.01, -0.01, 0.006), dist=0.36, elev=40, azim=-25)),
 "bottom-sill": (sill, dict(target=(0, 0, 0.006), dist=0.34, elev=26, azim=-62)),
 "limit-switch": (limit_switch, dict(target=(0, -0.01, 0.058), dist=0.36, elev=16, azim=-35)),
 "reed-switch": (reed, dict(target=(-0.02, 0.005, 0.006), dist=0.28, elev=35, azim=-25)),
 "d-lock": (d_lock, dict(target=(0, -0.01, 0.032), dist=0.36, elev=20, azim=-30)),
}

if __name__ == "__main__":
    kind = sys.argv[-2]; out = sys.argv[-1]
    reset(); M = materials()
    M["dark_paint"] = mat("dark_paint", (0.12, 0.13, 0.14), 0.2, 0.45)
    M["blackzinc"] = mat("blackzinc", (0.06, 0.06, 0.065), 0.8, 0.35)
    M["darksteel"] = mat("darksteel", (0.45, 0.46, 0.48), 1, 0.3)
    M["cream"] = mat("cream", (0.86, 0.82, 0.72), 0, 0.45)
    M["alu"] = mat("alu", (0.62, 0.64, 0.67), 1, 0.38)
    M["grey_plastic"] = mat("grey_plastic", (0.35, 0.36, 0.38), 0, 0.45)
    build, cam = MODELS[kind]
    build(M); studio(**cam)
    render(out)
