"""BIMO v2 model, built in Blender (bpy). Exports mascot/bimo.glb and renders the character sheet.

usage: python3 build-bimo.py [--render]      (faces come from mascot/faces/*.png, made by render-faces.mjs)
Node names (Bimo, body, legL, legR, torso, armL, armR, headPiv, head, face, hair) are the contract
mascot.js relies on for posing; keep them.
"""
import bpy, bmesh, math, os, sys
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'mascot')
FACES = os.path.join(OUT, 'faces')
RENDER = '--render' in sys.argv

COL = dict(
    skin=(0.62, 0.32, 0.17), hair=(0.018, 0.011, 0.007),
    top=(0.045, 0.048, 0.056),        # dark heather grey sweatshirt
    topRib=(0.032, 0.034, 0.04), emblem=(0.075, 0.08, 0.09),
    pants=(0.03, 0.032, 0.036), shoe=(0.86, 0.85, 0.82), sole=(0.95, 0.94, 0.9), shoeAcc=(0.35, 0.36, 0.38),
)

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene


# ---------- helpers ----------
def mat(name, rgb, rough=0.6, coat=0.0, sheen=0.0, bump=0.0, bump_scale=60.0, aniso=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n = m.node_tree.nodes; bsdf = n['Principled BSDF']
    bsdf.inputs['Base Color'].default_value = (*rgb, 1)
    bsdf.inputs['Roughness'].default_value = rough
    bsdf.inputs['Coat Weight'].default_value = coat
    bsdf.inputs['Sheen Weight'].default_value = sheen
    bsdf.inputs['Anisotropic'].default_value = aniso
    if bump:  # knit / weave micro-detail (render only; three.js adds its own normal map)
        tex = n.new('ShaderNodeTexNoise'); tex.inputs['Scale'].default_value = bump_scale; tex.inputs['Detail'].default_value = 6
        b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump
        m.node_tree.links.new(tex.outputs['Fac'], b.inputs['Height'])
        m.node_tree.links.new(b.outputs['Normal'], bsdf.inputs['Normal'])
    return m


def rbox(name, size, loc, m, bevel=0.12, parent=None, seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0))
    o = bpy.context.object; o.name = name
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bevel:
        mod = o.modifiers.new('bevel', 'BEVEL'); mod.width = min(bevel, *(s / 2 - 0.005 for s in size)); mod.segments = seg; mod.harden_normals = True  # flat faces stay flat (no shading square behind the face decal)
        bpy.ops.object.modifier_apply(modifier='bevel')
    bpy.ops.object.shade_smooth()
    o.data.materials.append(m)
    o.parent = parent; o.location = loc
    return o


def empty(name, loc, parent=None):
    o = bpy.data.objects.new(name, None); S.collection.objects.link(o)
    o.parent = parent; o.location = loc
    return o


# Y-up three.js coords -> Blender Z-up: (x, y, z) -> (x, -z, y)
def B(x, y, z): return Vector((x, -z, y))


# ---------- materials ----------
M = dict(
    skin=mat('skin', COL['skin'], 0.38, coat=0.15),
    hair=mat('hair', COL['hair'], 0.42, coat=0.12, aniso=0.5),
    top=mat('sweatshirt', COL['top'], 0.92, sheen=0.25, bump=0.25),
    rib=mat('rib', COL['topRib'], 0.9, bump=0.35, bump_scale=140),
    emblem=mat('emblem', COL['emblem'], 0.8),
    pants=mat('cargo', COL['pants'], 0.88, bump=0.3, bump_scale=90),
    shoe=mat('shoe', COL['shoe'], 0.45), sole=mat('sole', COL['sole'], 0.6), shoeAcc=mat('shoeAccent', COL['shoeAcc'], 0.5),
)

# ---------- rig + body (same dimensions as charlib.makeChar) ----------
root = empty('Bimo', (0, 0, 0))
body = empty('body', (0, 0, 0), root)


def leg(name, x):
    p = empty(name, B(x, 2, 0), body)
    rbox(name + '_mesh', (0.98, 0.98, 2.0), B(0, -1, 0), M['pants'], 0.12, p)
    rbox(name + '_pocket', (0.08, 0.5, 0.55), B(0.5 * (1 if x > 0 else -1), -0.75, 0), M['pants'], 0.04, p)
    rbox(name + '_cuff', (1.02, 1.02, 0.24), B(0, -1.6, 0), M['rib'], 0.06, p)
    rbox(name + '_shoe', (1.08, 1.26, 0.5), B(0, -1.78, 0.1), M['shoe'], 0.18, p)
    rbox(name + '_sole', (1.12, 1.32, 0.16), B(0, -1.98, 0.1), M['sole'], 0.05, p)
    rbox(name + '_heel', (1.1, 0.42, 0.3), B(0, -1.74, -0.36), M['shoeAcc'], 0.08, p)
    rbox(name + '_toe', (1.0, 0.3, 0.14), B(0, -1.92, 0.66), M['shoeAcc'], 0.05, p)
    return p


leg('legL', -0.5); leg('legR', 0.5)
torso = rbox('torso', (2.0, 1.0, 2.0), B(0, 3, 0), M['top'], 0.16, body)
rbox('hem', (2.04, 1.04, 0.26), B(0, -0.88, 0), M['rib'], 0.08, torso)
# crew-neck collar: flat ring around the neck
bpy.ops.mesh.primitive_torus_add(major_radius=0.42, minor_radius=0.09, location=(0, 0, 0))
collar = bpy.context.object; collar.name = 'collar'; collar.scale = (1.05, 0.95, 0.7)
bpy.ops.object.shade_smooth(); collar.data.materials.append(M['rib']); collar.parent = torso; collar.location = B(0, 1.0, 0)
# small tone-on-tone chest mark (speech bubble with three dots)
rbox('emblem', (0.24, 0.02, 0.16), B(0.5, 0.48, 0.5), M['emblem'], 0.06, torso)
for i in range(3):
    rbox(f'emblem_dot{i}', (0.03, 0.015, 0.03), B(0.445 + i * 0.055, 0.48, 0.511), M['top'], 0.0, torso)
# soft fabric folds on the front
for sx in (-1, 1):
    f = rbox(f'fold{sx}', (0.06, 0.04, 1.2), B(sx * 0.55, -0.2, 0.5), M['top'], 0.02, torso); f.rotation_euler.y = sx * 0.12


def arm(name, x):
    p = empty(name, B(x, 4, 0), body)
    rbox(name + '_mesh', (0.98, 0.98, 1.66), B(0, -0.83, 0), M['top'], 0.14, p)
    rbox(name + '_cuff', (1.02, 1.02, 0.3), B(0, -1.62, 0), M['rib'], 0.08, p)
    rbox(name + '_hand', (0.9, 0.9, 0.5), B(0, -1.9, 0), M['skin'], 0.2, p)
    return p


arm('armL', -1.5); arm('armR', 1.5)
rbox('neck', (0.7, 0.7, 0.22), B(0, 4.02, 0), M['skin'], 0.05, body)

headPiv = empty('headPiv', B(0, 4, 0), body)
head = rbox('head', (1.32, 1.32, 1.3), B(0, 0.68, 0), M['skin'], 0.38, headPiv, seg=6)

# face decal: transparent plane on the flat front of the head; three.js swaps its map per expression
fm = bpy.data.materials.new('face'); fm.use_nodes = True
nt = fm.node_tree; bsdf = nt.nodes['Principled BSDF']
img = nt.nodes.new('ShaderNodeTexImage')
img.image = bpy.data.images.load(os.path.join(FACES, 'face-cool.png'))
nt.links.new(img.outputs['Color'], bsdf.inputs['Base Color']); nt.links.new(img.outputs['Alpha'], bsdf.inputs['Alpha'])
bsdf.inputs['Roughness'].default_value = 0.5
fm.surface_render_method = 'BLENDED'
bpy.ops.mesh.primitive_plane_add(size=1.0)
face = bpy.context.object; face.name = 'face'
face.rotation_euler = (math.pi / 2, 0, 0); bpy.ops.object.transform_apply(rotation=True)
face.data.materials.append(fm); face.parent = head; face.location = B(0, 0, 0.662)

# ---------- hair: tapered ribbon locks (bezier + flat elliptical bevel profile) ----------
prof = bpy.data.curves.new('lockProfile', 'CURVE'); prof.dimensions = '2D'
sp = prof.splines.new('BEZIER'); sp.bezier_points.add(3); sp.use_cyclic_u = True
for i, (px, py) in enumerate([(1, 0), (0, 0.42), (-1, 0), (0, -0.42)]):
    bp = sp.bezier_points[i]; bp.co = (px, py, 0); bp.handle_left_type = bp.handle_right_type = 'AUTO'
profObj = bpy.data.objects.new('lockProfile', prof); S.collection.objects.link(profObj)
hairPiv = empty('hair', B(0, 0.68, 0), headPiv)   # head-centre space; top of head = +0.65
locks = []


def lock(pts, width, twist=0.0):
    """pts: three.js-space points root->tip (head-centre space). width: root half-width."""
    cu = bpy.data.curves.new('lock', 'CURVE'); cu.dimensions = '3D'
    cu.bevel_mode = 'OBJECT'; cu.bevel_object = profObj; cu.use_fill_caps = True
    cu.resolution_u = 10; cu.twist_mode = 'MINIMUM'
    s = cu.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1)
    n = len(pts)
    for i, p in enumerate(pts):
        bp = s.bezier_points[i]; bp.co = B(p[0], p[1] + 4.68, p[2])  # head centre in world
        bp.handle_left_type = bp.handle_right_type = 'AUTO'
        t = i / (n - 1)
        bp.radius = width * (1 - t) ** 0.7 + 0.03  # soft, not needle-sharp, tips
        bp.tilt = twist
    o = bpy.data.objects.new('lock', cu); S.collection.objects.link(o)
    locks.append(o)


import random
random.seed(7)
# base cap that the locks grow out of
cap = rbox('hairCap', (1.42, 1.4, 0.4), B(0, 0.7, -0.03), M['hair'], 0.18, hairPiv)
rbox('hairBack', (1.42, 0.26, 0.8), B(0, 0.34, -0.6), M['hair'], 0.12, hairPiv)
for sx in (-1, 1):
    rbox(f'hairSide{sx}', (0.07, 1.08, 0.5), B(sx * 0.685, 0.45, -0.08), M['hair'], 0.03, hairPiv)

# top: rows of locks flowing forward, tips stay low -> messy textured crop, no spiky crown
for r in range(5):
    for i in range(6):
        x = -0.55 + i * 0.22 + (r % 2) * 0.08 + random.uniform(-0.04, 0.04)
        z0 = -0.62 + r * 0.2
        ln = 0.5 + random.uniform(-0.06, 0.08)
        up = 0.1 - r * 0.03
        lock([(x, 0.8, z0), (x * 1.04, 0.9 + up, z0 + ln * 0.5), (x * 1.08 - 0.04, 0.84 + up, z0 + ln)], 0.16, random.uniform(-0.4, 0.4))
# fringe: overlapping locks swept to one side, varied lengths, tips stop above the brows (brows at ~+0.17)
for i, x in enumerate([-0.54, -0.36, -0.18, 0.0, 0.18, 0.36, 0.54]):
    sweep = -0.1 - i * 0.025
    tip = 0.34 + random.uniform(-0.04, 0.06) + (0.06 if i in (0, 6) else 0)
    lock([(x, 0.9, 0.42), (x + sweep * 0.4, 0.78, 0.72), (x + sweep, tip, 0.74)], 0.15, random.uniform(-0.2, 0.2))
# temples + over the ears
for sx in (-1, 1):
    for z in (0.32, 0.0, -0.32):
        lock([(sx * 0.66, 0.84, z), (sx * 0.76, 0.6, z + 0.04), (sx * 0.72, 0.3, z + 0.06)], 0.13)
# back: locks falling over the nape
for i in range(6):
    x = -0.55 + i * 0.22
    lock([(x, 0.82, -0.6), (x, 0.55, -0.78), (x * 0.95, 0.1, -0.72)], 0.15)

# convert locks to one mesh
bpy.ops.object.select_all(action='DESELECT')
for o in locks: o.select_set(True)
bpy.context.view_layer.objects.active = locks[0]
bpy.ops.object.convert(target='MESH')
bpy.ops.object.join()
hairMesh = bpy.context.object; hairMesh.name = 'hairLocks'
hairMesh.data.materials.clear(); hairMesh.data.materials.append(M['hair'])
bpy.ops.object.shade_smooth()
mw = hairMesh.matrix_world.copy(); hairMesh.parent = hairPiv; hairMesh.matrix_parent_inverse = hairPiv.matrix_world.inverted()
bpy.data.objects.remove(profObj)

# ---------- export ----------
os.makedirs(OUT, exist_ok=True)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'bimo.glb'), export_format='GLB', use_selection=True,
                          export_apply=True, export_yup=True)
print('exported', os.path.join(OUT, 'bimo.glb'))

if not RENDER:
    sys.exit(0)

# ---------- character sheet render (Cycles, soft studio) ----------
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = 48; S.cycles.use_denoising = True
S.render.resolution_x = S.render.resolution_y = 1024
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Punchy'
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.82, 0.8, 0.78, 1)
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.45


def area(name, loc, energy, size, color=(1, 1, 1)):
    ld = bpy.data.lights.new(name, 'AREA'); ld.energy = energy; ld.size = size; ld.color = color
    lo = bpy.data.objects.new(name, ld); S.collection.objects.link(lo); lo.location = loc
    lo.rotation_euler = (Vector((0, 0, 3)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()


area('key', (6, -10, 10), 2600, 4, (1, 0.95, 0.88))
area('fill', (-7, -6, 5), 500, 6, (0.9, 0.95, 1))
area('rim', (-4, 8, 9), 1500, 3, (0.85, 0.9, 1))
bpy.ops.mesh.primitive_plane_add(size=60); floor = bpy.context.object
fmat = mat('floor', (0.8, 0.78, 0.76), 0.9); floor.data.materials.append(fmat)

cd = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cd); S.collection.objects.link(cam); S.camera = cam


def shot(name, rot, tgt, dist, lens, height):
    root.rotation_euler.z = rot
    cam.location = (0, -dist, height); cd.lens = lens
    cam.rotation_euler = (Vector(tgt) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    S.render.filepath = os.path.join(OUT, name + '.png'); bpy.ops.render.render(write_still=True)
    print('rendered', name)


full = ((0, 0, 3.05), 26, 92, 4.2)

head_ = ((0, 0, 4.95), 11.5, 125, 5.15)
shots = [('turn-front', 0, *full), ('turn-34', 0.6, *full), ('turn-side', math.pi / 2, *full), ('turn-back', math.pi, *full),
         ('face-cool', 0, *head_), ('head-34', 0.5, *head_)]
only = [a.split('=')[1] for a in sys.argv if a.startswith('--only=')]
for s_ in shots:
    if not only or s_[0] in only[0].split(','):
        shot(*s_)
