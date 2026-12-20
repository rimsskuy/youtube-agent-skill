import bpy, math
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=96; sc.cycles.use_denoising=True
sc.render.resolution_x, sc.render.resolution_y = 540, 960; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
bpy.ops.import_scene.gltf(filepath='/home/user/sculta-test/props.glb')
bpy.ops.mesh.primitive_plane_add(size=8); fl=bpy.context.object
m=bpy.data.materials.new('f'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.3,0.22,0.16,1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=0.4; fl.data.materials.append(m)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Strength'].default_value=0.02
bpy.ops.object.light_add(type='POINT', location=(1.4,0,0.4)); L=bpy.context.object.data; L.energy=25; L.color=(1,0.7,0.4); L.shadow_soft_size=0.05
bpy.ops.object.light_add(type='AREA', location=(-2,2,2.5)); A=bpy.context.object; A.data.energy=60; A.data.color=(0.6,0.7,1); A.rotation_euler=(Vector((0,0,0.3))-A.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=(1.6,-2.6,1.3)); c=bpy.context.object; sc.camera=c; c.data.lens=35
c.rotation_euler=(Vector((0.4,0,0.35))-c.location).to_track_quat('-Z','Y').to_euler()
sc.render.filepath='/home/user/sculta-test/props_blender.png'; bpy.ops.render.render(write_still=True)
