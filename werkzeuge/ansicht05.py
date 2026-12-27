"""Private Ansichten von 05, Modellnachweis siehe docs/kopf05.md."""
from pathlib import Path
import bpy, ast
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
folder=root/'lokal'/'05'/'kopf'
raw=folder/'render'
tree=ast.parse((root/'werkzeuge'/'modell.py').read_text())
palette={k.arg:ast.literal_eval(k.value) for k in next(n for n in tree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='COLORS').value.keywords}
palette.update(luft='08A698',rot='AD3445',alu='536D7D',grau='647D8A',papier='EDF3F5',platte='526778',sonde='D92C65',bronze='EC9543',rahmen='35E2BF',adapter='218CC0',stahl='95A8B5')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.samples=18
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
    ziel(light,(0,.01,.05))
bpy.ops.object.camera_add()
cam=bpy.context.object
cam.data.type='ORTHO'
sc.camera=cam
bpy.ops.mesh.primitive_plane_add(size=200, location=(0,0,-.004))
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
        bevel.width=.00023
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
def rahmen():
    # Dieselbe Lage wie in 05_Rahmen.FCStd, hinten rechts.
    for o,t,n in teile:
        o.location+=Vector((.21,.495,.7))
    aktuell=root/'lokal'/'420'/'render'
    for line in (aktuell/'teile.txt').read_text().splitlines():
        i,col,t,name=line.split(' ',3)
        if t=='kopf' and not name.startswith('X • HGH'):continue
        bpy.ops.wm.stl_import(filepath=str(aktuell/(i+'.stl')),global_scale=.001)
        o=bpy.context.object
        o.data.materials.append(mat(col))
        o.name=name
        if t in ('kopf','bruecke'):o.location.y+=.21
        if t=='kopf':o.location.x+=.21
        if name.startswith('Altes Spindellager'):o.data.materials[0]=mat('bronze')
        if name.startswith('Y rechts • Kappe B'):o.data.materials[0]=mat('sonde')
    boden.location.z=-.0643
    for x,y,w,h in [(0,.075,.42,.0018),(0,.495,.42,.0018),(-.21,.285,.0018,.42),(.21,.285,.0018,.42)]:
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,.68815))
        o=bpy.context.object
        o.dimensions=(w,h,.00024)
        o.data.materials.append(mat('rahmen'))
    ansicht('05_Einbau',(.65,-.3,1.14),(.179,.499,.708),.297,1480,1130)
    ansicht('05_Rahmen',(1.0,-1.23,1.54),(0,.295,.408),1.16,1320,1400)

if '--rahmen' in __import__('sys').argv:
    rahmen()
else:
    ansicht('05_Vorne',(.20,-.295,.148),(0,.001,.048),.162,1360,1120)
    ansicht('05_Hinten',(-.18,.32,.115),(0,.008,.049),.155,1360,1120)
    boden.hide_render=True
    ansicht('05_Unten',(-.105,-.18,-.265),(0,.001,.038),.157,1360,1120)
    for o,t,n in teile:
        x,y,z={'Basis':(0,53,0),'Modul':(0,23,0),'Eddy':(-35,36,-8),
               'Links':(-39,0,0),'Rechts':(39,0,0),'Hotend':(0,0,-13),
               'Kalt':(0,-38,-4),'Bestand':(0,0,10)}[t]
        o.location+=Vector((x,y,z))*.001
    ansicht('05_Explosionsansicht',(.27,-.32,.195),(0,.007,.049),.265,1750,1240)
