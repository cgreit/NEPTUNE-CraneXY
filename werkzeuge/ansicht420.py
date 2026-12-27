"""Private Abbildungen der 420er Variante. Fremdmodell und Hinweise siehe docs/flaeche.md."""
from pathlib import Path
import bpy, ast
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
folder=root/'lokal'/'420'
raw=folder/'render'
tree=ast.parse((root/'werkzeuge'/'modell.py').read_text())
palette={k.arg:ast.literal_eval(k.value) for k in next(n for n in tree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='COLORS').value.keywords}
palette.update(papier='EDF3F5',platte='526778',sonde='D92C65',bronze='EC9543',rahmen='35E2BF',adapter='218CC0',stahl='95A8B5')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.samples=13
sc.cycles.max_bounces=4
sc.cycles.use_denoising=True
sc.render.image_settings.file_format='PNG'
sc.render.resolution_percentage=100
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.view_settings.exposure=-.45
sc.world=bpy.data.worlds.new('Studio')
sc.world.use_nodes=True
sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.85,.89,.97,1)
sc.world.node_tree.nodes['Background'].inputs[1].default_value=.65
def mat(key):
    if key in bpy.data.materials:return bpy.data.materials[key]
    m=bpy.data.materials.new(key)
    m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*[(int(palette[key][i:i+2],16)/255)**2.2 for i in [0,2,4]],1)
    p.inputs['Metallic'].default_value=.62 if key in ('stahl','bronze') else .14
    p.inputs['Roughness'].default_value=.32 if key in ('stahl','bronze') else .44
    return m
def ziel(o,pt):o.rotation_euler=(Vector(pt)-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power,size in [((-3,-3,6),520,4),((3,-1,3),340,3),((-1,3,4),450,2),((1,-3,.5),135,2)]:
    bpy.ops.object.light_add(type='AREA',location=pos)
    light=bpy.context.object
    light.data.energy=power
    light.data.shape='DISK'
    light.data.size=size
    ziel(light,(0,.29,.68))
bpy.ops.object.camera_add()
cam=bpy.context.object
cam.data.type='ORTHO'
sc.camera=cam
bpy.ops.mesh.primitive_plane_add(size=200, location=(0,0,-.0643))
boden=bpy.context.object
boden.data.materials.append(mat('papier'))
teile=[]
for line in (raw/'teile.txt').read_text().splitlines():
    i,col,t,name=line.split(' ',3)
    bpy.ops.wm.stl_import(filepath=str(raw/(i+'.stl')),global_scale=.001)
    o=bpy.context.object
    o.data.materials.append(mat(col))
    o.name=name
    if not name.startswith('N4M'):
        bevel=o.modifiers.new('Kantenlicht','BEVEL')
        bevel.width=.00045
        bevel.segments=3
        bevel.limit_method='ANGLE'
    o.modifiers.new('Normalen','WEIGHTED_NORMAL')
    teile.append((o,t,name))
def ansicht(fname,pos,pt,scale,w,h):
    cam.location=pos
    ziel(cam,pt)
    cam.data.ortho_scale=scale
    sc.render.resolution_x,sc.render.resolution_y=w,h
    sc.render.filepath=str(folder/(fname+'.png'))
    bpy.ops.render.render(write_still=True)
for o,t,n in teile:o.hide_render=not n.startswith(('N4M','Grundplatte','Wechselplatte','Eddy Coil','Abstand •'))
ansicht('Kopf',(.36,-.22,.55),(0,.287,.751),.198,1300,1020)
# Eine dünne, rein grafische Markierung zeigt das 420er Quadrat, kein physischer Aufbau.
for x,y,w,h in [(0,.075,.42,.0018),(0,.495,.42,.0018),(-.21,.285,.0018,.42),(.21,.285,.0018,.42)]:
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,.68815))
    o=bpy.context.object
    o.dimensions=(w,h,.00024)
    o.data.materials.append(mat('rahmen'))
for o,t,n in teile:
    o.hide_render=False
    if t=='kopf':o.location.x+=.21
ansicht('Randposition',(-.52,-1.23,1.53),(.206,.305,.730),.279,1580,1010)
ansicht('Druckfeld',(.95,-1.32,2.77),(0,.29,.565),1.08,1370,1280)
