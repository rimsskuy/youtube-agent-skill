# Uji "Don't describe it. Direct it." (thinxai): 6 baris berangka untuk pendaratan, versi Arka.
# usage: bpyenv/bin/python directed_landing.py <mode: prompted|directed> <outdir>
import bpy, sys, math, os
from mathutils import Vector

mode, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)
FPS = 24
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 12; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 360, 640
sc.render.fps = FPS; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'

def mat(c, r=0.6):
    m = bpy.data.materials.new('m'); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = r
    return m
def cube(size, loc, c):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = size
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(mat(c)); return o

cube((12, 12, 0.2), (0, 0, -0.1), (0.42, 0.5, 0.32))            # alun-alun rumput
crates = [cube((0.5, 0.5, 0.5), (x, y, 0.25), (0.62, 0.45, 0.28)) for x, y in [(1.2, 0.4), (-1.4, 0.8), (2.4, -0.6), (-2.6, -1.2), (3.4, 1.4)]]
bpy.ops.import_scene.gltf(filepath='/home/user/repo/roblox-ai-story/mc-arka/arka.glb')
sel = list(bpy.context.selected_objects); arka = [o for o in sel if o.parent is None][0]
bpy.context.view_layer.update()
zs = [(o.matrix_world @ Vector(c)).z for o in sel if o.type == 'MESH' for c in o.bound_box]
k = 1.6 / (max(zs) - min(zs)); arka.scale = [v * k for v in arka.scale]; bpy.context.view_layer.update()
zs = [(o.matrix_world @ Vector(c)).z for o in sel if o.type == 'MESH' for c in o.bound_box]
ground_off = arka.location.z - min(zs)
base_scale = Vector(arka.scale)

world = bpy.data.worlds.new('w'); sc.world = world; world.use_nodes = True
world.node_tree.nodes['Background'].inputs['Color'].default_value = (0.55, 0.7, 1, 1)
world.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.35
bpy.ops.object.light_add(type='SUN', location=(0, 0, 10)); sun = bpy.context.object
sun.data.energy = 3.5; sun.data.color = (1, 0.9, 0.78); sun.rotation_euler = (math.radians(35), math.radians(15), math.radians(30)); sun.data.angle = math.radians(3)
bpy.ops.object.camera_add(location=(4.6, -6.2, 2.4)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 35
cam_base = Vector(cam.location); tgt = Vector((0, 0, 0.9))
cam.rotation_euler = (tgt - cam.location).to_track_quat('-Z', 'Y').to_euler(); cam_rot = cam.rotation_euler.copy()

# timing (frame): jatuh dari 6 m
H0, T_LAND = 6.0, 30
N = 84
def fall_y_prompted(f):            # "Make him land": linear turun, berhenti, selesai
    return max(0.0, H0 * (1 - f / T_LAND))
def fall_y_directed(f):            # BARIS 2: satu gravitasi -> pelan di atas, paling cepat saat mendarat (y = H0 - 1/2 g t^2)
    t = min(f, T_LAND) / T_LAND; return H0 * (1 - t * t)

dust = None
if mode == 'directed':
    bpy.ops.mesh.primitive_torus_add(major_radius=0.3, minor_radius=0.06, location=(0, 0, 0.05))
    dust = bpy.context.object; dust.data.materials.append(mat((0.86, 0.8, 0.68), 1.0)); dust.hide_render = True
    # BARIS 1: bayangan membesar 10 frame sebelum mendarat (cakram gelap di tanah)
    bpy.ops.mesh.primitive_circle_add(vertices=48, radius=1, fill_type='NGON', location=(0, 0, 0.012))
    shadow = bpy.context.object; sm = mat((0.05, 0.07, 0.05), 1.0); sm.blend_method = 'BLEND' if hasattr(sm, 'blend_method') else None
    shadow.data.materials.append(sm)

for f in range(N):
    sc.frame_set(f)
    if mode == 'prompted':
        y = fall_y_prompted(f); sx = sz = 1.0
        cam.location = cam_base
    else:
        y = fall_y_directed(f); sx = sz = 1.0; shake = Vector((0, 0, 0))
        fl = f - T_LAND                                  # frame sejak menyentuh tanah
        # BARIS 1: bayangan muncul & membesar mulai 10 frame sebelum mendarat
        s = 0.0 if f < T_LAND - 10 else min(1.0, (f - (T_LAND - 10)) / 10)
        shadow.scale = (0.15 + 0.6 * s, 0.15 + 0.6 * s, 1); shadow.hide_render = f < T_LAND - 10
        if 0 <= fl < 7:                                  # BARIS 3: squash 15%, tahan 7 frame, guncang 20 px di frame benturan
            sz, sx = 0.85, 1.075
            if fl == 0: shake = Vector((0.06, 0, 0.05))  # ~20 px pada 640 tinggi di jarak kamera ini
            elif fl < 4: shake = Vector((-0.03 * (4 - fl) / 4, 0, 0.02 * (4 - fl) / 4))
        elif 7 <= fl < 7 + 24:                           # BARIS 6: tahan jongkok 1 detik (24 frame)
            sz, sx = 0.9, 1.04
        elif fl >= 31:                                   # lalu bangkit pelan (ease-out 20 frame) + overshoot kecil
            u = min(1.0, (fl - 31) / 20); e = 1 - (1 - u) ** 3
            sz = 0.9 + 0.1 * e + 0.02 * math.sin(math.pi * u) ; sx = 1.04 - 0.04 * e
        cam.location = cam_base + shake
        # BARIS 4: cincin debu menggelinding keluar 0.3 -> 2.2 m dalam 14 frame
        if fl >= 0 and fl < 14:
            dust.hide_render = False; r = 0.3 + 1.9 * (1 - (1 - fl / 14) ** 2); dust.scale = (r / 0.3, r / 0.3, 1 - fl / 16)
        else: dust.hide_render = True
        # BARIS 5: semua benda meloncat, yang dekat dulu, yang jauh lebih kecil
        for c in crates:
            d = Vector((c.location.x, c.location.y)).length; delay = int(d * 2); amp = 0.5 / (1 + d)
            p = fl - delay; c.location.z = 0.25 + (amp * math.sin(math.pi * p / 8) if 0 <= p < 8 else 0)
    arka.location = (0, 0, ground_off * sz + y)
    arka.scale = (base_scale.x * sx, base_scale.y * sx, base_scale.z * sz)
    sc.render.filepath = os.path.join(outdir, f'f{f:03d}.png')
    bpy.ops.render.render(write_still=True)
print('done', mode)
