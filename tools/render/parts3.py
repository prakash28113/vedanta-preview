import sys, math
sys.path.insert(0, "/home/claude/render")
import bpy
from studio import *
import parts2
from parts2 import curve, wheel, C
D = math.radians

def groove_roller(M, tyre, R=0.030, W=0.011):
    rot = (D(90), 0, 0); z = R
    prof = [(R * 0.62, -W), (R, -W), (R, -W * 0.75), (R - 0.007, -W * 0.15), (R - 0.007, W * 0.15), (R, W * 0.75), (R, W), (R * 0.62, W)]
    lathe("tyre", prof, M[tyre], loc=(0, 0, z), rot=rot)
    ri = R * 0.62
    lathe("brg", [(ri, -W * .98), (ri, W * .98), (ri * .78, W * .98), (ri * .78, -W * .98)], M["steel"], loc=(0, 0, z), rot=rot)
    lathe("seal", [(ri * .78, W * .9), (ri * .42, W * .9), (ri * .42, -W * .9), (ri * .78, -W * .9)], M["black_plastic"], loc=(0, 0, z), rot=rot)
    thread_rod("stud", 0.006, 0.028, 0.0012, M["brass"], loc=(0, -W * .9, z), rot=rot)
    hexprism("nut", 0.016, 0.007, M["chrome"], loc=(0, -W - 0.004, z), rot=rot)

def door_shoe(M):
    box("block", (0.060, 0.016, 0.034), M["cream"], loc=(0, 0, 0.017), bevel=0.003)
    box("slot", (0.062, 0.006, 0.010), M["shadow"], loc=(0, -0.0, 0.006), bevel=0.0)
    cyl("boss", 0.009, 0.010, M["brass"], loc=(0, 0, 0.039))
    thread_rod("stud", 0.006, 0.030, 0.0012, M["brass"], loc=(0, 0, 0.044))

def gate_shoe(M):
    for i, (x, r) in enumerate(((-0.040, -20), (0.0, -10), (0.040, 5))):
        box(f"top{i}", (0.034, 0.016, 0.014), M["black_plastic"], loc=(x, 0, 0.040), rot=(0, 0, D(r)), bevel=0.002)
        box(f"stem{i}", (0.014, 0.014, 0.034), M["black_plastic"], loc=(x, 0, 0.017), rot=(0, 0, D(r)), bevel=0.002)

def shoe_cap(M):
    pts = [(-0.020, 0), (0.020, 0), (0.020, 0.030), (0.006, 0.030), (0.006, 0.010), (-0.006, 0.010), (-0.006, 0.030), (-0.020, 0.030)]
    extrude("cap", pts, 0.030, M["nylon"], rot=(0, 0, D(-25)), bevel=0.002)
    extrude("cap2", pts, 0.030, M["nylon"], loc=(0.045, 0.010, 0), rot=(0, 0, D(-5)), bevel=0.002)

def coupler_pad(M):
    box("pad", (0.080, 0.040, 0.016), M["black_plastic"], loc=(0, 0, 0.008), rot=(0, 0, D(-20)), bevel=0.003)
    for i in range(3):
        x = -0.025 + i * 0.025
        box(f"r{i}", (0.006, 0.042, 0.020), M["black_plastic"], loc=(x * math.cos(D(-20)), x * math.sin(D(-20)), 0.010), rot=(0, 0, D(-20)), bevel=0.001)
    for x in (-0.034, 0.034):
        cyl(f"h{x}", 0.004, 0.017, M["shadow"], loc=(x * math.cos(D(-20)), x * math.sin(D(-20)), 0.009), bevel=0)

def d_lock_cyl(M):
    rot = (D(90), 0, 0)
    box("bracket", (0.040, 0.004, 0.050), M["steel"], loc=(0.022, 0.012, 0.025), bevel=0.001)
    for zz in (0.012, 0.038): cyl(f"h{zz}", 0.004, 0.005, M["shadow"], loc=(0.030, 0.010, zz), rot=rot, bevel=0)
    lathe("barrel", [(0, -0.016), (0.012, -0.016), (0.012, 0.010), (0.016, 0.010), (0.016, 0.014), (0, 0.014)], M["chrome"], loc=(0, 0, 0.024), rot=rot)
    cyl("face", 0.010, 0.002, M["red"], loc=(0, -0.0145, 0.024), rot=rot, bevel=0)
    cyl("tri", 0.005, 0.003, M["shadow"], loc=(0, -0.016, 0.024), rot=rot, verts=3, bevel=0)

def d_lock_cast(M):
    box("base", (0.090, 0.030, 0.012), M["alu"], loc=(0, 0, 0.006), bevel=0.003)
    box("body", (0.040, 0.026, 0.030), M["alu"], loc=(-0.010, 0, 0.026), bevel=0.004)
    box("lever", (0.070, 0.006, 0.008), M["darksteel"], loc=(0.020, -0.006, 0.048), rot=(0, D(-12), 0), bevel=0.001)
    cyl("knob", 0.006, 0.010, M["black_plastic"], loc=(0.054, -0.006, 0.055), rot=(D(90), 0, 0))
    box("contact", (0.020, 0.020, 0.014), M["black_plastic"], loc=(0.030, 0.0, 0.019), bevel=0.002)

def drive_controller(M, color="blue_panel"):
    box("case", (0.140, 0.080, 0.035), M[color], loc=(0, 0, 0.0175), rot=(0, 0, D(-15)), bevel=0.003)
    box("label", (0.090, 0.002, 0.020), M["nylon"], loc=(0.0, -0.040, 0.020), rot=(0, 0, D(-15)), bevel=0)
    for i in range(4): cyl(f"led{i}", 0.003, 0.003, M[["red", "green", "yellow", "green"][i]], loc=(0.050 + i * 0.008 * math.cos(D(-15)), -0.032 - i * 0.008 * math.sin(D(-15)), 0.036), bevel=0)
    for i in range(5): box(f"term{i}", (0.008, 0.012, 0.010), M["green"], loc=(-0.060 + i * 0.010, 0.030, 0.040), rot=(0, 0, D(-15)), bevel=0.0005)
    curve("cable", [(-0.070, 0.020, 0.010), (-0.110, 0.040, 0.004), (-0.140, 0.000, 0.003)], 0.0025, M["black_plastic"])

def zinc_hanger_clip(M):
    box("plate", (0.040, 0.030, 0.004), M["zinc"], loc=(0, 0, 0.002), rot=(0, 0, D(-20)), bevel=0.001)
    box("tab", (0.040, 0.004, 0.016), M["zinc"], loc=(0.005, 0.015, 0.009), rot=(0, 0, D(-20)), bevel=0.001)
    thread_rod("stud", 0.005, 0.030, 0.0011, M["chrome"], loc=(0, 0, 0.004))
    hexprism("nut", 0.014, 0.006, M["chrome"], loc=(0, 0, 0.010))

def retainer_clamp(M):
    pts = [(0, 0, 0.004), (0, 0.040, 0.004), (0.010, 0.055, 0.004), (0.022, 0.050, 0.004), (0.020, 0.035, 0.004)]
    curve("hook", pts, 0.0045, M["nylon"])
    box("base", (0.016, 0.016, 0.008), M["nylon"], loc=(0, -0.004, 0.004), bevel=0.002)

def spring_clamp(M):
    pts = [(-0.025, 0), (0.025, 0), (0.025, 0.030), (0.015, 0.030), (0.015, 0.008), (-0.015, 0.008), (-0.015, 0.020), (-0.025, 0.020)]
    extrude("clamp", pts, 0.030, M["black_plastic"], rot=(0, 0, D(-25)), bevel=0.002)
    box("insert", (0.030, 0.032, 0.003), M["steel"], loc=(0, 0, 0.009), rot=(0, 0, D(-25)), bevel=0.0005)

def tab_bolt(M):
    rot = (0, D(90), D(-20))
    thread_rod("thread", 0.006, 0.070, 0.0012, M["steel"], loc=(0, 0, 0.007), rot=rot)
    c, s = math.cos(D(-20)), math.sin(D(-20))
    box("tab", (0.030, 0.020, 0.008), M["steel"], loc=(-0.012 * c, -0.012 * s, 0.006), rot=(0, 0, D(-20)), bevel=0.0015)
    cyl("hole", 0.004, 0.009, M["shadow"], loc=(-0.018 * c, -0.018 * s, 0.006), bevel=0)
    hexprism("nut", 0.017, 0.007, M["chrome"], loc=(0.050 * c, 0.050 * s, 0.007), rot=rot)

def buffer_mount(M):
    box("frame", (0.060, 0.050, 0.006), M["steel"], loc=(0, 0, 0.003), bevel=0.001)
    for x in (-0.026, 0.026): box(f"side{x}", (0.006, 0.050, 0.040), M["steel"], loc=(x, 0, 0.022), bevel=0.001)
    box("rubber", (0.044, 0.046, 0.034), M["rubber"], loc=(0, 0, 0.023), bevel=0.004)
    cyl("hole", 0.008, 0.010, M["shadow"], loc=(0, 0, 0.037), bevel=0)

def encoder_board(M):
    cyl("disc", 0.018, 0.003, M["pcb"], loc=(0.040, -0.010, 0.002), bevel=0.0004)
    cyl("chip", 0.006, 0.004, M["black_plastic"], loc=(0.040, -0.010, 0.005), bevel=0.0004)
    box("conn", (0.012, 0.006, 0.005), M["nylon"], loc=(0.024, -0.004, 0.004), bevel=0.0005)
    curve("cable", [(0.022, -0.002, 0.003), (-0.010, 0.030, 0.003), (-0.050, 0.010, 0.003), (-0.040, -0.030, 0.003), (-0.070, -0.040, 0.003)], 0.0025, M["black_plastic"])
    box("plug", (0.012, 0.008, 0.006), M["nylon"], loc=(-0.076, -0.042, 0.004), bevel=0.0005)

def belt_lock_plastic(M):
    for i, (x, y, r) in enumerate(((-0.025, 0, -15), (0.025, 0.010, 10))):
        box(f"body{i}", (0.030, 0.050, 0.016), M["black_plastic"], loc=(x, y, 0.008), rot=(0, 0, D(r)), bevel=0.002)
        for k in range(6):
            yy = -0.020 + k * 0.008
            box(f"t{i}{k}", (0.030, 0.003, 0.004), M["black_plastic"], loc=(x - yy * math.sin(D(r)), y + yy * math.cos(D(r)), 0.018), rot=(0, 0, D(r)), bevel=0)
        cyl(f"h{i}", 0.004, 0.017, M["shadow"], loc=(x, y, 0.008), bevel=0)

def mould_bush(M):
    lathe("bush", [(0.008, 0), (0.020, 0), (0.022, 0.004), (0.022, 0.026), (0.020, 0.030), (0.008, 0.030)], M["rubber"])

def finned_pulley(M):
    lathe("pulley", [(0.006, 0), (0.030, 0), (0.030, 0.010), (0.024, 0.012), (0.024, 0.016), (0.012, 0.022), (0.006, 0.022)], M["maroon"])
    for i in range(12):
        a = 2 * math.pi * i / 12
        box(f"fin{i}", (0.020, 0.0025, 0.010), M["maroon"], loc=(math.cos(a) * 0.028, math.sin(a) * 0.028, 0.017), rot=(0, 0, a), bevel=0)
    thread_rod("stud", 0.005, 0.020, 0.0011, M["brass"], loc=(0, 0, -0.016))

def flat_hanger(M):
    pts = [(-0.050, 0, 0.002), (0.0, 0, 0.002), (0.012, 0, 0.020), (0.040, 0, 0.020), (0.050, 0, 0.034)]
    ob = curve("strip", pts, 0.005, M["blackzinc"], bezier=False)
    ob.data.bevel_resolution = 0
    ob.rotation_euler = (0, 0, D(-25))

def ribbon(M):
    cols = ["red", "orange", "yellow", "green", "blue", "nylon", "darksteel", "maroon"]
    for loop in range(3):
        for i, c in enumerate(cols):
            R = 0.034 + loop * 0.006
            lathe(f"w{loop}{i}", [(R, i * 0.0025), (R + 0.0012, i * 0.0025), (R + 0.0012, i * 0.0025 + 0.0022), (R, i * 0.0025 + 0.0022)], M[c], segs=72)

def gate_roller_white(M):
    parts2.wheel(M, 0.024, 0.008, "nylon", groove=True, loc=(0, 0, 0.040), rot=(0, 0, 0))
    thread_rod("bolt", 0.006, 0.050, 0.0012, M["blackzinc"], loc=(0, 0, 0.012))
    hexprism("head", 0.016, 0.007, M["blackzinc"], loc=(0, 0, 0.060))

def key_chrome(M):
    c, s = math.cos(D(-20)), math.sin(D(-20))
    box("shaft", (0.070, 0.007, 0.007), M["darksteel"], loc=(0, 0, 0.004), rot=(0, 0, D(-20)), bevel=0.001)
    box("handle", (0.016, 0.050, 0.008), M["darksteel"], loc=(-0.038 * c, -0.038 * s, 0.004), rot=(0, 0, D(-20)), bevel=0.004)
    cyl("tri", 0.007, 0.012, M["darksteel"], loc=(0.040 * c, 0.040 * s, 0.006), rot=(0, D(90), D(-20)), verts=3, bevel=0.0005)

def contact_red(M):
    box("base", (0.050, 0.030, 0.010), M["red"], loc=(0, 0.015, 0.005), bevel=0.002)
    box("body", (0.044, 0.026, 0.018), M["red"], loc=(0, 0.015, 0.019), bevel=0.003)
    for x in (-0.012, 0.012): box(f"c{x}", (0.008, 0.010, 0.006), M["chrome"], loc=(x, 0.004, 0.030), bevel=0.0008)
    pts = [(-0.018, 0), (0.018, 0), (0.018, 0.004), (0.004, 0.004), (0.004, 0.022), (-0.004, 0.022), (-0.004, 0.004), (-0.018, 0.004)]
    extrude("blade", pts, 0.010, M["red"], loc=(0, -0.035, 0.002))

MODELS = {
 "track-roller": (lambda M: groove_roller(M, "pu"), C((0, -0.010, 0.030), 0.30, 20, -40)),
 "rope-roller": (lambda M: groove_roller(M, "nylon"), C((0, -0.010, 0.030), 0.30, 20, -40)),
 "kone-roller": (lambda M: groove_roller(M, "red"), C((0, -0.010, 0.030), 0.30, 20, -40)),
 "door-shoe": (door_shoe, C((0, 0, 0.035), 0.26, 18, -32)),
 "gate-shoe": (gate_shoe, C((0, 0, 0.025), 0.30, 24, -25)),
 "shoe-cap": (shoe_cap, C((0.020, 0, 0.015), 0.26, 28, -30)),
 "coupler-pad": (coupler_pad, C((0, 0, 0.010), 0.26, 32, -30)),
 "d-lock": (d_lock_cyl, C((0.008, 0, 0.025), 0.20, 16, -38)),
 "d-lock-cast": (d_lock_cast, C((0.010, 0, 0.030), 0.30, 22, -32)),
 "drive-controller": (drive_controller, C((0, 0, 0.020), 0.42, 32, -25)),
 "hanger-clip": (zinc_hanger_clip, C((0, 0, 0.012), 0.18, 28, -30)),
 "retainer-clamp": (retainer_clamp, C((0.008, 0.020, 0.010), 0.18, 34, -25)),
 "spring-clamp": (spring_clamp, C((0, 0, 0.015), 0.20, 26, -30)),
 "hanger-bolt": (tab_bolt, C((0.012, 0, 0.007), 0.26, 30, -28)),
 "buffer-rubber": (buffer_mount, C((0, 0, 0.022), 0.22, 22, -32)),
 "encoder": (encoder_board, C((0.000, -0.005, 0.004), 0.30, 50, -20)),
 "belt-lock": (belt_lock_plastic, C((0, 0.005, 0.010), 0.24, 34, -25)),
 "double-mould-bush": (mould_bush, C((0, 0, 0.015), 0.16, 26, -30)),
 "belt-reduction-pulley": (finned_pulley, C((0, 0, 0.012), 0.20, 28, -30)),
 "ms-flat-cable-hanger": (flat_hanger, C((0, 0, 0.015), 0.28, 22, -30)),
 "ribbon-wire": (ribbon, C((0, 0, 0.008), 0.30, 44, -20)),
 "roller": (gate_roller_white, C((0, 0, 0.038), 0.26, 22, -35)),
 "auto-door-key": (key_chrome, C((0, 0, 0.005), 0.22, 40, -20)),
 "contact-switch-red": (contact_red, C((0, -0.008, 0.016), 0.24, 30, -35)),
}

if __name__ == "__main__":
    kind = sys.argv[-2]; out = sys.argv[-1]
    reset(); M = materials()
    for k, v in {"dark_paint": ((0.12, 0.13, 0.14), 0.2, 0.45), "cream": ((0.90, 0.84, 0.66), 0, 0.42), "alu": ((0.55, 0.57, 0.6), 1, 0.4),
                 "blackzinc": ((0.06, 0.06, 0.065), 0.8, 0.35), "darksteel": ((0.38, 0.39, 0.41), 1, 0.32), "green": ((0.05, 0.45, 0.12), 0, 0.4),
                 "blue": ((0.06, 0.25, 0.65), 0, 0.4), "pcb": ((0.05, 0.38, 0.12), 0, 0.5), "shadow": ((0.02, 0.02, 0.02), 0, 0.9),
                 "blue_panel": ((0.10, 0.35, 0.75), 0.1, 0.4), "maroon": ((0.42, 0.06, 0.12), 0.1, 0.4), "nylon": ((0.95, 0.95, 0.93), 0, 0.35)}.items():
        M[k] = mat(k, *v)
    build, cam = MODELS[kind]
    build(M); studio(**cam)
    render(out)
