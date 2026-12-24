"""Generate a clearly labelled synthetic rice-mill scene in Blender."""
import bpy
from mathutils import Vector
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
def material(name, color):
    mat = bpy.data.materials.new(name); mat.diffuse_color = (*color, 1.0); return mat
steel = material("Demo_Steel", (0.28, 0.38, 0.48))
machine = material("Demo_Machine", (0.12, 0.48, 0.42))
warning = material("Demo_Safety_Yellow", (0.95, 0.62, 0.08))
floor = material("Demo_Floor", (0.16, 0.18, 0.20))
def cube(name, location, scale, mat):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj=bpy.context.object; obj.name=name; obj.dimensions=scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat); return obj
cube("DEMO_ONLY_Floor",(0,0,-0.25),(16,10,0.5),floor)
cube("DEMO_Conveyor_Infeed",(-4.5,0,0.8),(3,0.8,0.35),steel)
cube("DEMO_Hopper",(-2.2,0,2),(1.5,1.5,2),warning)
cube("DEMO_Rice_Mill_Machine",(0,0,1.2),(2.4,1.8,2.4),machine)
cube("DEMO_Motor_01",(1.8,0,0.65),(0.9,0.8,0.8),warning)
cube("DEMO_Conveyor_Outfeed",(4,0,0.8),(4,0.8,0.35),steel)
cube("DEMO_Control_Cabinet",(-5.5,2,1.2),(1,0.6,2.4),steel)
def label(body, location, size=0.38):
    bpy.ops.object.text_add(location=location)
    obj=bpy.context.object; obj.name="LABEL_"+body.replace(" ","_")
    obj.data.body=body; obj.data.size=size; obj.data.extrude=0.003
    obj.data.materials.append(warning)
label("PUI89 SYNTHETIC DEMO - NOT A REAL FACTORY",(-6.5,-3.5,3.2),0.45)
label("INFEED",(-5.3,-1,1.5)); label("MILL",(-0.7,-1.1,2.7))
label("MOTOR 01",(1.2,-0.8,1.25)); label("OUTFEED",(3.2,-1,1.5))
bpy.ops.object.camera_add(location=(10,-16,11))
camera=bpy.context.object
camera.rotation_euler=(Vector((0,0,0.7))-camera.location).to_track_quat("-Z","Y").to_euler()
camera.data.lens=42; bpy.context.scene.camera=camera
bpy.ops.object.light_add(type="AREA", location=(0,-5,10))
bpy.context.object.data.energy=1800; bpy.context.object.data.shape="DISK"; bpy.context.object.data.size=8
scene=bpy.context.scene; scene.render.engine="BLENDER_EEVEE_NEXT"
scene.render.resolution_x=1280; scene.render.resolution_y=720
scene.render.resolution_percentage=100; scene.render.image_settings.file_format="PNG"
scene.render.filepath="//pui89_synthetic_rice_mill.png"
bpy.ops.wm.save_as_mainfile(filepath="//pui89_synthetic_rice_mill.blend")
print("Created synthetic-only PUI89 rice mill Digital Twin scene.")
