"""Mit Blender im Projektordner ausführen, nach CAD_VORSCHAU=1 bash werkzeuge/modell_bauen.sh."""
from pathlib import Path
import bpy
import sys
import ast
from mathutils import Vector

root=Path(__file__).resolve().parents[1]
src=(root/'werkzeuge'/'modell.py').read_text()
palette=dict((k.arg,ast.literal_eval(k.value)) for k in next(n for n in ast.parse(src).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='COLORS').value.keywords)
palette.update(papier='EDF3F5',probe='007C84',probe2='E37837')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.samples=10
sc.cycles.max_bounces=4
sc.cycles.use_denoising=True
sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG'
sc.world=bpy.data.worlds.new("Licht")
sc.world.use_nodes=True
sc.world.node_tree.nodes['Background'].inputs[0].default_value=(0.76,0.84,0.95,1)
sc.world.node_tree.nodes['Background'].inputs[1].default_value=0.85
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'

def mat(col):
    if col in bpy.data.materials: return bpy.data.materials[col]
    m=bpy.data.materials.new(col)
    m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*[(int(palette[col][i:i+2],16)/255)**2.2 for i in [0,2,4]],1)
    p.inputs['Metallic'].default_value=(0.64 if col=='stahl' else 0.32 if col in ('petrol','schwarz','dunkel','kupfer') else 0.04)
    p.inputs['Roughness'].default_value=0.28 if col=='stahl' else 0.43
    return m

def stil(obj,col,breite):
    obj.data.materials.append(mat(col))
    bevel=obj.modifiers.new('Kantenlicht','BEVEL')
    bevel.width=breite
    bevel.segments=3
    bevel.limit_method='ANGLE'
    bevel.use_clamp_overlap=True
    obj.modifiers.new('Normalen','WEIGHTED_NORMAL')

def ziel(o,point):
    o.rotation_euler=(Vector(point)-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power,size in [((-3,-3,6),520,4),((3,-1,3),350,3),((-1,3,4),430,3)]:
    bpy.ops.object.light_add(type='AREA',location=pos)
    light=bpy.context.object
    light.data.energy=power
    light.data.shape='DISK'
    light.data.size=size
    ziel(light,(0,0.3,0.4))
bpy.ops.object.camera_add()
cam=bpy.context.object
cam.data.type='ORTHO'
sc.camera=cam
bpy.ops.mesh.primitive_plane_add(size=200, location=(0,0,-0.0643))
boden=bpy.context.object
boden.data.materials.append(mat('papier'))

def render(name,res):
    sc.render.resolution_x,sc.render.resolution_y=res
    sc.render.filepath=str(root/'docs'/'bilder'/(name+'.png'))
    bpy.ops.render.render(write_still=True)

nur_muster='--nur-muster' in sys.argv
for name in ([] if nur_muster else ['02_Strebenstudie','01_Fotobestand']):
    objects=[]
    elemente={}
    for f in sorted((root/'lokal'/'render'/name).glob('*.stl')):
        bpy.ops.wm.stl_import(filepath=str(f),global_scale=0.001)
        obj=bpy.context.object
        stil(obj,f.stem.split('_')[0],0.0007)
        objects.append(obj)
        elemente[f.stem.split("_")[1]]=obj
    assert len(objects)>=41
    cam.location=(1.68,-1.85,1.58)
    cam.data.ortho_scale=1.32
    ziel(cam,(0,0.31,0.373))
    render(name,(1300,1300))
    if name.startswith('02'):
        def filter_baugruppen(*namen):
            aktiv=set()
            for group in namen:
                aktiv.update((root/'lokal'/'render'/name/(group+'.txt')).read_text().split())
            for key,body in elemente.items():
                body.hide_render=bool(namen and key not in aktiv)
        filter_baugruppen('Bruecken','Kopf')
        cam.location=(0.58,0.635,0.38)
        cam.data.ortho_scale=0.305
        ziel(cam,(0.055,0.298,0.68))
        render('05_Kopfstudie',(1200,820))
        filter_baugruppen('Tragwerk','Konsolen','Hub','ZFuehrung')
        cam.location=(-0.73,-1.55,1.45)
        cam.data.ortho_scale=0.885
        ziel(cam,(0,0.26,0.26))
        render('07_Traeger',(1220,1010))
        filter_baugruppen()
        cam.location=(1.68,1.67,1.14)
        cam.data.ortho_scale=0.294
        ziel(cam,(0.248,0.57,0.65))
        render('06_LED_Ecke',(1150,860))
    for obj in objects: bpy.data.objects.remove(obj,do_unlink=True)
if '--nur-rahmen' in sys.argv:
    bpy.ops.wm.quit_blender()
    sys.exit(0)
boden.location.z=-0.0001
proben=[]
for i,f in enumerate([] if nur_muster else sorted((root/'druck'/'passproben').glob('*.stl'))):
    bpy.ops.wm.stl_import(filepath=str(f),global_scale=0.005)
    obj=bpy.context.object
    obj.location=(-0.415 if i==0 else -0.155,-0.095 if i==0 else -0.065,0)
    stil(obj,['probe','probe2'][i],0.00075)
    proben.append(obj)
cam.location=(0.18,-1,1.50)
ziel(cam,(0,0,0))
cam.data.ortho_scale=0.96
if not nur_muster: render('03_Passproben',(1400,505))
for o in proben: bpy.data.objects.remove(o,do_unlink=True)
from math import pi,cos,sin
def ring(name,profil,color):
    n=96
    verts=[(0.6+r*0.01*cos(i*2*pi/n),0.2+r*0.01*sin(i*2*pi/n),0.225+z*0.01)
           for r,z in profil for i in range(n)]
    faces=[]
    for j in range(len(profil)):
        a=j*n
        b=((j+1)%len(profil))*n
        for i in range(n):
            u=(i+1)%n
            faces.append((a+i,a+u,b+u,b+i))
    m=bpy.data.meshes.new(name)
    m.from_pydata(verts,[],faces)
    m.update()
    o=bpy.data.objects.new(name,m)
    sc.collection.objects.link(o)
    stil(o,color,0.0009)
ring('Außenring',[(5,-2),(7,-2),(7,2),(5,2)],'block')
ring('Innenring',[(2.5,-3),(4,-3),(4.9,-1),(4.9,1),(4,3),(2.5,3)],'stahl')
for i,f in enumerate(sorted((root/'druck'/'tischmuster').glob('*.stl'))):
    bpy.ops.wm.stl_import(filepath=str(f),global_scale=0.01)
    obj=bpy.context.object
    if i: obj.location=(0.48,0,0.485)
    stil(obj,['probe','kupfer'][i],0.0016)
cam.location=(1.68,-2.14,1.92)
ziel(cam,(0.385,0.2,0.175))
cam.data.ortho_scale=1.15
sc.cycles.samples=16
sc.view_settings.exposure=-0.65
render('04_Tischmuster',(1250,930))
