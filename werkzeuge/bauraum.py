"""FreeCAD-Prüfung von Ausgangslage und möglichen Fahrwegen. Keine Steuerdaten."""
import FreeCAD as App
import Part
import Spreadsheet
from pathlib import Path
from itertools import combinations

root = Path(__file__).resolve().parents[1]
def koerper(doc):
    return [o for o in doc.Objects if o.TypeId in ('Part::Feature','Part::Box','Part::Cylinder','Part::Extrusion')
            and not o.Name.startswith('Nutprofil')]

def schnitt(a,b):
    r,s=a.BoundBox,b.BoundBox
    if all(min(getattr(r,i+"Max"),getattr(s,i+"Max"))-max(getattr(r,i+"Min"),getattr(s,i+"Min"))>0.0001 for i in "XYZ"):
        return a.common(b).Volume > 0.0001
    return False

def pruefen():
    for path in sorted((root/'cad').glob('0[12]_*.FCStd')):
        d=App.openDocument(str(path))
        d.recompute()
        teile=koerper(d)
        fehler=[(a.Label,b.Label) for a,b in combinations(teile,2) if schnitt(a.Shape,b.Shape)]
        print(path.name,len(teile),'Körper, Überdeckungen in Ausgangslage',fehler)
        assert not fehler
        if not hasattr(d,'Kopf'):
            App.closeDocument(d.Name)
            continue
        step=Part.read(str(root/'cad/02_Strebenstudie.step'))
        assert step.isValid() and len(step.Solids)==len(teile)
        print('STEP vollständig und gültig.')
        m=d.Masse
        platte=d.Bett.Group[0].Shape
        for a in teile:
            if a.Label.startswith(('Originalsäule','T8 •','Mutter •','Z links • Lochbild','Z rechts • Lochbild')):
                # Minimale Entfernung zur Bettplatte in X/Y über alle Höhen hinweg
                p=platte.BoundBox
                saeule=Part.makeBox(p.XLength,p.YLength,800,App.Vector(p.XMin,p.YMin,0))
                print(a.Label,round(saeule.distToShape(a.Shape)[0],2),'mm zur projizierten Platte')
        # Zum Vergleich mit dem ursprünglichen Nennmaß. Kopf mit Düse in Bettmitte.
        kopf=d.Kopf.Group
        duese=next(o.Shape.BoundBox for o in kopf if o.Label.startswith('Düse'))
        mitte=m.BettY.Value
        schienen=[o for o in teile if o.Label.startswith(('Seitenprofil ', 'Originalsäule ', 'Y-Schiene ','Z-Schiene ','T8 •'))]
        # Konservativer Quader je Kopfelement auf dem Weg von Bettmitte ±210 in Y.
        limits=[]
        for a in kopf:
            k=a.Shape.BoundBox
            for b in schienen:
                r=b.Shape.BoundBox
                if k.ZMax<=r.ZMin or k.ZMin>=r.ZMax: continue
                if mitte-210+k.YMin-duese.Center.y>=r.YMax or mitte+210+k.YMax-duese.Center.y<=r.YMin: continue
                if r.XMin>0: limits.append((r.XMin-k.XMax+duese.Center.x,'rechts',a.Label,b.Label))
                if r.XMax<0: limits.append((k.XMin-duese.Center.x-r.XMax,'links',a.Label,b.Label))
        for seite in ('links','rechts'):
            print('Grenze der Hüllquader ab Mitte',min(v for v in limits if v[1]==seite))
        for x in (-210,-170,170,210):
            for y in (mitte-210,mitte,mitte+210):
                treffer=[]
                for a in kopf:
                    q=a.Shape.copy()
                    q.translate(App.Vector(x-duese.Center.x,y-duese.Center.y,0))
                    for b in schienen:
                        if schnitt(q,b.Shape): treffer.append((a.Label,b.Label))
                print('Kopf an X/Y',x,y,'Schnitte mit ausgewählten festen Teilen',len(treffer), sorted(set(n.split(' •')[0] for _,n in treffer)))
        # Z-Beispiele. Stationär bleiben Schienen, Kupplungen, Spindeln und Motoren.
        hubteile=[o for o in teile if o.Label.startswith(('Z links •','Z rechts •','Z vorne rechts •','Mutter •'))]
        hubteile+=d.Bett.Group+d.Tragwerk.Group+d.Konsolen.Group
        fest=[o for o in teile if o not in hubteile]
        for z in (duese.ZMin-480,duese.ZMin):
            hits=[]
            for a in hubteile:
                q=a.Shape.copy()
                q.translate(App.Vector(0,0,z-m.BettZ.Value))
                for b in fest:
                    if schnitt(q,b.Shape): hits.append((a.Label,b.Label))
            print('Bettoberseite bei',round(z,2),'mm • Überdeckungen',hits)
        App.closeDocument(d.Name)

if __name__=='__main__':
    pruefen()
