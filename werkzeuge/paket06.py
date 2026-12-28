"""Erzeuge den Drucksatz, ein CAD-Archiv und einen Bericht aus den lokalen Orca-Prüfläufen."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.etree import ElementTree as ET
import json,re
from werkzeuge.druckstart import ROOT, OUT, SRC, A, lese

d=OUT/'06'
druck=SRC/'06'
def statistiken():
    daten={}
    for path in [*sorted((druck/'Platten').glob('*.3mf')),druck/'Z/Motor_42x40.stl']:
        ordner=d/'slice'/path.stem
        res=json.loads((ordner/'result.json').read_text())
        stats=json.loads((ordner/'plate_1.statistics.json').read_text())
        info=stats['summary']
        g=(ordner/'plate_1.gcode').read_text()
        assert res['return_code']==0 and res['warnings']==[] and not res['sliced_plates'][0]['warning_message']
        assert res['sparse_infill_density']==40 and res['wall_loops']==6
        for param in ('enable_support = 0','filament_type = ASA','sparse_infill_pattern = gyroid','layer_height = 0.2','top_shell_layers = 6','bottom_shell_layers = 6'):
            assert '; '+param+'\n' in g,param
        if path.suffix=='.3mf':
            with ZipFile(path) as z:
                assert z.testzip() is None
                m=ET.fromstring(z.read('3D/3dmodel.model'))
                n=len(m.findall('.//{*}item'))
                assert n==g.count('\nEXCLUDE_OBJECT_DEFINE NAME='),(path,n)
                assert len(m.findall('.//{*}triangle'))==res['sliced_plates'][0]['triangle_count']
        else:n=1
        daten[path.stem]=(path.relative_to(druck),n,info)
    text=['# Druckzeiten und Material · 06','',
          'OrcaSlicer 2.5.3 · K2 Plus · Generic ASA · 0,4-mm-Düse · 0,20 mm · 6 Wände · 6 Boden- und Deckschichten · Gyroid 40 % · ohne Stützen und Rand.',
          '', 'Alle Platten und der zusätzliche 42-40-Fuß wurden ohne Slicer-Warnung berechnet. Die Zahlen sind Schätzungen inklusive der im Testprofil angesetzten Vorbereitung je Druck. Einzelne Varianten sind Alternativen. Es liegt kein physischer Probedruck vor.','',
          '| Datei | Teile | Lagen | ASA in g | Dauer |','|---|---:|---:|---:|---:|']
    for name,(path,n,s) in daten.items():
        h,minutes=divmod(round(s['time']/60),60)
        gramm=f"{s['weight']:.1f}".replace('.',',')
        text.append(f"| [{name}]({path}) | {n} | {s['layer_count']} | {gramm} | {h} h {minutes:02} min |")
    text+=['','## Beispiel mit normaler Front und 26er Wagen','']
    for name,liste in [('Maßproben',['00_Zuerst']),('Z',['01_Front_26','02_Seiten_26']),('Kopf',['03_Wagen_26','04_Traeger_C25-5','05_Luft_R32_T15']),('Zusammen',['00_Zuerst','01_Front_26','02_Seiten_26','03_Wagen_26','04_Traeger_C25-5','05_Luft_R32_T15'])]:
        h,mins=divmod(round(sum(daten[k][2]['time'] for k in liste)/60),60)
        text.append(f"- {name} · {sum(daten[k][1] for k in liste)} Teile · {round(sum(daten[k][2]['weight'] for k in liste))} g · {h} h {mins:02} min")
    (druck/'Druckzeiten.md').write_text('\n'.join(text)+'\n')

def packen():
    for path in druck.glob('*/*.stl'):lese(path)
    for md in druck.glob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',md.read_text()):
            assert link.startswith('https://') or (druck/link).exists(),link
    dateien=[(p,p.relative_to(druck)) for p in druck.rglob('*') if p.is_file()]
    dateien.extend((SRC/(name+'.stl'),'0_Abgleich/'+Path(name).name+'.stl') for name,x,y in A[:3])
    cad=[(p,p.relative_to(d)) for ordner in ('CAD','Einzelteile') for p in (d/ordner).rglob('*') if p.suffix in ('.FCStd','.step')]
    cad.extend((p,'Ansichten/'+p.name) for p in d.glob('06_*.png'))
    cad.extend([(d/'check.log','Geometrie.txt'),(d/'montage_final.log','Montagepruefung.txt')])
    cad.extend((p,p.name) for p in druck.glob('*.md'))
    cad.append((druck/'Messpunkte.svg','Messpunkte.svg'))
    assert len(list((d/'Einzelteile').rglob('*.step')))==len(list(druck.glob('*/*.stl')))
    assert 'Alle obigen Geometrieprüfungen bestanden' in (d/'check.log').read_text()
    assert 'Fehler bei der Montageprüfung 0' in (d/'montage_final.log').read_text()
    for name,src in [('Druck',dateien),('CAD',cad)]:
        path=OUT/('CraneXY-06-'+name+'.zip')
        with ZipFile(path,'w',ZIP_DEFLATED,compresslevel=7) as z:
            for p,n in src:
                assert Path(n).suffix in ('.FCStd','.step','.txt','.md','.png','.3mf','.stl','.svg')
                z.write(p,str(n))
        with ZipFile(path) as z:
            assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
            print(name,len(src),'Dateien,',path.stat().st_size,'Bytes')
if __name__=='__main__':
    statistiken()
    packen()
