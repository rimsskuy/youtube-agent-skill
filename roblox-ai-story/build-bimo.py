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
    skin=(0.62, 0.32, 0.17), hair=(0.022, 0.012, 0.007),
    top=(0.045, 0.048, 0.056),        # dark heather grey sweatshirt
    topRib=(0.032, 0.034, 0.04), emblem=(0.058, 0.062, 0.07),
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
    hair=mat('hair', COL['hair'], 0.45, coat=0.15, sheen=0.15, aniso=0.5),
    top=mat('sweatshirt', COL['top'], 0.92, sheen=0.25, bump=0.25),
    rib=mat('rib', COL['topRib'], 0.9, bump=0.35, bump_scale=140),
    emblem=mat('emblem', COL['emblem'], 0.8),
    tee=mat('tee', (0.62, 0.6, 0.56), 0.9, bump=0.2, bump_scale=120),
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
rbox('teeHem', (1.98, 0.98, 0.22), B(0, -1.08, 0), M['tee'], 0.05, torso)  # longline tee peeking out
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
head = rbox('head', (1.32, 1.32, 1.34), B(0, 0.68, 0), M['skin'], 0.36, headPiv, seg=6)
for v in head.data.vertices:  # jaw: taper the lower third a little
    if v.co.z < -0.2: f = 1 - 0.09 * min(1, (-0.2 - v.co.z) / 0.47); v.co.x *= f; v.co.y = v.co.y * f if v.co.y > 0 else v.co.y * (1 - (1 - f) * 0.4)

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
random.seed(11)
# base volume the locks grow out of (rounded, a little wider than the head)
rbox('hairCap', (1.5, 1.48, 0.5), B(0, 0.72, -0.03), M['hair'], 0.24, hairPiv)
rbox('hairBack', (1.46, 0.3, 0.9), B(0, 0.3, -0.6), M['hair'], 0.14, hairPiv)
for sx in (-1, 1):
    rbox(f'hairSide{sx}', (0.1, 1.1, 0.75), B(sx * 0.68, 0.32, -0.08), M['hair'], 0.05, hairPiv)


def edge(th, puff):
    """point on the rounded-square head outline at azimuth th (0 = front), pushed out by puff."""
    x, z = math.sin(th), math.cos(th)
    k = (0.66 + puff) / max(abs(x), abs(z)) ** 0.85  # superellipse-ish: rounder than the box
    return x * k * 0.95, z * k * 0.95


def tip_y(th):
    """fringe stops above the brows (~+0.17), sides cover the ears, back falls to the nape."""
    f = abs(math.cos(th))
    return (0.3 if math.cos(th) > 0 else -0.1) * f + 0.02 * (1 - f)


# messy, fluffy layers: thin locks fanning from the crown, puffing out, tips blunt and random
for layer, (n, w, puff, drop) in enumerate([(40, 0.12, 0.2, 1.0), (32, 0.14, 0.26, 0.55), (22, 0.13, 0.22, 0.25)]):
    for i in range(n):
        th = (i + random.uniform(-0.35, 0.35)) / n * 2 * math.pi
        front = math.cos(th) > 0.55
        ex, ez = edge(th, puff + random.uniform(-0.04, 0.05))
        ty = 0.98 - (0.98 - tip_y(th)) * drop + random.uniform(-0.05, 0.05)
        sweep = (-0.16 if front else 0.0) * drop                         # fringe swept to one side
        cx, cz = math.sin(th) * 0.12, math.cos(th) * 0.12 - 0.08
        pts = [(cx, 1.0, cz),
               (ex * 0.8, 1.02 - 0.08 * drop, ez * 0.8),
               (ex * 1.02 + sweep * 0.5, 0.86 - 0.25 * drop, ez * 1.02),
               (ex * 0.96 + sweep, ty, ez * 0.97 + (0.04 if front else 0))]
        lock(pts, w, random.uniform(-0.5, 0.5))
# a few loose tufts on top for the messy silhouette
for i in range(9):
    th = random.uniform(0, 2 * math.pi); r = random.uniform(0.1, 0.4)
    x, z = math.sin(th) * r, math.cos(th) * r - 0.05
    lock([(x * 0.5, 0.98, z * 0.5), (x, 1.12, z), (x * 1.5, 1.08, z * 1.5 + 0.06)], 0.1, random.uniform(-1, 1))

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
