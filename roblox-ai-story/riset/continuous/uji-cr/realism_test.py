# Uji resep realisme dari Reels (dodoships 6 lapis + aishift studio + science_in_8bit "satu lampu hangat")
# usage: bpyenv/bin/python realism_test.py <mode: blockout|full> <out.png> [samples]
import bpy, sys, math, random
from mathutils import Vector

mode, out = sys.argv[1], sys.argv[2]
samples = int(sys.argv[3]) if len(sys.argv) > 3 else 64
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'
sc.cycles.samples = samples
sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 540, 960
sc.view_settings.view_transform = 'AgX'
sc.view_settings.look = 'AgX - Medium High Contrast' if mode == 'full' else 'None'

def mat(name, color, rough=0.6, metal=0.0, noise=0.0, bump=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if mode == 'full' and (noise or bump):
        # variasi warna + roughness halus = "permukaan nyata" (beton, kayu)
        tex = nt.nodes.new('ShaderNodeTexNoise'); tex.inputs['Scale'].default_value = 18; tex.inputs['Detail'].default_value = 8
        mix = nt.nodes.new('ShaderNodeMixRGB'); mix.blend_type = 'MULTIPLY'; mix.inputs['Fac'].default_value = noise
        mix.inputs['Color1'].default_value = (*color, 1)
        nt.links.new(tex.outputs['Fac'], mix.inputs['Color2']); nt.links.new(mix.outputs['Color'], b.inputs['Base Color'])
        rr = nt.nodes.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = rough - 0.15; rr.inputs['To Max'].default_value = min(1, rough + 0.2)
        nt.links.new(tex.outputs['Fac'], rr.inputs['Value']); nt.links.new(rr.outputs['Result'], b.inputs['Roughness'])
        if bump:
            bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump
            nt.links.new(tex.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

FLAT = mode == 'blockout'
def box(name, size, loc, m, bevel=True):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel and not FLAT:   # bevel kecil = tepi menangkap cahaya, ciri "render mahal"
        bv = o.modifiers.new('bv', 'BEVEL'); bv.width = 0.03; bv.segments = 3
        bpy.ops.object.shade_smooth_by_angle() if hasattr(bpy.ops.object, 'shade_smooth_by_angle') else None
    o.data.materials.append(m); return o

# 1. BOXES: ukuran dulu (kamar 4x4x3 dengan meja, rak, kasur)
C = dict(floor=(0.55, 0.42, 0.3), wall=(0.62, 0.66, 0.7), desk=(0.45, 0.3, 0.2), bed=(0.25, 0.35, 0.55), shelf=(0.4, 0.28, 0.18))
if FLAT:
    M = {k: mat(k, v, 1.0) for k, v in C.items()}
else:   # 3. MATERIALS: kayu, cat dinding, kain, logam, beton
    M = dict(floor=mat('floor', C['floor'], 0.45, noise=0.35, bump=0.03), wall=mat('wall', (0.33, 0.36, 0.42), 0.8, noise=0.12, bump=0.05),
             desk=mat('desk', C['desk'], 0.5, noise=0.3, bump=0.1), bed=mat('bed', C['bed'], 0.95, noise=0.25, bump=0.3),
             shelf=mat('shelf', C['shelf'], 0.55, noise=0.3, bump=0.1))
box('floor', (4, 4.6, 0.1), (0, -0.3, -0.05), M['floor'], bevel=False)
if not FLAT:   # ruangan TERTUTUP: plafon + dinding depan/kanan, supaya cahaya dunia tidak bocor (ciri render murahan)
    box('ceil', (4.2, 4.8, 0.1), (0, -0.3, 3.05), M['wall'], bevel=False)
    box('wallF', (4.2, 0.1, 3.2), (0, -2.6, 1.5), M['wall'], bevel=False)
    box('wallR', (0.1, 4.8, 3.2), (2.05, -0.3, 1.5), M['wall'], bevel=False)
box('wallB', (4, 0.1, 3), (0, 2, 1.5), M['wall'], bevel=False)
box('wallL', (0.1, 4, 3), (-2, 0, 1.5), M['wall'], bevel=False)
box('desk', (1.4, 0.6, 0.08), (0.9, 1.6, 0.75), M['desk'])
for x in (0.3, 1.5): box('leg', (0.06, 0.5, 0.75), (x, 1.6, 0.375), M['desk'])
box('bed', (1.1, 2.0, 0.45), (-1.35, 0.6, 0.225), M['bed'])
box('pillow', (0.8, 0.35, 0.15), (-1.35, 1.35, 0.52), mat('pil', (0.9, 0.9, 0.88), 0.9, noise=0.1, bump=0.2))
box('shelf', (0.3, 1.2, 1.6), (-1.82, -0.9, 0.8), M['shelf'])

# MC Arka (GLB dari repo) berdiri di tengah
bpy.ops.import_scene.gltf(filepath='/home/user/repo/roblox-ai-story/mc-arka/arka.glb')
arka = [o for o in bpy.context.selected_objects if o.parent is None][0]
bpy.context.view_layer.update()
zs = [ (o.matrix_world @ Vector(c)).z for o in bpy.context.selected_objects if o.type == 'MESH' for c in o.bound_box ]
dims = max(zs) - min(zs); k = 1.5 / dims
arka.scale = [v * k for v in arka.scale]; bpy.context.view_layer.update()
zs = [ (o.matrix_world @ Vector(c)).z for o in bpy.context.selected_objects if o.type == 'MESH' for c in o.bound_box ]
arka.location = (0.2, 0.3, arka.location.z - min(zs)); arka.rotation_euler[2] = math.radians(-20)

if not FLAT:
    # 4. CLUTTER: yang membuat kamar terasa dihuni (buku, monitor, mug, poster, karpet, kotak)
    mon = box('monitor', (0.55, 0.04, 0.35), (1.0, 1.75, 1.05), mat('mon', (0.02, 0.02, 0.025), 0.25, 0.4))
    scr = box('screen', (0.5, 0.01, 0.3), (1.0, 1.72, 1.05), mat('scr', (0.05, 0.08, 0.1), 0.1), bevel=False)
    em = scr.data.materials[0].node_tree.nodes['Principled BSDF']; em.inputs['Emission Color'].default_value = (0.3, 0.6, 1, 1); em.inputs['Emission Strength'].default_value = 1.5
    box('mug', (0.08, 0.08, 0.1), (0.45, 1.5, 0.84), mat('mug', (0.8, 0.25, 0.2), 0.3))
    for i in range(14):   # buku warna-warni di rak, tinggi acak
        h = random.uniform(0.18, 0.28)
        box('book', (0.2, 0.05, h), (-1.8, -1.4 + i * 0.075, 0.42 + h / 2 if i < 7 else 0.95 + h / 2),
            mat('b%d' % i, random.choice([(0.6, 0.1, 0.1), (0.1, 0.3, 0.5), (0.8, 0.6, 0.1), (0.15, 0.4, 0.2), (0.9, 0.9, 0.85)]), 0.7))
    for z in (0.33, 0.86, 1.4): box('plank', (0.3, 1.2, 0.03), (-1.8, -0.9, z), M['shelf'])
    box('rug', (1.6, 1.2, 0.015), (0.3, -0.2, 0.008), mat('rug', (0.5, 0.15, 0.15), 1.0, noise=0.4, bump=0.4), bevel=False)
    box('poster', (0.6, 0.01, 0.85), (-0.6, 1.94, 1.7), mat('pos', (0.85, 0.55, 0.2), 0.6, noise=0.5), bevel=False)
    for i in range(3): box('crate', (0.3, 0.3, 0.25), (1.6 - i * 0.05, -1.4 + i * 0.1, 0.125 + i * 0.25), mat('cr%d' % i, (0.6, 0.45, 0.3), 0.8, noise=0.3, bump=0.1))
    box('lampbase', (0.12, 0.12, 0.3), (1.45, 1.65, 0.94), mat('lb', (0.1, 0.1, 0.1), 0.3, 0.8))

# 5. LIGHT
world = bpy.data.worlds.new('w'); sc.world = world; world.use_nodes = True
bg = world.node_tree.nodes['Background']
if FLAT:
    bg.inputs['Color'].default_value = (1, 1, 1, 1); bg.inputs['Strength'].default_value = 1.2   # terang merata = datar
else:
    bg.inputs['Color'].default_value = (0.25, 0.35, 0.6, 1); bg.inputs['Strength'].default_value = 0.025   # isi biru redup (malam)
    bpy.ops.object.light_add(type='POINT', location=(1.45, 1.6, 1.25))    # SATU lampu hangat praktis di meja
    L = bpy.context.object.data; L.energy = 90; L.color = (1.0, 0.72, 0.45); L.shadow_soft_size = 0.15
    bpy.ops.object.light_add(type='AREA', location=(-0.5, -2.5, 2.6))     # cahaya bulan dingin dari jendela (rim)
    A = bpy.context.object; A.location = (-1.2, -2.2, 2.6); A.data.energy = 4; A.data.color = (0.6, 0.7, 1.0); A.data.size = 1.0
    A.rotation_euler = (math.radians(55), 0, math.radians(-15))

if not FLAT:
    bpy.ops.object.light_add(type='SPOT', location=(-0.6, 1.6, 2.4))   # rim/kicker dari belakang kiri, memisahkan MC dari latar
    R = bpy.context.object; R.data.energy = 120; R.data.color = (0.55, 0.7, 1.0); R.data.spot_size = math.radians(35)
    R.rotation_euler = (Vector((0.2, 0.3, 1.1)) - R.location).to_track_quat('-Z', 'Y').to_euler()
# 6. CAMERA: rendah sedikit, lensa 35mm, DOF ke wajah (versi video: push-in pelan)
bpy.ops.object.camera_add(location=(1.0, -3.0, 1.15) if FLAT else (1.55, -2.35, 1.1))
cam = bpy.context.object; sc.camera = cam; cam.data.lens = 30 if FLAT else 22
tgt = Vector((0.0, 0.6, 0.95)) if FLAT else Vector((-0.6, 0.2, 0.95)); cam.rotation_euler = (tgt - cam.location).to_track_quat('-Z', 'Y').to_euler()
if not FLAT:
    cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (Vector(arka.location) + Vector((0, 0, 1.3)) - cam.location).length
    cam.data.dof.aperture_fstop = 2.8
if not FLAT:   # glow halus pada sumber cahaya (bloom) lewat compositor
    try:
        sc.use_nodes = True; nt = sc.node_tree; rl = nt.nodes['Render Layers']; comp = nt.nodes['Composite']
        gl = nt.nodes.new('CompositorNodeGlare'); gl.glare_type = 'FOG_GLOW'; gl.threshold = 1.0; gl.size = 7
        nt.links.new(rl.outputs['Image'], gl.inputs['Image']); nt.links.new(gl.outputs['Image'], comp.inputs['Image'])
    except Exception as e: print('glare skipped', e)
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
print('done', out, 'arka_h', round(dims, 2))
