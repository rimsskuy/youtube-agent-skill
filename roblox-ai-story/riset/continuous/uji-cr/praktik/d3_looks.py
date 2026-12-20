# CR1 (6 lapis set), CR6 (gaya), CR8 (jalan basah ala Three.js R34), CR13 (studio aishift) — semua dengan Arka
# usage: python d3_looks.py <scene> <out.png> ; scene: stage1..stage6 | cinematic | shadow | ink | toon | wet | studio
import sys, os, math, random; sys.path.insert(0, os.path.dirname(__file__)); import arkalib as A
import bpy
from mathutils import Vector
scene, out = sys.argv[1], sys.argv[2]
random.seed(3)
GRAY = scene == 'ink'

def arka_mats(a):
    ms = set()
    for o in a.n.values():
        if o.type == 'MESH':
            for s in o.material_slots:
                if s.material: ms.add(s.material)
    return ms

def base_color(m):
    b = m.node_tree.nodes.get('Principled BSDF') if m.use_nodes else None
    return tuple(b.inputs['Base Color'].default_value)[:3] if b else (0.5, 0.5, 0.5)

def flat_emission(m, color, strength=1.0, keep_tex=True):
    nt = m.node_tree; b = nt.nodes.get('Principled BSDF'); outn = nt.nodes.get('Material Output')
    if not b or not outn: return
    tex_link = [l for l in nt.links if l.to_node == b and l.to_socket.name == 'Base Color']
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = strength
    if keep_tex and tex_link:
        src = tex_link[0].from_socket
        if GRAY:   # Chinese Ink: tekstur (rambut/wajah) juga jadi abu-abu
            bw = nt.nodes.new('ShaderNodeRGBToBW'); nt.links.new(src, bw.inputs[0]); src = bw.outputs[0]
        nt.links.new(src, em.inputs['Color'])
    else: em.inputs['Color'].default_value = (*color, 1)
    alpha = [l for l in nt.links if l.to_node == b and l.to_socket.name == 'Alpha']
    if alpha:   # decal wajah transparan
        tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mix = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(alpha[0].from_socket, mix.inputs['Fac']); nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2])
        nt.links.new(mix.outputs[0], outn.inputs['Surface'])
    else: nt.links.new(em.outputs[0], outn.inputs['Surface'])

def freestyle(thick=1.6):
    sc = bpy.context.scene; sc.render.use_freestyle = True; sc.render.line_thickness = thick
    vl = bpy.context.view_layer; vl.use_freestyle = True; ls = vl.freestyle_settings.linesets[0] if vl.freestyle_settings.linesets else vl.freestyle_settings.linesets.new('L')
    ls.select_by_visibility = True; ls.select_silhouette = True; ls.select_border = True; ls.select_crease = True

# ---------- CR1: 6 lapis kamar Arka ----------
def bedroom(stage):
    sc = A.reset(360, 640, 64 if stage >= 5 else 24)
    clay = stage == 2; flat = stage <= 2
    def M(name, color, rough=0.6, noise=0.25, bump=0.1, metal=0.0):
        if clay: return A.mat(name, (0.62, 0.62, 0.62), 0.8)
        if flat: return A.mat(name, color, 1.0)
        return A.mat(name, color, rough, metal, noise=noise, bump=bump)
    bev = 0 if stage == 1 else 0.03
    A.box('floor', (4, 4.6, 0.1), (0, -0.3, -0.05), M('floor', (0.55, 0.42, 0.3), 0.45, 0.35, 0.03), bevel=0)
    wall = M('wall', (0.33, 0.36, 0.42) if stage >= 5 else (0.62, 0.66, 0.7), 0.8, 0.12, 0.05)
    A.box('wallB', (4, 0.1, 3), (0, 2, 1.5), wall, bevel=0); A.box('wallL', (0.1, 4.6, 3), (-2, -0.3, 1.5), wall, bevel=0)
    if stage >= 5:
        A.box('ceil', (4.2, 4.8, 0.1), (0, -0.3, 3.05), wall, bevel=0); A.box('wallR', (0.1, 4.8, 3.2), (2.05, -0.3, 1.5), wall, bevel=0)
        A.box('wallF', (4.2, 0.1, 3.2), (0, -2.6, 1.5), wall, bevel=0)
    desk = M('desk', (0.45, 0.3, 0.2), 0.5, 0.3, 0.1)
    if stage == 1:
        A.box('desk', (1.4, 0.6, 0.83), (0.9, 1.6, 0.41), desk, bevel=0); A.box('bed', (1.1, 2.0, 0.52), (-1.35, 0.6, 0.26), M('bed', (0.25, 0.35, 0.55)), bevel=0)
    else:
        A.box('desk', (1.4, 0.6, 0.08), (0.9, 1.6, 0.75), desk, bevel=bev)
        for x in (0.3, 1.5): A.box('leg', (0.06, 0.5, 0.75), (x, 1.6, 0.375), desk, bevel=bev)
        A.box('bed', (1.1, 2.0, 0.45), (-1.35, 0.6, 0.225), M('bed', (0.25, 0.35, 0.55), 0.95, 0.25, 0.3), bevel=bev)
        A.box('pillow', (0.8, 0.35, 0.15), (-1.35, 1.35, 0.52), M('pil', (0.9, 0.9, 0.88), 0.9, 0.1, 0.2), bevel=0.06)
    if stage >= 4:   # CLUTTER di dalam frame
        A.box('monitor', (0.55, 0.04, 0.35), (1.0, 1.75, 1.05), A.mat('mon', (0.02, 0.02, 0.025), 0.25, 0.4))
        scr = A.box('screen', (0.5, 0.01, 0.3), (1.0, 1.72, 1.05), A.mat('scr', (0.05, 0.08, 0.1), 0.1, emit=(0.35, 0.6, 1), emit_str=2.0), bevel=0)
        A.box('mug', (0.08, 0.08, 0.1), (0.45, 1.5, 0.84), A.mat('mug', (0.8, 0.25, 0.2), 0.3))
        for i in range(10):
            h = random.uniform(0.18, 0.3); A.box('book', (0.05, 0.2, h), (-0.5 + i * 0.07, 1.85, 1.62 + h / 2), A.mat('b', random.choice([(0.6, 0.1, 0.1), (0.1, 0.3, 0.5), (0.8, 0.6, 0.1), (0.15, 0.4, 0.2), (0.9, 0.9, 0.85)]), 0.7), bevel=0.01)
        A.box('shelf', (1.0, 0.25, 0.03), (-0.2, 1.85, 1.6), desk, bevel=0.01)
        A.box('rug', (1.6, 1.2, 0.015), (0.3, -0.2, 0.008), A.mat('rug', (0.5, 0.15, 0.15), 1.0, noise=0.4, bump=0.4), bevel=0)
        A.box('poster', (0.6, 0.01, 0.85), (-1.1, 1.94, 1.75), A.mat('pos', (0.85, 0.55, 0.2), 0.6, noise=0.5), bevel=0)
        A.box('poster2', (0.45, 0.01, 0.6), (1.55, 1.94, 1.9), A.mat('pos2', (0.2, 0.6, 0.6), 0.6, noise=0.5), bevel=0)
        for i in range(2): A.box('crate', (0.35, 0.35, 0.3), (1.55, -0.9 + i * 0.05, 0.15 + i * 0.3), A.mat('cr', (0.6, 0.45, 0.3), 0.8, noise=0.3, bump=0.1))
        A.box('bag', (0.35, 0.2, 0.45), (-0.55, 0.9, 0.22), A.mat('bag', (0.15, 0.25, 0.2), 0.9, noise=0.2, bump=0.2), bevel=0.08)
        A.box('lampbase', (0.12, 0.12, 0.3), (1.45, 1.65, 0.94), A.mat('lb', (0.1, 0.1, 0.1), 0.3, 0.8))
        A.box('lampshade', (0.22, 0.22, 0.14), (1.45, 1.65, 1.15), A.mat('ls', (1, 0.8, 0.5), 0.5, emit=(1, 0.75, 0.4), emit_str=6 if stage >= 5 else 0))
    a = A.Arka(1.5, (0.2, 0.4, 0), yaw=math.radians(-25))
    a.rot('headPiv', z=0.35); a.rot('armR', x=0.3)
    if stage < 5:
        A.world((1, 1, 1), 1.1)
    else:   # SATU lampu praktis + key wajah termotivasi dari monitor + rim biru
        A.world((0.25, 0.35, 0.6), 0.02)
        A.light('POINT', (1.45, 1.6, 1.3), 70, (1.0, 0.72, 0.45), size=0.12)
        A.light('AREA', (0.9, 1.2, 1.15), 18, (0.55, 0.75, 1.0), target=(0.2, 0.4, 1.3), size=0.5)     # cahaya monitor ke wajah
        A.light('SPOT', (-0.8, 1.7, 2.4), 90, (0.55, 0.7, 1.0), target=(0.2, 0.4, 1.1), spot=35)        # rim
        A.light('AREA', (-1.2, -2.2, 2.6), 3, (0.6, 0.7, 1.0), target=(0, 0, 0.5), size=1)
    if stage == 6: A.camera((0.95, -1.2, 1.25), (0.05, 0.9, 1.0), lens=32, dof_target=(0.2, 0.4, 1.3), fstop=2.2)     # push-in akhir
    else: A.camera((1.55, -2.35, 1.2), (-0.3, 0.6, 0.95), lens=24, dof_target=(0.2, 0.4, 1.2) if stage >= 5 else None)

# ---------- CR6: gaya ----------
def styled(style):
    sc = A.reset(360, 640, 32)
    a = A.Arka(1.5, (0, 0, 0), yaw=math.radians(-20))
    a.rot('armR', x=1.2); a.rot('headPiv', z=0.2)
    if style == 'cinematic':
        A.box('g', (10, 10, 0.1), (0, 0, -0.05), A.mat('g', (0.3, 0.27, 0.22), 0.7, noise=0.35, bump=0.3), bevel=0)
        A.world((0.3, 0.4, 0.65), 0.15); A.light('AREA', (-2, -2.5, 2.5), 220, (1, 0.8, 0.6), target=(0, 0, 1), size=1.5)
        A.light('SPOT', (1.5, 2.5, 2.5), 300, (0.5, 0.7, 1), target=(0, 0, 1.1), spot=30)
        A.camera((1.6, -3.0, 1.1), (0, 0, 0.9), lens=50, dof_target=(0, 0, 1.2), fstop=2.0)
    elif style == 'shadow':        # Shadow Theatre: siluet hitam di depan layar kertas hangat yang disinari dari belakang
        for m in arka_mats(a): flat_emission(m, (0, 0, 0), 0.0, keep_tex=False)
        A.box('screen', (6, 0.02, 4), (0, 1.0, 1.8), A.mat('paper', (1, 0.6, 0.25), 1.0, emit=(1.0, 0.45, 0.12), emit_str=1.3, noise=0.2), bevel=0)
        bpy.context.scene.view_settings.view_transform = 'Standard'
        A.box('mt', (3, 0.01, 1.2), (-1.4, 0.95, 0.4), A.mat('mtn', (0, 0, 0), 1.0), bevel=0, rot=(0, math.radians(30), 0))
        A.world((0, 0, 0), 0); A.camera((0, -4.5, 1.2), (0, 0, 1.0), lens=45)
    elif style in ('ink', 'toon'):
        A.outline(list(a.n.values()), width=0.09 if style == 'ink' else 0.06)
        for m in arka_mats(a):
            c = base_color(m)
            if style == 'ink':
                g = 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]; flat_emission(m, (0.92 - 0.6 * (1 - g), ) * 3, 1.0, keep_tex=True)
            else: flat_emission(m, c, 1.0, keep_tex=True)
        if style == 'ink':
            A.world((0.93, 0.9, 0.82), 1.0); A.box('g', (10, 10, 0.1), (0, 0, -0.05), A.mat('paper', (0.93, 0.9, 0.82), 1, emit=(0.93, 0.9, 0.82), emit_str=1.0), bevel=0)
            sc.view_settings.look = 'None'
        else:
            A.world((0.55, 0.8, 1.0), 1.0); A.box('g', (10, 10, 0.1), (0, 0, -0.05), A.mat('gr', (0.35, 0.7, 0.3), 1, emit=(0.35, 0.7, 0.3), emit_str=1.0), bevel=0)
        A.camera((1.6, -3.0, 1.1), (0, 0, 0.85), lens=45)

# ---------- CR8: jalan basah malam (bahan realisme R34) ----------
def wet():
    sc = A.reset(360, 640, 96)
    road = A.mat('asphalt', (0.05, 0.05, 0.055), 0.08, noise=0.6, bump=0.15, scale=6)   # basah: roughness rendah + noise = genangan
    A.box('road', (6, 30, 0.1), (0, 8, -0.05), road, bevel=0)
    for i in range(8): A.box('line', (0.12, 1.2, 0.012), (0, i * 3.5, 0.006), A.mat('ln', (0.9, 0.85, 0.6), 0.3), bevel=0)
    for side in (-1, 1):
        A.box('walk', (2, 30, 0.2), (side * 4, 8, 0.1), A.mat('sw', (0.25, 0.25, 0.27), 0.35, noise=0.3, bump=0.2), bevel=0.02)
        for i in range(6):
            h = random.uniform(4, 8); A.box('bld', (2.5, 3.5, h), (side * 6.5, i * 5, h / 2), A.mat('bd', (0.12, 0.12, 0.15), 0.7, noise=0.3), bevel=0.05)
            if random.random() > 0.3: A.box('win', (0.02, 0.8, 0.6), (side * 5.24, i * 5 + 0.6, random.uniform(1.5, 4)), A.mat('w', (1, 0.8, 0.5), 0.5, emit=(1, 0.75, 0.4), emit_str=12), bevel=0)
    A.box('pole', (0.12, 0.12, 4), (2.9, 3, 2), A.mat('p', (0.1, 0.1, 0.1), 0.4, 0.8)); A.box('lampH', (0.4, 0.2, 0.12), (2.7, 3, 4), A.mat('lh', (1, 0.85, 0.6), 0.5, emit=(1, 0.8, 0.5), emit_str=20))
    A.light('SPOT', (2.6, 3, 3.9), 900, (1.0, 0.78, 0.5), target=(1.5, 2.5, 0), spot=70, size=0.2)
    A.light('AREA', (0, 14, 1.2), 300, (0.5, 0.65, 1.0), target=(0, 0, 0.8), size=2)
    A.light('AREA', (-0.8, -0.6, 1.4), 25, (1.0, 0.75, 0.5), target=(0.6, 2.4, 1.3), size=0.6)   # key wajah (etalase toko)          # cahaya mobil jauh (dingin) dari belakang
    A.world((0.03, 0.04, 0.08), 0.3)
    w = bpy.context.scene.world; nt = w.node_tree; vol = nt.nodes.new('ShaderNodeVolumePrincipled'); vol.inputs['Density'].default_value = 0.012
    nt.links.new(vol.outputs[0], nt.nodes['World Output'].inputs['Volume'])                    # kabut
    a = A.Arka(1.5, (0.6, 2.4, 0), yaw=math.radians(-15)); a.rot('legL', x=-0.45); a.rot('legR', x=0.45); a.rot('armL', x=-0.4); a.rot('armR', x=0.4)
    A.camera((-0.4, -0.9, 0.5), (0.5, 3.5, 1.4), lens=24, dof_target=(0.6, 2.4, 1.2), fstop=2.8)    # kamera rendah

# ---------- CR13: studio produk aishift ----------
def studio():
    sc = A.reset(360, 640, 96)
    slat = A.mat('slat', (0.12, 0.07, 0.04), 0.55, noise=0.3, bump=0.1)
    for i in range(-14, 15): A.box('s', (0.1, 0.12, 4), (i * 0.16, 2.5, 2), slat, bevel=0.01)
    for z in (0.9, 1.9, 2.9): A.box('led', (5, 0.03, 0.025), (0, 2.42, z), A.mat('led', (1, 0.4, 0.1), 0.3, emit=(1, 0.38, 0.08), emit_str=25), bevel=0)
    A.box('floor', (8, 8, 0.1), (0, 0, -0.05), A.mat('gloss', (0.12, 0.06, 0.03), 0.12, noise=0.2), bevel=0)   # lantai mengkilap memantul
    A.box('podium', (1.2, 1.2, 0.3), (0, 0.6, 0.15), A.mat('pod', (0.08, 0.08, 0.09), 0.25, 0.6), bevel=0.04)
    A.world((0.05, 0.03, 0.02), 0.05)
    A.light('AREA', (-1.8, -2, 2.6), 160, (1, 0.85, 0.7), target=(0, 0.6, 1.1), size=1.2)
    A.light('AREA', (1.5, 1.5, 1.2), 60, (1, 0.45, 0.15), target=(0, 0.6, 1.0), size=0.6)
    a = A.Arka(1.4, (0, 0.6, 0.3), yaw=math.radians(-15)); a.rot('armR', x=2.6); a.rot('headPiv', x=-0.1)
    A.camera((0.9, -2.6, 0.9), (0, 0.8, 1.1), lens=35, dof_target=(0, 0.6, 1.3), fstop=2.4)

if scene.startswith('stage'): bedroom(int(scene[5:]))
elif scene in ('cinematic', 'shadow', 'ink', 'toon'): styled(scene)
elif scene == 'wet': wet()
elif scene == 'studio': studio()
A.render_still(out); print('done', scene)
