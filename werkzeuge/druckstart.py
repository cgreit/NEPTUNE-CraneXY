"""Neutrale 3MF-Druckplatte aus vier Binär-STL und separat verpackte Tischmuster."""
from pathlib import Path
import struct
from collections import Counter
import zipfile
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'lokal'
SRC = ROOT / 'druck'
A = [('passproben/01_Wagen_26x26', 0, 0),
     ('vergleich/01b_Wagen_27x27_zwei_Kerben', 46, 0),
     ('vergleich/04_Kopf_Sichtprobe', 92, 0),
     ('passproben/02_GE5C_14-0_bis_14-4', 15, 46)]
B = ['tischmuster/03a_GE5C_Tischmuster_Platte','tischmuster/03b_GE5C_Tischmuster_Deckel']

def lese(stl):
    raw = stl.read_bytes()
    assert len(raw) == 84 + 50*struct.unpack_from('<I',raw,80)[0]
    v, f, kanten = {}, [], Counter()
    for daten in struct.iter_unpack('<12fH',raw[84:]):
        tri = [v.setdefault(daten[i:i+3],len(v)) for i in (3,6,9)]
        assert len(set(tri)) == 3
        f.append(tri)
        kanten.update(zip(tri,tri[1:]+tri[:1]))
    assert all(n == kanten[b,a] == 1 for (a,b),n in kanten.items())
    assert abs(min(p[2] for p in v)) < 1e-5
    return v, f

def schreibe_3mf(datei, teile):
    m = ET.Element('model',unit='millimeter',xmlns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02')
    r = ET.SubElement(m,'resources')
    build = ET.SubElement(m,'build')
    for nr,(name,x,y) in enumerate(teile,1):
        punkte, flaechen = lese(SRC/(name+'.stl'))
        obj = ET.SubElement(r,'object',id=str(nr),type='model',name=Path(name).name)
        mesh = ET.SubElement(obj,'mesh')
        v = ET.SubElement(mesh,'vertices')
        t = ET.SubElement(mesh,'triangles')
        for a,b,c in punkte:
            ET.SubElement(v,'vertex',x=f'{a:.8f}',y=f'{b:.8f}',z=f'{c:.8f}')
        for a,b,c in flaechen:
            ET.SubElement(t,'triangle',v1=str(a),v2=str(b),v3=str(c))
        ET.SubElement(build,'item',objectid=str(nr),transform=f'1 0 0 0 1 0 0 0 1 {x} {y} 0')
    with zipfile.ZipFile(datei,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr('3D/3dmodel.model',ET.tostring(m,encoding='utf-8',xml_declaration=True))

def paket():
    OUT.mkdir(exist_ok=True)
    datei = OUT/'A_Druckplatte.3mf'
    schreibe_3mf(datei, [(n,103+x,139+y) for n,x,y in A])
    (SRC/datei.name).write_bytes(datei.read_bytes())
    with zipfile.ZipFile(OUT/'CraneXY-Druckstart.zip','w',zipfile.ZIP_DEFLATED) as z:
        z.write(SRC/'Start.txt','Start.txt')
        z.write(datei,datei.name)
        for name,x,y in A:
            z.write(SRC/(name+'.stl'),'A_Zuerst/'+Path(name).name+'.stl')
        for name in B:
            lese(SRC/(name+'.stl'))
            z.write(SRC/(name+'.stl'),'B_Nur_bei_14-2/'+Path(name).name+'.stl')

if __name__ == '__main__':
    paket()
