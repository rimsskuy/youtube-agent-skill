# Pembantu bpy untuk praktik teknik Reels CR1–CR13 pada Arka (Blender 5.x, Cycles CPU)
import bpy, math, os
from mathutils import Vector

ARKA_GLB = os.environ.get('ARKA_GLB', '/home/user/repo/roblox-ai-story/mc-arka/arka.glb')

def reset(w=360, h=640, samples=16, look='AgX - Medium High Contrast', fps=24):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples; sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = w, h; sc.render.fps = fps
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = look
    return sc

def mat(name, color, rough=0.6, metal=0.0, emit=None, emit_str=0.0, noise=0.0, bump=0.0, scale=18):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit: b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = emit_str
    if noise or bump:
        tex = nt.nodes.new('ShaderNodeTexNoise'); tex.inputs['Scale'].default_value = scale; tex.inputs['Detail'].default_value = 8
        if noise:
            mix = nt.nodes.new('ShaderNodeMixRGB'); mix.blend_type = 'MULTIPLY'; mix.inputs['Fac'].default_value = noise
            mix.inputs['Color1'].default_value = (*color, 1)
            nt.links.new(tex.outputs['Fac'], mix.inputs['Color2']); nt.links.new(mix.outputs['Color'], b.inputs['Base Color'])
            rr = nt.nodes.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = max(0, rough - 0.15); rr.inputs['To Max'].default_value = min(1, rough + 0.2)
            nt.links.new(tex.outputs['Fac'], rr.inputs['Value']); nt.links.new(rr.outputs['Result'], b.inputs['Roughness'])
        if bump:
            bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump
            nt.links.new(tex.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def box(name, size, loc, m, bevel=0.03, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        bv = o.modifiers.new('bv', 'BEVEL'); bv.width = bevel; bv.segments = 3
    o.data.materials.append(m); return o

def world(color=(0.5, 0.6, 0.8), strength=0.1):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (*color, 1); bg.inputs['Strength'].default_value = strength
    return w

def light(kind, loc, energy, color=(1, 1, 1), target=None, size=0.2, spot=None):
    bpy.ops.object.light_add(type=kind, location=loc); o = bpy.context.object
    o.data.energy = energy; o.data.color = color
    if kind in ('POINT', 'SPOT'): o.data.shadow_soft_size = size
    if kind == 'AREA': o.data.size = size
    if kind == 'SPOT' and spot: o.data.spot_size = math.radians(spot)
    if target is not None: o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o

def camera(loc, target, lens=35, dof_target=None, fstop=2.8):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object; bpy.context.scene.camera = c
    c.data.lens = lens; aim(c, target)
    if dof_target is not None:
        c.data.dof.use_dof = True; c.data.dof.focus_distance = (Vector(dof_target) - Vector(loc)).length; c.data.dof.aperture_fstop = fstop
    return c

def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat('-Z', 'Y').to_euler()

class Arka:
    """Arka dari GLB, diskalakan ke tinggi `height` m, kaki di z=0. Node: body, legL, legR, armL, armR, torso, headPiv, head, hair, pin0/1, string-1/1."""
    def __init__(self, height=1.5, loc=(0, 0, 0), yaw=0.0):
        bpy.ops.import_scene.gltf(filepath=ARKA_GLB)
        sel = list(bpy.context.selected_objects)
        self.root = [o for o in sel if o.parent is None][0]
        self.n = {o.name: o for o in sel}
        for o in sel:   # glTF mengimpor rotasi sebagai quaternion; rotation_euler diabaikan kalau mode tidak diganti
            q = o.rotation_quaternion.copy(); o.rotation_mode = 'XYZ'; o.rotation_euler = q.to_euler('XYZ')
        bpy.context.view_layer.update()
        zs = [(o.matrix_world @ Vector(c)).z for o in sel if o.type == 'MESH' for c in o.bound_box]
        k = height / (max(zs) - min(zs)); self.root.scale = [v * k for v in self.root.scale]
        bpy.context.view_layer.update()
        zs = [(o.matrix_world @ Vector(c)).z for o in sel if o.type == 'MESH' for c in o.bound_box]
        self.ground = self.root.location.z - min(zs)
        self.base_scale = Vector(self.root.scale)
        self.rest = {k2: (o.location.copy(), o.rotation_euler.copy()) for k2, o in self.n.items()}
        self.place(loc, yaw)
    def place(self, loc, yaw=None, sq=1.0):
        sx = 1 / math.sqrt(sq)   # jaga volume saat squash
        self.root.location = (loc[0], loc[1], loc[2] + self.ground * sq)
        self.root.scale = (self.base_scale.x * sx, self.base_scale.y * sx, self.base_scale.z * sq)
        if yaw is not None: self.root.rotation_euler[2] = yaw
    def rot(self, name, x=0.0, y=0.0, z=0.0):
        o = self.n.get(name)
        if not o: return
        r = self.rest[name][1]; o.rotation_euler = (r.x + x, r.y + y, r.z + z)
    def pose_reset(self):
        for k2, o in self.n.items():
            if o is self.root: continue          # jangan hapus posisi/arah hadap root
            o.location, o.rotation_euler = self.rest[k2][0].copy(), self.rest[k2][1].copy()
    def key(self, f):
        for o in self.n.values(): o.keyframe_insert('rotation_euler', frame=f)
        self.root.keyframe_insert('location', frame=f); self.root.keyframe_insert('scale', frame=f)

def render_still(path):
    bpy.context.scene.render.filepath = path; bpy.ops.render.render(write_still=True)

def outline(objs, width=0.08, color=(0, 0, 0)):
    """Garis tepi toon cara inverted hull (pengganti Freestyle, yang tidak ada di bpy pip): solidify terbalik + bahan hitam hanya di sisi belakang."""
    m = bpy.data.materials.new('outline'); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_MATERIAL': nt.nodes.remove(n)
    geo = nt.nodes.new('ShaderNodeNewGeometry'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); em = nt.nodes.new('ShaderNodeEmission')
    em.inputs['Color'].default_value = (*color, 1); mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(geo.outputs['Backfacing'], mix.inputs['Fac']); nt.links.new(em.outputs[0], mix.inputs[1]); nt.links.new(tr.outputs[0], mix.inputs[2])   # sisi hadap kamera kulit terbalik = garis; sisi belakang tembus
    nt.links.new(mix.outputs[0], nt.nodes['Material Output'].inputs['Surface'])
    for o in objs:
        if o.type != 'MESH' or o.name in ('face',): continue
        o.data.materials.append(m)
        sm = o.modifiers.new('outline', 'SOLIDIFY'); sm.thickness = width; sm.offset = 1; sm.use_flip_normals = True
        sm.material_offset = len(o.data.materials) - 1; sm.use_rim = False
