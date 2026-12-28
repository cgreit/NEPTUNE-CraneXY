"""Private Bilder mit Community-STEP. Namensnennung und Lizenz siehe druck/07/README.md."""
from pathlib import Path
import bpy, ast
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
folder=root/'lokal'/'07'
raw=folder/'render'
tree=ast.parse((root/'werkzeuge'/'modell.py').read_text())
palette={k.arg:ast.literal_eval(k.value) for k in next(n for n in tree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='COLORS').value.keywords}
palette.update(luft='08A698',rot='AD3445',alu='536D7D',grau='647D8A',papier='EDF3F5',platte='526778',sonde='D92C65',bronze='EC9543',rahmen='35E2BF',adapter='218CC0',stahl='95A8B5')
palette.update(bandA="FF6010",bandB="00AAFF",luft="13AD9F",adapter="117FA4")
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.samples=10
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

if __name__=='__main__':
    teile=[]
    for line in (raw/'teile.txt').read_text().splitlines():
        i,col,t,name=line.split(' ',3)
        bpy.ops.wm.stl_import(filepath=str(raw/(i+'.stl')),global_scale=.001)
        o=bpy.context.object
        o.data.materials.append(mat(col))
        o.name=name
        if not name.startswith('K06Ref'):
            bevel=o.modifiers.new('Kantenlicht','BEVEL')
            bevel.width=.00023
            bevel.segments=3
            bevel.limit_method='ANGLE'
        o.modifiers.new('Normalen','WEIGHTED_NORMAL')
        teile.append((o,t,name))
    def ansicht(fname,pos,pt,scale,w,h):
        import os
        if os.getenv("NUR") and fname[3:] not in os.environ["NUR"].split(","):return
        cam.location=pos
        ziel(cam,pt)
        cam.data.ortho_scale=scale
        sc.render.resolution_x,sc.render.resolution_y=w,h
        sc.render.filepath=str(folder/(fname+'.png'))
        bpy.ops.render.render(write_still=True)
    boden.location.z=-.0643
    ansicht('07_Uebersicht',(.515,-1.23,1.90),(0,.31,.554),1.18,1630,1490)
    for o,t,n in teile:
        o.hide_render = t=='bett' or n.startswith(('Z06','Gehäusehülle','Standfuß','Z-Schiene','Originalsäule','Rohr','Augenschraube','Hohe Säule','Profilfuß','Querprofil vorne'))
    ansicht('07_Oben',(.35,-.65,2.50),(0,.328,.724),.96,1550,1320)
    for o,t,n in teile:
        o.hide_render = t not in ('arm','bruecke','bandA','bandB','grip') and not n.startswith('Y-Schiene')
    ansicht('07_Arm',(.07,.08,.935),(.257,.352,.754),.208,1420,1120)
    for o,t,n in teile:
        o.hide_render = t not in ('stat','bandA','bandB') and not n.startswith(('Hohe Säule','Seitenprofil','Y-Schiene'))
    ansicht('07_Motor',(.53,-.115,.99),(.285,.069,.715),.233,1370,1110)
    ansicht('07_Heck',(.46,.382,1.044),(.29,.588,.732),.293,1380,1080)
    for o,t,n in teile:
        o.hide_render = t not in ('kopf','grip','bandA','bandB')
    ansicht('07_Klemme',(.17,.61,.90),(0,.305,.758),.195,1420,1080)
