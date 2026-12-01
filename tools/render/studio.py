"""Product-shot studio for spare-part renders: white sweep, softboxes, shared materials, lathe helpers."""
import bpy, bmesh, math
from mathutils import Vector

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = 48
    sc.cycles.use_denoising = True
    sc.render.resolution_x = sc.render.resolution_y = 720
    sc.render.film_transparent = False
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
    sc.view_settings.exposure = 0.0
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.8
    return sc

def mat(name, color, metallic=0.0, rough=0.5, coat=0.0, aniso=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Metallic"].default_value = metallic
    b.inputs["Roughness"].default_value = rough
    if coat: b.inputs["Coat Weight"].default_value = coat
    if aniso: b.inputs["Anisotropic"].default_value = aniso
    return m

def materials():
    return {
        "rubber": mat("rubber", (0.018, 0.018, 0.02), 0, 0.55),
        "pu": mat("pu", (0.025, 0.025, 0.028), 0, 0.38, coat=0.25),
        "steel": mat("steel", (0.78, 0.79, 0.8), 1, 0.22, aniso=0.3),
        "chrome": mat("chrome", (0.9, 0.9, 0.92), 1, 0.08),
        "zinc": mat("zinc", (0.86, 0.74, 0.38), 1, 0.3),
        "nylon": mat("nylon", (0.92, 0.92, 0.9), 0, 0.42),
        "yellow": mat("yellow", (0.95, 0.66, 0.03), 0, 0.4, coat=0.3),
        "red": mat("red", (0.7, 0.04, 0.03), 0, 0.35, coat=0.3),
        "black_plastic": mat("black_plastic", (0.03, 0.03, 0.035), 0, 0.45),
        "orange": mat("orange", (0.9, 0.3, 0.03), 0, 0.45),
        "brass": mat("brass", (0.85, 0.62, 0.3), 1, 0.25),
        "clear": glass(),
    }

def glass():
    m = bpy.data.materials.new("clear"); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.95, 0.97, 1, 1)
    b.inputs["Transmission Weight"].default_value = 0.9
    b.inputs["Roughness"].default_value = 0.08
    b.inputs["IOR"].default_value = 1.5
    return m

def studio(target=(0, 0, 0.03), dist=0.42, elev=24, azim=-38, lens=85):
    # seamless white sweep
    bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0))
    floor = bpy.context.object
    floor.data.materials.append(mat("sweep", (0.94, 0.94, 0.94), 0, 0.95))
    # softboxes
    def area(loc, size, power, rot):
        bpy.ops.object.light_add(type="AREA", location=loc)
        l = bpy.context.object; l.data.size = size; l.data.energy = power
        l.rotation_euler = rot
        return l
    t = Vector(target)
    for loc, size, power in [((-0.6, -0.5, 0.7), 0.9, 9), ((0.7, -0.2, 0.45), 0.6, 3.5), ((0.1, 0.8, 0.6), 0.8, 5)]:
        l = area(loc, size, power, (0, 0, 0))
        d = t - Vector(loc); l.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    # camera
    e, a = math.radians(elev), math.radians(azim)
    cam_loc = t + Vector((math.cos(e) * math.sin(a), -math.cos(e) * math.cos(a), math.sin(e))) * dist
    bpy.ops.object.camera_add(location=cam_loc)
    cam = bpy.context.object; cam.data.lens = lens
    cam.rotation_euler = (t - cam_loc).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = cam
    return cam

def lathe(name, profile, material, segs=96, loc=(0, 0, 0), rot=(0, 0, 0), smooth=True):
    """profile: list of (radius, z) points; revolved around Z."""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    verts = [bm.verts.new((r, 0, z)) for r, z in profile]
    edges = [bm.edges.new((verts[i], verts[i + 1])) for i in range(len(verts) - 1)]
    bmesh.ops.spin(bm, geom=verts + edges, axis=(0, 0, 1), cent=(0, 0, 0), angle=2 * math.pi, steps=segs, use_duplicate=False)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    ob.location = loc; ob.rotation_euler = rot
    if smooth:
        for p in me.polygons: p.use_smooth = True
    me.materials.append(material)
    return ob

def hexprism(name, across_flats, height, material, loc=(0, 0, 0), rot=(0, 0, 0), hole=0):
    r = across_flats / 2 / math.cos(math.pi / 6)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=r, depth=height, location=loc, rotation=rot)
    ob = bpy.context.object; ob.name = name
    bev = ob.modifiers.new("b", "BEVEL"); bev.width = height * 0.08; bev.segments = 3
    ob.data.materials.append(material)
    for p in ob.data.polygons: p.use_smooth = False
    return ob

def thread_rod(name, radius, length, pitch, material, loc=(0, 0, 0), rot=(0, 0, 0)):
    prof = []
    n = int(length / pitch)
    for i in range(n):
        z = i * pitch
        prof += [(radius * 0.86, z), (radius, z + pitch * 0.45), (radius * 0.86, z + pitch * 0.9)]
    prof = [(0, 0)] + prof + [(radius * 0.86, length), (0, length)]
    return lathe(name, prof, material, segs=48, loc=loc, rot=rot)

def render(path):
    bpy.context.scene.render.filepath = path
    bpy.ops.render.render(write_still=True)

def box(name, size, material, loc=(0, 0, 0), rot=(0, 0, 0), bevel=0.0015, seg=3):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    ob = bpy.context.object; ob.name = name; ob.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        b = ob.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = seg; b.limit_method = "ANGLE"
    ob.data.materials.append(material)
    return ob

def cyl(name, r, depth, material, loc=(0, 0, 0), rot=(0, 0, 0), verts=64, bevel=0.0006):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    ob = bpy.context.object; ob.name = name
    for p in ob.data.polygons: p.use_smooth = True
    if bevel:
        b = ob.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = 2; b.limit_method = "ANGLE"
    ob.data.materials.append(material)
    return ob

def extrude(name, pts2d, length, material, loc=(0, 0, 0), rot=(0, 0, 0), bevel=0.0008):
    """pts2d: closed polygon in XZ plane; extruded along Y by length (centred)."""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    vs = [bm.verts.new((x, -length / 2, z)) for x, z in pts2d]
    f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    moved = [e for e in r["geom"] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(0, length, 0), verts=moved)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    ob.location = loc; ob.rotation_euler = rot
    if bevel:
        b = ob.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = 2; b.limit_method = "ANGLE"
    me.materials.append(material)
    return ob
