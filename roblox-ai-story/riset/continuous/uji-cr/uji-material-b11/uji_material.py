"""Uji material batch 11 (STYLE_GUIDE §19) vs aturan lama. Jalankan: python3 uji_material.py [preview]
Butuh: pip install bpy (Blender 5.3 sebagai modul). Output PNG + times.json di folder ini."""
import bpy, math, sys, time, json, os

OUT = os.path.dirname(os.path.abspath(__file__))
PREVIEW = 'preview' in sys.argv

def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4) for v in c) + (1,)

SKIN, HAIR, SWEATER, PANTS, FLOOR = srgb('F1C39C'), srgb('3B2A20'), srgb('C9A27A'), srgb('2E3F66'), srgb('9C7A58')
CREAM = (0.76, 0.66, 0.52)  # luminans linear ~0.67 = albedo 0.65

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    return m, m.node_tree.nodes['Principled BSDF']

def box(name, loc, size, m, bevel=0.06):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = [s / 2 for s in size]
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        b = o.modifiers.new('bev', 'BEVEL'); b.width = bevel; b.segments = 3
    bpy.ops.object.shade_smooth()
    o.data.materials.append(m)
    return o

M = {k: mat(k) for k in ('skin', 'hair', 'sweater', 'pants', 'floor', 'wall', 'decal')}
M['skin'][1].inputs['Base Color'].default_value = SKIN
M['hair'][1].inputs['Base Color'].default_value = HAIR
M['pants'][1].inputs['Base Color'].default_value = PANTS
M['pants'][1].inputs['Roughness'].default_value = 0.85
M['floor'][1].inputs['Base Color'].default_value = FLOOR
M['decal'][1].inputs['Base Color'].default_value = (0.02, 0.015, 0.015, 1)
M['decal'][1].inputs['Roughness'].default_value = 0.6

# sweater: albedo + pola rajut prosedural -> Bump (strength = "normal")
sm, sp = M['sweater']
nt = sm.node_tree
tc = nt.nodes.new('ShaderNodeTexCoord')
w1 = nt.nodes.new('ShaderNodeTexWave'); w1.wave_type = 'BANDS'; w1.bands_direction = 'X'
w1.inputs['Scale'].default_value = 14; w1.inputs['Distortion'].default_value = 1.5
w2 = nt.nodes.new('ShaderNodeTexWave'); w2.wave_type = 'BANDS'; w2.bands_direction = 'Z'; w2.wave_profile = 'SAW'
w2.inputs['Scale'].default_value = 40
noi = nt.nodes.new('ShaderNodeTexNoise'); noi.inputs['Scale'].default_value = 80
mix = nt.nodes.new('ShaderNodeMath'); mix.operation = 'MULTIPLY'
add = nt.nodes.new('ShaderNodeMath'); add.operation = 'ADD'
bump = nt.nodes.new('ShaderNodeBump')
for w in (w1, w2, noi):
    nt.links.new(tc.outputs['Object'], w.inputs['Vector'])
nt.links.new(w1.outputs['Fac'], mix.inputs[0]); nt.links.new(w2.outputs['Fac'], mix.inputs[1])
nt.links.new(mix.outputs[0], add.inputs[0]); nt.links.new(noi.outputs['Fac'], add.inputs[1])
nt.links.new(add.outputs[0], bump.inputs['Height']); nt.links.new(bump.outputs['Normal'], sp.inputs['Normal'])
bump.inputs['Distance'].default_value = 0.02
sp.inputs['Base Color'].default_value = SWEATER

# tokoh R6 (1 unit ~ 1 stud)
box('legL', (-0.5, 0, 1), (1, 1, 2), M['pants'][0]); box('legR', (0.5, 0, 1), (1, 1, 2), M['pants'][0])
torso = box('torso', (0, 0, 3), (2, 1, 2), M['sweater'][0])
armL = box('armL', (-1.5, 0, 3), (1, 1, 2), M['skin'][0]); armR = box('armR', (1.5, 0, 3), (1, 1, 2), M['skin'][0])
head = box('head', (0, 0, 4.62), (1.2, 1.2, 1.2), M['skin'][0], bevel=0.15)
for x in (-0.25, 0.25):
    box('eye', (x, -0.6, 4.72), (0.12, 0.04, 0.22), M['decal'][0], bevel=0)
box('mouth', (0, -0.6, 4.38), (0.36, 0.04, 0.06), M['decal'][0], bevel=0)
hair = [box('hairCap', (0, 0.05, 5.3), (1.36, 1.3, 0.3), M['hair'][0], 0.05),
        box('hairBack', (0, 0.62, 4.85), (1.36, 0.2, 0.9), M['hair'][0], 0.05),
        box('fringe1', (-0.38, -0.62, 5.08), (0.45, 0.16, 0.3), M['hair'][0], 0.04),
        box('fringe2', (0.12, -0.62, 5.1), (0.45, 0.16, 0.26), M['hair'][0], 0.04),
        box('sideL', (-0.66, 0, 4.9), (0.16, 1.1, 0.6), M['hair'][0], 0.04),
        box('sideR', (0.66, 0, 4.9), (0.16, 1.1, 0.6), M['hair'][0], 0.04)]
box('floor', (0, 0, -0.05), (30, 30, 0.1), M['floor'][0], bevel=0)
box('wall', (0, 3, 5), (30, 0.2, 10), M['wall'][0], bevel=0)

# cahaya: Sun hangat 4, sudut 0.75 derajat + langit Nishita (multiple scattering) tanpa cakram matahari
bpy.ops.object.light_add(type='SUN')
sun = bpy.context.object
sun.data.energy = 3.5; sun.data.angle = math.radians(0.75); sun.data.color = (1.0, 0.93, 0.84)
sun.rotation_euler = (math.radians(55), 0, math.radians(-50))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
sky = w.node_tree.nodes.new('ShaderNodeTexSky'); sky.sky_type = 'MULTIPLE_SCATTERING'; sky.sun_disc = False
sky.sun_elevation = math.radians(40)
w.node_tree.links.new(sky.outputs['Color'], w.node_tree.nodes['Background'].inputs['Color'])
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.15

# kamera medium close-up 9:16
bpy.ops.object.camera_add(location=(1.1, -9.5, 4.6))
cam = bpy.context.object; sc.camera = cam
cam.data.lens = 50; cam.data.sensor_fit = 'VERTICAL'
d = (0 - 1.1, 0 + 9.5, 4.2 - 4.6)
cam.rotation_euler = (math.atan2(math.hypot(d[0], d[1]), -d[2]), 0, math.atan2(d[1], d[0]) - math.pi / 2)

sc.view_settings.view_transform = 'AgX'
sc.view_settings.exposure = -0.3
sc.render.image_settings.file_format = 'PNG'

def setv(m, **kw):
    p = M[m][1]
    for k, v in kw.items():
        p.inputs[k].default_value = v

def variant(v):
    if v == 'A':  # aturan lama
        for m in ('skin', 'hair'):
            setv(m, **{'Roughness': 0.35, 'Specular IOR Level': 0.5, 'Coat Weight': 0, 'Sheen Weight': 0, 'Anisotropic': 0})
        setv('sweater', **{'Roughness': 0.85, 'Sheen Weight': 0})
        bump.inputs['Strength'].default_value = 0.6
        setv('floor', Roughness=0.12)
        wa = 0.35 / 0.65
    else:  # §19 / QUALITY_SETTINGS batch 11
        setv('skin', **{'Roughness': 0.50, 'Specular IOR Level': 0.4})
        setv('hair', **{'Roughness': 0.38, 'Coat Weight': 0.25, 'Sheen Weight': 0.2, 'Anisotropic': 0.6})
        setv('sweater', **{'Roughness': 0.9, 'Sheen Weight': 0.3, 'Sheen Roughness': 0.5})
        bump.inputs['Strength'].default_value = 0.9
        setv('floor', Roughness=0.5)
        wa = 1.0
    setv('wall', **{'Base Color': tuple(c * wa for c in CREAM) + (1,), 'Roughness': 0.9})

def cycles(samples, bounces, res):
    sc.render.engine = 'CYCLES'
    c = sc.cycles
    c.device = 'CPU'; c.samples = samples; c.use_adaptive_sampling = False
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces = bounces
    c.transmission_bounces = bounces[2]
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.film_transparent = False

def render(path):
    sc.render.filepath = os.path.join(OUT, path)
    t = time.time()
    bpy.ops.render.render(write_still=True)
    return round(time.time() - t, 1)

if 'hotspot' in sys.argv:
    # kasus terburuk: muka kubus kulit menghadap vektor-tengah (matahari+kamera) -> pantulan matahari pasti ke kamera
    from mathutils import Vector
    L = sun.rotation_euler.to_matrix() @ Vector((0, 0, 1))  # arah ke matahari
    HEAD = Vector((0, 0, 4.62))  # box() membakar lokasi ke mesh (transform_apply default), jadi pakai titik tetap
    V = (cam.location - HEAD).normalized()
    H = (L + V).normalized()
    for o in list(sc.objects):
        if o.type == 'MESH':
            o.hide_render = True
    t = box('kubusUji', (0, 0, 0), (1.2, 1.2, 1.2), M['skin'][0], bevel=0.15)
    t.rotation_mode = 'QUATERNION'; t.rotation_quaternion = H.to_track_quat('-Y', 'Z'); t.location = HEAD
    cam.data.lens = 100
    sc.render.film_transparent = True
    hs = {}
    for v in ('A', 'B'):
        variant(v); cycles(64, (8, 4, 4), (540, 960)); sc.render.film_transparent = True
        sc.render.image_settings.color_mode = 'RGBA'
        hs[v] = render(f'hotspot_{v}.png')
    print('hotspot times', hs)
    sys.exit()

if PREVIEW:
    variant('B'); cycles(16, (6, 3, 2), (270, 480)); render('preview_B.png')
    variant('A'); render('preview_A.png')
    sys.exit()

if 'tahap2' not in sys.argv:
    times = {'nproc': os.cpu_count(), 'blender': bpy.app.version_string}
    variant('A'); cycles(4, (6, 3, 2), (108, 192)); times['warmup'] = render('warmup.png')  # muat kernel dulu
    cycles(64, (8, 4, 4), (1080, 1920)); times['A_64_1080'] = render('A_64.png')
    variant('B'); times['B_64_1080'] = render('B_64.png')
    cycles(16, (6, 3, 2), (1080, 1920)); times['B_16_1080'] = render('B_16.png')
    json.dump(times, open(os.path.join(OUT, 'times.json'), 'w'), indent=1)
    sys.exit()

# masker objek: material emisi polos (Workbench butuh GPU/EGL, tak ada di cloud): kepala merah, lengan hijau, torso biru
def emis(col):
    m = bpy.data.materials.new('e'); m.use_nodes = True
    n = m.node_tree.nodes; n.remove(n['Principled BSDF'])
    e = n.new('ShaderNodeEmission'); e.inputs['Color'].default_value = col
    m.node_tree.links.new(e.outputs[0], n['Material Output'].inputs['Surface'])
    return m
orig = {o.name: list(o.data.materials) for o in sc.objects if o.type == 'MESH'}
cols = {head.name: (1, 0, 0, 1), armL.name: (0, 1, 0, 1), armR.name: (0, 1, 0, 1), torso.name: (0, 0, 1, 1)}
for o in sc.objects:
    if o.type == 'MESH':
        o.data.materials[0] = emis(cols.get(o.name, (0, 0, 0, 1)))
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0
cycles(1, (0, 0, 0), (1080, 1920)); sc.cycles.use_denoising = False
sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = 0
render('mask.png')
for o in sc.objects:
    if o.type == 'MESH':
        o.data.materials[0] = orig[o.name][0]
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.15
sc.view_settings.exposure = -0.3

sc.view_settings.view_transform = 'AgX'
variant('B'); cycles(64, (8, 4, 4), (2160, 3840)); times = json.load(open(os.path.join(OUT, 'times.json')))
times['B_64_2160'] = render('B_64_4k.png')
json.dump(times, open(os.path.join(OUT, 'times.json'), 'w'), indent=1)
print(times)
