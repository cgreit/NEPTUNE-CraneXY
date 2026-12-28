"""Vergleich der beiden Anschlüsse, ohne Kopf, an gekürzten Profilausschnitten."""
from pathlib import Path
import bpy
from mathutils import Vector
from math import radians
root=Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0,str(root))
from werkzeuge.ansicht07 import sc,boden,palette,mat,cam,ziel
raw=root/'lokal/08/render'
from mathutils import Matrix
sc.render.resolution_x=1440
sc.render.resolution_y=780
sc.cycles.samples=16
# Nur Hüllen der wirklichen Geometrie, für die Illustration oberhalb 92 mm abgeschnitten.
boden.location.z=-.00015
palette.update(dunkel="303D4A",adapter="097D9E",schwarz="304758",petrol="304758",grau="8194A4",stahl="ABBBC4",platte="6F8998")
def stil(o,key):
    o.data.materials.append(mat(key))
    b=o.modifiers.new('Fasen','BEVEL')
    b.width=.00024
    b.segments=3
    b.limit_method='ANGLE'
    o.modifiers.new('Normalen','WEIGHTED_NORMAL')
def bolzen(p,axis,r,h,key,M):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=r*.001,depth=h*.001,location=(0,0,0))
    o=bpy.context.object
    o.matrix_world=M@Matrix.Translation((Vector(p)+Vector(axis)*(h/2))*.001)@Vector(axis).to_track_quat('Z','Y').to_matrix().to_4x4()
    stil(o,key)
for gruppe,mittel,schwenk,orte,motor in [
        ({19,20,115,116,117,118,119,120},(239,342,0),-32,(-72,0,0),(238,315)),
        ({18,32,124,125,126,127,128,129},(205,24,0),23,(72,0,0),(178,30))]:
    M=Matrix.Translation(Vector(orte)*.001)@Matrix.Rotation(radians(schwenk),4,'Z')@Matrix.Translation(-Vector(mittel)*.001)
    for line in (raw/'teile.txt').read_text().splitlines():
        i,col,t,name=line.split(' ',3)
        if int(i) not in gruppe:continue
        bpy.ops.wm.stl_import(filepath=str(raw/(i+'.stl')),global_scale=.001)
        o=bpy.context.object
        o.data.transform(o.matrix_world)
        o.matrix_world=M
        for v in o.data.vertices:
            if v.co.z>.092:v.co.z=.092
        o.data.update()
        stil(o,col)
    for dx in [-15.5,15.5]:
        for dy in [-15.5,15.5]:
            p=(motor[0]+dx,motor[1]+dy,45)
            bolzen(p,(0,0,1),3.3,2.4,'stahl',M)
            bolzen((p[0],p[1],47.4),(0,0,1),1.2,.03,'dunkel',M)
    for z in [13,34]:
        if 19 in gruppe:punkte=[((209,383,z),(-1,0,0)),((269,383,z),(1,0,0))]
        else:punkte=[((x,-9,z),(0,-1,0)) for x in [230,250]]
        for p,a in punkte:
            bolzen(p,a,5,.9,'stahl',M)
            bolzen(Vector(p)+Vector(a)*.9,a,4.6,3,'bronze',M)
            bolzen(Vector(p)+Vector(a)*3.9,a,1.8,.03,'dunkel',M)
cam.location=(0,-.52,.343)
ziel(cam,(0,0,.042))
cam.data.ortho_scale=.312
sc.render.filepath=str(root/'druck/08/Profilanschluss.png')
bpy.ops.render.render(write_still=True)
