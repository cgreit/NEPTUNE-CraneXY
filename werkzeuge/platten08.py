"""Neutrale 3MF für K2 Plus 350. Projektionen aller Facetten nach dem Export prüfen."""
from pathlib import Path
from itertools import combinations
from xml.etree import ElementTree as ET
import zipfile
from werkzeuge.druckstart import SRC,lese,schreibe_3mf

OUT=SRC/'08/Platten'
liste=['08/Z/Profil_'+s for s in ['Links','Rechts','Vorne']]+['06/Z/'+s+'_26' for s in ['Links','Rechts','Vorne_rechts']]+['06/Z/Abstand_15']*3
liste+=['06/Kopf/'+s for s in ['Steg','Steg','Wagen_26','Eddy_26']]+['07/Antrieb/Turm']*4
for s in ('L','R'): liste+=[f'07/{x}_{s}'+('_26' if 'Sattel' in x else '') for x in ('Bruecke/Arm','Bruecke/Sattel','Bruecke/Deckel','Klemmen/Backe','Klemmen/Traeger','Antrieb/Heck','Antrieb/Heckdeckel')]
ALLE=[
    (3, 14.00, 117.00),
    (2, 281.00, 97.00),
    (3, 130.00, 229.00),
    (2, 38.00, 250.00),
    (3, 9.00, 183.00),
    (0, 124.00, 169.00),
    (1, 20.00, 277.00),
    (2, 9.00, 314.00),
    (1, 302.00, 167.00),
    (2, 106.00, 192.00),
    (0, 311.47, 27.52),
    (3, 263.72, 9.02),
    (2, 321.00, 266.00),
    (1, 90.00, 9.00),
    (2, 327.00, 31.00),
    (3, 9.00, 145.00),
    (3, 11.00, 33.00),
    (2, 140.00, 9.00),
    (3, 201.00, 281.00),
    (1, 98.00, 29.00),
    (2, 314.00, 288.00),
    (2, 9.00, 9.00),
    (2, 209.00, 119.30),
    (1, 9.00, 184.00),
    (0, 140.15, 64.15),
    (1, 201.00, 215.00),
    (2, 251.00, 305.00),
    (2, 314.00, 205.00),
    (2, 133.00, 11.00),
    (3, 9.00, 53.34),
    (1, 85.00, 303.00),
]
# Alternative ohne XY. Reihen mit Abstand, alle neun Körper in derselben Drucklage.
NUR_Z=[(0,39,56),(0,251,56),(0,119.5,72),(0,24,189),(0,240.5,189),(0,120,199),
       (0,129,155),(0,165,155),(0,201,155)]
ROT=[(1,0,0,1),(0,1,-1,0),(-1,0,0,-1),(0,-1,1,0)]
def bauen(name,plan):
    ziel=OUT/(name+'.3mf')
    OUT.mkdir(exist_ok=True,parents=True)
    schreibe_3mf(ziel,[(n,0,0) for n in liste[:len(plan)]])
    with zipfile.ZipFile(ziel) as z: alle={n:z.read(n) for n in z.namelist()}
    src='3D/3dmodel.model'
    ET.register_namespace('','http://schemas.microsoft.com/3dmanufacturing/core/2015/02')
    root=ET.fromstring(alle[src])
    items=root.findall('.//{*}item')
    assert len(items)==len(plan)
    for it,n,(k,x,y) in zip(items,liste,plan):
        pts,_=lese(SRC/(n+'.stl'))
        a,b,c,d=ROT[k]
        dx=x-min(a*u+c*v for u,v,w in pts)
        dy=y-min(b*u+d*v for u,v,w in pts)
        it.set('transform',f'{a} {b} 0 {c} {d} 0 0 0 1 {dx:.7f} {dy:.7f} 0')
    alle[src]=ET.tostring(root,encoding='utf-8',xml_declaration=True)
    with zipfile.ZipFile(ziel,'w',zipfile.ZIP_DEFLATED) as z:
        for n,b in alle.items():z.writestr(n,b)
    return ziel
def pruefen(pfad,anzahl):
    # Optionales Prüfwerkzeug benötigt Shapely 2 und NumPy.
    import numpy as np
    import shapely as sh
    with zipfile.ZipFile(pfad) as z:
        assert z.testzip() is None
        m=ET.fromstring(z.read('3D/3dmodel.model'))
    assert m.get('unit')=='millimeter'
    obj={o.get('id'):o for o in m.findall('.//{*}object')}
    ss=[]
    for i,it in enumerate(m.findall('.//{*}item')):
        o=obj[it.get('objectid')]
        assert o.get('name')==Path(liste[i]).name
        v=np.array([[float(a.get(t)) for t in ('x','y','z')] for a in o.findall('.//{*}vertex')])
        f=np.array([[int(a.get(t)) for t in ('v1','v2','v3')] for a in o.findall('.//{*}triangle')])
        mat=np.array(it.get('transform').split(),float).reshape(4,3)
        assert np.allclose(mat[:3]@mat[:3].T,np.eye(3)) and np.linalg.det(mat[:3])==1
        v=v@mat[:3]+mat[-1]
        assert abs(v[:,2].min())<1e-5
        tri=sh.polygons(v[f,:2])
        s=sh.union_all(tri[sh.area(tri)>1e-9],grid_size=.00001)
        assert sh.is_valid(s)
        ss.append(s)
    assert len(ss)==anzahl
    abstand=min((a.distance(b),i,j) for (i,a),(j,b) in combinations(enumerate(ss),2))
    rand=min(min(x,y,350-u,350-v) for x,y,u,v in (s.bounds for s in ss))
    print(pfad.name,len(ss),'Objekte, Rand',rand,'kleinster Spalt',abstand,flush=True)
    assert abstand[0]>=5.45 and rand>=8.99
    return ss

if __name__=='__main__':
    for name,p in [('A_Z9_Profil_Passprobe',NUR_Z),('B_Alles31_statt_A_und_22',ALLE)]:
        pruefen(bauen(name,p),len(p))
