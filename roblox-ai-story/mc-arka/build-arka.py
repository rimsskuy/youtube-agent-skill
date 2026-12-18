"""ARKA: new channel MC, built in Blender (bpy 4.2). Exports mc-arka/arka.glb; --render makes the sample sheets.

usage:  python3 make-faces.py && python3 build-arka.py [--render] [--only=hero,turn,faces,thumb] [--out=DIR] [--samples=N]
Node names (Arka, body, legL, legR, torso, armL, armR, headPiv, head, face, hair) follow the same contract as
Bimo (mascot.js / charlib.pose), so any scene that poses Bimo can pose Arka.
Design brief and research: MC-ARKA.md.
"""
import bpy, math, os, sys, random
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
FACES = os.path.join(HERE, 'faces')
ARGS = {a.split('=')[0]: (a.split('=') + [''])[1] for a in sys.argv if a.startswith('--')}
RENDER = '--render' in ARGS
OUTDIR = ARGS.get('--out') or os.path.join(HERE, 'renders')
SAMPLES = int(ARGS.get('--samples') or 128)
ONLY = ARGS.get('--only', '').split(',') if ARGS.get('--only') else None


def lin(hexs):  # sRGB hex -> linear rgb
    c = [int(hexs[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


PALETTE = dict(   # sRGB, see MC-ARKA.md
    skin='#d99a6c', hairBase='#151b2f', hairAccent='#2a9d98', pin='#cfd6dc', pinEnamel='#2a9d98',
    hoodie='#1f5b62', hoodieRib='#184a50', hoodieDark='#17474d', string='#ece6da', tee='#ece6da',
    pants='#2a2c31', pantsSeam='#3a3d44', shoe='#f3f0ea', sole='#e9e4da', shoeTab='#2a9d98', lace='#d9d4ca',
)
COL = {k: lin(v) for k, v in PALETTE.items()}

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene


def mat(name, rgb, rough=0.6, coat=0.0, sheen=0.0, bump=0.0, bump_scale=60.0, aniso=0.0, metal=0.0, vcol=False):
    m = bpy.data.materials.new(name); m.use_nodes = True
    n = m.node_tree.nodes; bsdf = n['Principled BSDF']
    bsdf.inputs['Base Color'].default_value = (*rgb, 1)
    bsdf.inputs['Roughness'].default_value = rough
    bsdf.inputs['Metallic'].default_value = metal
    bsdf.inputs['Coat Weight'].default_value = coat
    bsdf.inputs['Sheen Weight'].default_value = sheen
    bsdf.inputs['Anisotropic'].default_value = aniso
    if vcol:   # per-vertex colour (two-tone hair); exported to glTF as COLOR_0
        a = n.new('ShaderNodeVertexColor'); a.layer_name = 'Col'
        m.node_tree.links.new(a.outputs['Color'], bsdf.inputs['Base Color'])
    if bump:
        tex = n.new('ShaderNodeTexNoise'); tex.inputs['Scale'].default_value = bump_scale; tex.inputs['Detail'].default_value = 6
        b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump
        m.node_tree.links.new(tex.outputs['Fac'], b.inputs['Height']); m.node_tree.links.new(b.outputs['Normal'], bsdf.inputs['Normal'])
    return m


def rbox(name, size, loc, m, bevel=0.12, parent=None, seg=4, rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0))
    o = bpy.context.object; o.name = name
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bevel:
        mod = o.modifiers.new('bevel', 'BEVEL'); mod.width = min(bevel, *(s / 2 - 0.005 for s in size)); mod.segments = seg; mod.harden_normals = True
        bpy.ops.object.modifier_apply(modifier='bevel')
    bpy.ops.object.shade_smooth()
    o.data.materials.append(m); o.parent = parent; o.location = loc
    if rot: o.rotation_euler = rot
    return o


def cyl(name, r, depth, loc, m, parent=None, rot=(0, 0, 0), verts=24):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, vertices=verts, location=(0, 0, 0))
    o = bpy.context.object; o.name = name; bpy.ops.object.shade_smooth()
    o.data.materials.append(m); o.parent = parent; o.location = loc; o.rotation_euler = rot
    return o


def empty(name, loc, parent=None):
    o = bpy.data.objects.new(name, None); S.collection.objects.link(o); o.parent = parent; o.location = loc
    return o


def B(x, y, z): return Vector((x, -z, y))   # three.js Y-up -> Blender Z-up


M = dict(
    skin=mat('skin', COL['skin'], 0.4, coat=0.12),
    hair=mat('hair', COL['hairBase'], 0.38, coat=0.25, sheen=0.2, aniso=0.6, vcol=True),
    pin=mat('pin', COL['pin'], 0.22, metal=1.0), pinEnamel=mat('pinEnamel', COL['pinEnamel'], 0.3, coat=0.6),
    hoodie=mat('hoodie', COL['hoodie'], 0.9, sheen=0.35, bump=0.22),
    rib=mat('hoodieRib', COL['hoodieRib'], 0.9, bump=0.35, bump_scale=150),
    pocket=mat('hoodiePocket', COL['hoodieDark'], 0.92, sheen=0.3, bump=0.22),
    string=mat('drawstring', COL['string'], 0.75), aglet=mat('aglet', COL['pin'], 0.25, metal=1.0),
    tee=mat('tee', COL['tee'], 0.9, bump=0.15, bump_scale=120),
    pants=mat('cargo', COL['pants'], 0.88, bump=0.3, bump_scale=90), seam=mat('cargoSeam', COL['pantsSeam'], 0.85),
    shoe=mat('shoe', COL['shoe'], 0.42), sole=mat('sole', COL['sole'], 0.65), tab=mat('shoeTab', COL['shoeTab'], 0.4), lace=mat('lace', COL['lace'], 0.8),
)

# ---------------- rig + body (R6 proportions, same as charlib.makeChar / Bimo) ----------------
root = empty('Arka', (0, 0, 0))
body = empty('body', (0, 0, 0), root)


def leg(name, x):
    sx = 1 if x > 0 else -1
    p = empty(name, B(x, 2, 0), body)
    rbox(name + '_mesh', (0.98, 0.98, 2.0), B(0, -1, 0), M['pants'], 0.12, p)
    rbox(name + '_pocket', (0.07, 0.52, 0.56), B(0.5 * sx, -0.78, 0.02), M['pants'], 0.04, p)       # cargo pocket
    rbox(name + '_flap', (0.08, 0.56, 0.1), B(0.51 * sx, -0.5, 0.02), M['seam'], 0.03, p)
    rbox(name + '_knee', (0.9, 0.02, 0.04), B(0, -1.12, 0.5), M['seam'], 0.0, p)                    # knee seam
    rbox(name + '_cuff', (1.02, 1.02, 0.22), B(0, -1.62, 0), M['seam'], 0.06, p)
    rbox(name + '_shoe', (1.08, 1.28, 0.5), B(0, -1.78, 0.1), M['shoe'], 0.18, p)
    rbox(name + '_sole', (1.12, 1.34, 0.16), B(0, -1.98, 0.1), M['sole'], 0.05, p)
    rbox(name + '_tab', (1.1, 0.36, 0.32), B(0, -1.72, -0.4), M['tab'], 0.08, p)                    # teal heel tab
    for i in range(3):                                                                              # laces
        rbox(f'{name}_lace{i}', (0.5, 0.06, 0.04), B(0, -1.56 - i * 0.02, 0.36 + i * 0.12), M['lace'], 0.0, p)
    rbox(name + '_swish', (0.02, 0.56, 0.1), B(0.55 * sx, -1.8, 0.16), M['tab'], 0.0, p, rot=(0.25 * sx, 0, 0))  # side stripe
    return p


leg('legL', -0.5); leg('legR', 0.5)
torso = rbox('torso', (2.0, 1.0, 2.0), B(0, 3, 0), M['hoodie'], 0.16, body)
rbox('hem', (2.04, 1.04, 0.26), B(0, -0.88, 0), M['rib'], 0.08, torso)
rbox('teeHem', (1.98, 0.98, 0.2), B(0, -1.08, 0), M['tee'], 0.05, torso)                            # tee peeking out
rbox('pocket', (1.3, 0.04, 0.62), B(0, -0.45, 0.51), M['pocket'], 0.03, torso)                       # kangaroo pocket
for sx in (-1, 1):
    rbox(f'pocketEdge{sx}', (0.05, 0.05, 0.62), B(sx * 0.62, -0.45, 0.53), M['rib'], 0.0, torso, rot=(0, -sx * 0.25, 0))
# hood: rolled collar sitting around the neck + soft hood mass on the back
bpy.ops.mesh.primitive_torus_add(major_radius=0.5, minor_radius=0.15, location=(0, 0, 0))
hood = bpy.context.object; hood.name = 'hoodRoll'; hood.scale = (1.12, 0.95, 0.85)
bpy.ops.object.shade_smooth(); hood.data.materials.append(M['hoodie']); hood.parent = torso; hood.location = B(0, 1.02, -0.05)
rbox('hoodBack', (1.3, 0.34, 0.9), B(0, 0.62, -0.58), M['hoodie'], 0.15, torso, rot=(0.18, 0, 0))
# drawstrings with metal aglets
for sx in (-1, 1):
    st = cyl(f'string{sx}', 0.03, 0.7, B(sx * 0.2, 0.58, 0.53), M['string'], torso, rot=(0, sx * 0.08, 0))
    cyl(f'aglet{sx}', 0.034, 0.1, B(sx * 0.23, 0.2, 0.53), M['aglet'], torso)
# brand mark "//" (echoes the two hair pins): tone-on-tone print, left chest
for i in range(2):
    rbox(f'mark{i}', (0.045, 0.02, 0.24), B(0.44 + i * 0.1, 0.5, 0.505), M['string'], 0.0, torso, rot=(0, -0.42, 0))
for sx in (-1, 1):   # soft fabric folds
    f = rbox(f'fold{sx}', (0.05, 0.03, 1.0), B(sx * 0.78, 0.05, 0.5), M['hoodie'], 0.015, torso); f.rotation_euler = (0, sx * 0.1, 0)


def arm(name, x):
    p = empty(name, B(x, 4, 0), body)
    rbox(name + '_mesh', (0.98, 0.98, 1.66), B(0, -0.83, 0), M['hoodie'], 0.14, p)
    rbox(name + '_cuff', (1.02, 1.02, 0.3), B(0, -1.62, 0), M['rib'], 0.08, p)
    rbox(name + '_hand', (0.9, 0.9, 0.5), B(0, -1.9, 0), M['skin'], 0.2, p)
    return p


arm('armL', -1.5); arm('armR', 1.5)
rbox('neck', (0.7, 0.7, 0.22), B(0, 4.02, 0), M['skin'], 0.05, body)

headPiv = empty('headPiv', B(0, 4, 0), body)
head = rbox('head', (1.32, 1.32, 1.34), B(0, 0.68, 0), M['skin'], 0.36, headPiv, seg=6)
for v in head.data.vertices:  # gently tapered jaw
    if v.co.z < -0.2:
        f = 1 - 0.1 * min(1, (-0.2 - v.co.z) / 0.47); v.co.x *= f
        v.co.y = v.co.y * f if v.co.y > 0 else v.co.y * (1 - (1 - f) * 0.4)

fm = bpy.data.materials.new('face'); fm.use_nodes = True
nt = fm.node_tree; bsdf = nt.nodes['Principled BSDF']
img = nt.nodes.new('ShaderNodeTexImage'); img.image = bpy.data.images.load(os.path.join(FACES, 'face-cool.png'))
nt.links.new(img.outputs['Color'], bsdf.inputs['Base Color']); nt.links.new(img.outputs['Alpha'], bsdf.inputs['Alpha'])
bsdf.inputs['Roughness'].default_value = 0.5
fm.surface_render_method = 'BLENDED'
FACE_IMG = img
bpy.ops.mesh.primitive_plane_add(size=1.06)
face = bpy.context.object; face.name = 'face'
face.rotation_euler = (math.pi / 2, 0, 0); bpy.ops.object.transform_apply(rotation=True)
face.data.materials.append(fm); face.parent = head; face.location = B(0, -0.05, 0.662)

# ---------------- hair: two-tone layered anime locks ----------------
prof = bpy.data.curves.new('lockProfile', 'CURVE'); prof.dimensions = '2D'
sp = prof.splines.new('BEZIER'); sp.bezier_points.add(3); sp.use_cyclic_u = True
for i, (px, py) in enumerate([(1, 0), (0, 0.36), (-1, 0), (0, -0.36)]):
    bp = sp.bezier_points[i]; bp.co = (px, py, 0); bp.handle_left_type = bp.handle_right_type = 'AUTO'
profObj = bpy.data.objects.new('lockProfile', prof); S.collection.objects.link(profObj)
hairPiv = empty('hair', B(0, 0.68, 0), headPiv)
NAVY, TEAL = COL['hairBase'], COL['hairAccent']
locks = []   # (object, accent amount 0..1, start colour fraction)


def lock(pts, width, twist=0.0, accent=0.0):
    cu = bpy.data.curves.new('lock', 'CURVE'); cu.dimensions = '3D'
    cu.bevel_mode = 'OBJECT'; cu.bevel_object = profObj; cu.use_fill_caps = True
    cu.resolution_u = 12; cu.twist_mode = 'MINIMUM'
    s = cu.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1)
    n = len(pts)
    for i, p in enumerate(pts):
        bp = s.bezier_points[i]; bp.co = B(p[0], p[1] + 4.68, p[2]); bp.handle_left_type = bp.handle_right_type = 'AUTO'
        t = i / (n - 1); bp.radius = width * (1 - t) ** 1.05 + 0.012; bp.tilt = twist
    o = bpy.data.objects.new('lock', cu); S.collection.objects.link(o)
    locks.append((o, accent, B(pts[0][0], pts[0][1] + 4.68, pts[0][2]), B(pts[-1][0], pts[-1][1] + 4.68, pts[-1][2])))


random.seed(7)
caps = [rbox('hairCap', (1.54, 1.52, 0.52), B(0, 0.74, -0.04), M['hair'], 0.25, hairPiv),
        rbox('hairBack', (1.5, 0.32, 0.95), B(0, 0.3, -0.62), M['hair'], 0.14, hairPiv)]
for sx in (-1, 1):
    caps.append(rbox(f'hairSide{sx}', (0.1, 1.1, 0.75), B(sx * 0.69, 0.34, -0.1), M['hair'], 0.05, hairPiv))


def edge(th, puff):
    x, z = math.sin(th), math.cos(th)
    k = (0.66 + puff) / max(abs(x), abs(z)) ** 0.85
    return x * k * 0.95, z * k * 0.95


def tip_y(th):
    """fringe tips just over the brows, side locks to the cheek, nape locks low at the back."""
    c = math.cos(th)
    if c > 0.55: return 0.2
    if c > -0.3: return -0.05 - 0.12 * (0.55 - c)
    return -0.18


def P(r, th, y):   # point at radius r (head-outline space) around azimuth th, height y
    ex, ez = edge(th, r)
    return (ex, y, ez)


# 1) under-layer: teal locks around the sides and nape (the hidden colour that flashes when he moves)
for i in range(18):
    th = math.pi * 0.32 + (i + random.uniform(-0.3, 0.3)) / 18 * math.pi * 1.36
    lock([(math.sin(th) * 0.1, 0.9, math.cos(th) * 0.1 - 0.08), P(0.1, th, 0.82), P(0.17, th, 0.42),
          P(0.2, th + 0.05, tip_y(th) - 0.1)], 0.2, random.uniform(-0.3, 0.3), accent=1.0)
# 2) volume shell: wide flat locks from the crown, puffed out, tips flicking outward
for layer, (n, w, puff, drop) in enumerate([(24, 0.25, 0.3, 1.0), (18, 0.24, 0.38, 0.6), (12, 0.22, 0.34, 0.32)]):
    for i in range(n):
        th = (i + 0.5 * layer + random.uniform(-0.25, 0.25)) / n * 2 * math.pi
        if math.cos(th) > 0.62 and drop == 1.0: continue          # the fringe is placed by hand below
        ty = 1.0 - (1.0 - tip_y(th)) * drop + random.uniform(-0.04, 0.04)
        pf = puff + random.uniform(-0.03, 0.05)
        lock([(math.sin(th) * 0.1, 1.04, math.cos(th) * 0.1 - 0.1), P(pf * 0.55, th, 1.08 - 0.05 * drop),
              P(pf, th, 0.88 - 0.22 * drop), P(pf + 0.1, th + random.uniform(-0.12, 0.12), ty)],
             w, random.uniform(-0.35, 0.35))
# 3) fringe: chunky pointed bangs swept toward his left, two with teal tips, stopping on the brow line
FRINGE = [(-0.52, 0.2, 0.0), (-0.34, 0.32, 0.0), (-0.15, 0.28, 0.6), (0.04, 0.34, 0.0), (0.22, 0.27, 0.0), (0.4, 0.31, 0.6), (0.56, 0.16, 0.0)]
for x, ty, acc in FRINGE:
    lock([(x * 0.3, 1.08, 0.12), (x * 0.75, 1.0, 0.62), (x + 0.1, 0.66, 0.84), (x + 0.24, ty, 0.8)],
         0.24, random.uniform(-0.2, 0.2), accent=acc)
for x, ty in [(-0.28, 0.4), (0.12, 0.42), (0.46, 0.4)]:        # second fringe layer for depth
    lock([(x * 0.3, 1.1, 0.0), (x * 0.8, 1.06, 0.55), (x + 0.12, 0.8, 0.9), (x + 0.26, ty, 0.88)], 0.2, 0.0)
# 4) side locks framing the face down to the cheek, flicking out
for sx in (-1, 1):
    for k, (z, ty) in enumerate([(0.42, -0.02), (0.18, -0.12), (-0.1, -0.08)]):
        lock([(sx * 0.3, 1.0, z * 0.5), (sx * 0.82, 0.86, z), (sx * 0.92, 0.36, z + 0.04), (sx * 1.0, ty, z + 0.1)],
             0.22, sx * 0.2, accent=0.5 if k == 1 else 0.0)
# 5) crown: pointed tufts for a spiky-but-soft silhouette + one cowlick
for i in range(8):
    th = random.uniform(0, 2 * math.pi); r = random.uniform(0.12, 0.42)
    x, z = math.sin(th) * r, math.cos(th) * r - 0.08
    lock([(x * 0.4, 1.02, z * 0.4), (x, 1.2, z), (x * 1.6, 1.22, z * 1.6)], 0.16, random.uniform(-1, 1))
lock([(0.0, 1.06, 0.0), (0.1, 1.34, -0.05), (0.32, 1.42, -0.2)], 0.1, 0.3)

# convert each lock to mesh and paint vertex colours: root navy -> tip teal for accent locks
meshes = []
for o, acc, r0, r1 in locks:
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.convert(target='MESH')
    me = o.data; vc = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
    L = (r1 - r0).length or 1
    for v in me.vertices:
        t = max(0.0, min(1.0, (v.co - r0).dot(r1 - r0) / (L * L)))
        k = acc * (min(1.0, max(0.0, (t - 0.25) / 0.6)) if acc < 1 else min(1.0, 0.35 + t))
        c = tuple(NAVY[j] + (TEAL[j] - NAVY[j]) * k for j in range(3))
        vc.data[v.index].color = (*c, 1)
    meshes.append(o)
for c in caps:
    vc = c.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
    for v in c.data.vertices: vc.data[v.index].color = (*NAVY, 1)
bpy.ops.object.select_all(action='DESELECT')
for o in meshes: o.select_set(True)
bpy.context.view_layer.objects.active = meshes[0]
bpy.ops.object.join()
hairMesh = bpy.context.object; hairMesh.name = 'hairLocks'
hairMesh.data.materials.clear(); hairMesh.data.materials.append(M['hair'])
bpy.ops.object.shade_smooth()
hairMesh.parent = hairPiv; hairMesh.matrix_parent_inverse = hairPiv.matrix_world.inverted()
bpy.data.objects.remove(profObj)

# signature: two slim metal hair pins with teal enamel, clipping the fringe back on his right side ("//")
for i in range(2):
    pn = rbox(f'pin{i}', (0.07, 0.06, 0.46), B(-0.3 - i * 0.15, 0.7 + i * 0.03, 0.9 - i * 0.04), M['pin'], 0.025, hairPiv, rot=(-0.25, 0.6, 0.0))
    rbox(f'pinEnamel{i}', (0.05, 0.03, 0.2), B(0, -0.035, 0.07), M['pinEnamel'], 0.01, pn)

# ---------------- export ----------------
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=os.path.join(HERE, 'arka.glb'), export_format='GLB', use_selection=True,
                          export_apply=True, export_yup=True, export_vertex_color='ACTIVE')
print('exported arka.glb')
if not RENDER:
    sys.exit(0)

# =====================================================================
#   SAMPLE RENDERS (Cycles). Three looks follow QUALITY_SETTINGS.md
# =====================================================================
os.makedirs(OUTDIR, exist_ok=True)
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = SAMPLES; S.cycles.use_denoising = True
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Punchy'
world = bpy.data.worlds.new('w'); S.world = world; world.use_nodes = True
BG = world.node_tree.nodes['Background']

# cyclorama: one sheet that is the floor and curves up into the back wall (no horizon line)
prof_ = [(-60 + i * 2.0, 0.0) for i in range(33)]                      # flat floor y=-60..4
prof_ += [(4 + 10 * math.sin(a), 10 * (1 - math.cos(a))) for a in [k / 24 * math.pi / 2 for k in range(1, 25)]]
prof_ += [(14, 10 + k * 3.0) for k in range(1, 20)]                    # wall up to z=67
verts, faces = [], []
for j, (y, z) in enumerate(prof_):
    verts += [(-80, y, z), (80, y, z)]
    if j: faces.append((2 * j - 2, 2 * j - 1, 2 * j + 1, 2 * j))
me_ = bpy.data.meshes.new('cyc'); me_.from_pydata(verts, [], faces)
cyc = bpy.data.objects.new('backdrop', me_); S.collection.objects.link(cyc)
for pl in me_.polygons: pl.use_smooth = True
floor = cyc
fmat = mat('floor', (0.5, 0.5, 0.5), 0.7)
cmat = fmat; cyc.data.materials.append(fmat)

lights = []


def clear_lights():
    for o in lights: bpy.data.objects.remove(o)
    lights.clear()


def light(kind, name, loc, energy, color, size=1.0, target=(0, 0, 3), angle=None):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = color
    if kind == 'AREA': ld.size = size
    if kind == 'SUN': ld.angle = angle or 0.05
    if kind == 'POINT': ld.shadow_soft_size = size
    lo = bpy.data.objects.new(name, ld); S.collection.objects.link(lo); lo.location = loc
    lo.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    lights.append(lo); return lo


def sun_at(el_deg, az_deg):
    el, az = math.radians(el_deg), math.radians(az_deg)
    return (math.cos(el) * math.sin(az) * 20, -math.cos(el) * math.cos(az) * 20, math.sin(el) * 20)


LOOK = {
    'studio': dict(bg='#d8d4cf', floor='#cfcac4', world=0.45, keys=[('AREA', 'key', (6, -10, 10), 2600, '#fff2e2', 4), ('AREA', 'fill', (-7, -6, 5), 520, '#e6efff', 6), ('AREA', 'rim', (-4, 8, 9), 1600, '#dfe8ff', 3)]),
    'cerah': dict(bg='#9cc6ff', floor='#a7c98a', world=0.9, keys=[('SUN', 'sun', sun_at(50, 30), 3.0, '#ffe2b5', 0), ('AREA', 'fill', (-7, -6, 5), 300, '#cfe3ff', 6), ('AREA', 'rim', (-4, 8, 9), 900, '#ffffff', 3)]),
    'hangat': dict(bg='#f0a86a', floor='#8a5a3c', world=0.55, keys=[('SUN', 'sun', sun_at(18, 55), 3.6, '#ffb070', 0), ('AREA', 'fill', (-7, -6, 4), 160, '#ffd9a8', 6), ('AREA', 'rim', (-5, 9, 7), 2200, '#ff9a50', 3)]),
    'malam': dict(bg='#1b2a55', floor='#141b30', world=0.25, keys=[('SUN', 'moon', sun_at(35, -40), 0.8, '#9db7ff', 0), ('POINT', 'lamp', (3.2, -3.0, 5.6), 1400, '#ffb46b', 0.6), ('AREA', 'rim', (-4, 8, 8), 900, '#7f9dff', 3)]),
}


def set_look(name):
    L = LOOK[name]; clear_lights()
    BG.inputs['Color'].default_value = (*lin(L['bg']), 1); BG.inputs['Strength'].default_value = L['world']
    fmat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*lin(L['bg']), 1)
    for kind, nm, loc, e, c, sz in L['keys']:
        light(kind, nm, loc, e, lin(c), size=sz or 1.0, angle=0.03 if nm == 'sun' else 0.08)
    if name == 'malam':  # warm bounce from the lamp onto his face, cool moon from the other side
        light('AREA', 'faceBounce', (1.5, -4, 4.8), 120, lin('#ffcf9a'), 2, target=(0, 0, 4.7))


cd = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cd); S.collection.objects.link(cam); S.camera = cam


def shoot(fname, rot, tgt, dist, lens, height, res=(1080, 1920), face_expr=None, dof=None, side=0.0):
    if face_expr: FACE_IMG.image = bpy.data.images.load(os.path.join(FACES, f'face-{face_expr}.png'), check_existing=True)
    root.rotation_euler.z = rot
    S.render.resolution_x, S.render.resolution_y = res
    cam.location = (side, -dist, height); cd.lens = lens
    cam.rotation_euler = (Vector(tgt) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    cd.dof.use_dof = bool(dof)
    if dof: cd.dof.focus_distance = (Vector(tgt) - cam.location).length; cd.dof.aperture_fstop = dof
    S.render.filepath = os.path.join(OUTDIR, fname + '.png'); bpy.ops.render.render(write_still=True)
    print('rendered', fname, flush=True)


FULL = ((0, 0, 3.0), 26, 70, 3.6)
HEAD = ((0, 0, 4.82), 9.5, 105, 4.95)
want = lambda k: not ONLY or k in ONLY

if want('turn'):
    set_look('studio')
    for nm, r in [('turn-front', 0), ('turn-34', 0.6), ('turn-side', math.pi / 2), ('turn-back', math.pi)]:
        shoot(nm, r, *FULL, res=(1080, 1620))
if want('hero'):
    for lk in ('cerah', 'hangat', 'malam'):
        set_look(lk)
        shoot(f'hero-{lk}', 0.42, (0, 0, 3.2), 15, 50, 2.0, res=(1080, 1920), face_expr={'cerah': 'smile', 'hangat': 'cool', 'malam': 'noticing'}[lk])
        shoot(f'close-{lk}', 0.3, (0, 0, 4.85), 8.2, 85, 4.7, res=(1080, 1920), face_expr={'cerah': 'grin', 'hangat': 'smirk', 'malam': 'scared'}[lk], dof=2.8)
if want('faces'):
    set_look('studio')
    for e in ('cool', 'smirk', 'grin', 'surprised', 'scared', 'determined', 'suspicious', 'cry', 'laugh', 'embarrassed'):
        shoot(f'face-{e}', 0.18, *HEAD, res=(1024, 1024), face_expr=e)

if want('thumb'):
    bimo_glb = os.path.join(HERE, '..', 'mascot', 'bimo.glb')
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=bimo_glb)
    bimo_objs = [o for o in bpy.data.objects if o not in before]
    for o in bimo_objs:
        if o.parent is None: o.location.x += 2.6; o.rotation_euler.z = -0.25
    root.location.x = -2.6; root.rotation_euler.z = 0.25
    FACE_IMG.image = bpy.data.images.load(os.path.join(FACES, 'face-cool.png'), check_existing=True)
    for lk in ('cerah', 'malam', 'hangat'):
        set_look(lk)
        for o in lights:   # same light for both: practical lamp centred between them
            if o.name in ('lamp', 'faceBounce'): o.location.x = 0
        S.render.resolution_x, S.render.resolution_y = 1080, 1920
        cam.location = (0, -21, 3.4); cd.lens = 42; cd.dof.use_dof = False
        cam.rotation_euler = (Vector((0, 0, 3.0)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
        S.render.filepath = os.path.join(OUTDIR, f'vs-bimo-{lk}.png'); bpy.ops.render.render(write_still=True)
        print('rendered vs', lk, flush=True)
