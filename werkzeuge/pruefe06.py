"""Prüfung der 06-Baugruppen. Nur das gezeichnete Modell, ohne Betriebslasten."""
import FreeCAD as App
import Part, Spreadsheet
from itertools import combinations, product
from werkzeuge.bauraum import schnitt,koerper,root
from werkzeuge.fahrweg import gruppen,bereich,abstand
from werkzeuge.z_last import anteile

def pruefen():
    pfad=root/'lokal/06/CAD'
    for name in ('06_Kopf','06_Rahmen'):
        d=App.openDocument(str(pfad/(name+'.FCStd')))
        d.recompute()
        p=Part.read(str(pfad/(name+'.step')))
        s=koerper(d)
        assert p.isValid() and all(o.Shape.isValid() for o in s)
        print(name,len(s),'Objekte,',len(p.Solids),'STEP-Volumenkörper')
        assert len(p.Solids)==sum(len(o.Shape.Solids) for o in s)
        assert abs(sum(o.Shape.Volume for o in s)/p.Volume-1)<.00001
        if name=='06_Kopf':App.closeDocument(d.Name)
    m=d.Masse
    v={'kopf':(1,1,0),'bruecke':(0,1,0),'bett':(0,0,1),'fest':(0,0,0)}
    w=[(-210-m.Schlitten.Value,210-m.Schlitten.Value),
       (m.BettY.Value-210+m.Vorbau.Value-m.Bruecke.Value,m.BettY.Value+210+m.Vorbau.Value-m.Bruecke.Value),
       (m.Nullhoehe.Value-480-m.BettZ.Value,m.Nullhoehe.Value-m.BettZ.Value)]
    print('Hübe relativ zur Datei',w)
    fehler=[]
    for breite in [443,444]:
        m.set(m.getCellFromAlias('ObenLicht'),f'={breite} mm')
        d.recompute()
        assert not [o.Label for o in d.Objects if 'Invalid' in o.State or 'Error' in o.State]
        teile=list(gruppen(d))
        def teil(n):
            return next(o.Shape.BoundBox for o,g in teile if o.Label.startswith(n))
        print('Öffnung',breite,'mm')
        for n in ('Hohe Säule rechts','Z-Schiene vorne','Z vorne rechts • Loch','Z rechts • Loch','Z06FussVorne','Z06SchuhVorne','Z06SpindelRechts','K06Spitze','K06Sensor','Längsträger rechts','Querträger vorne'):
            print(n,teil(n))
        assert abs(teil('Z rechts • Loch').YMin-teil('Z vorne rechts • Loch').YMax-297)<.001
        assert abs(teil('Z-Schiene vorne').YMin-teil('Hohe Säule rechts').YMax)<.001
        assert abs(teil('Z-Schiene vorne').Center.x-240)<.001
        assert abs(teil('K06Spitze').ZMin-m.Nullhoehe.Value)<.001
        assert abs(teil('Seitenprofil rechts').XMin-teil('Seitenprofil links').XMax-breite)<.001
        intern,kandidaten=[],[]
        for (a,ga),(b,gb) in combinations(teile,2):
            spanne=bereich(v[ga],v[gb],w)
            achse,dist=abstand(a.Shape.BoundBox,b.Shape.BoundBox,spanne)
            if achse>=-0.0001:continue
            paar=(a.Label,b.Label)
            if ga==gb:
                if schnitt(a.Shape,b.Shape):
                    (intern if all(x.startswith('K06Ref') for x in paar) else fehler).append(paar)
                continue
            kandidaten.append(paar)
            for delta in product(*[sorted({l,h,(l+h)/2}) for l,h in spanne]):
                q=a.Shape.copy()
                q.translate(App.Vector(*delta))
                if schnitt(q,b.Shape):fehler.append((paar,delta))
        print('Überdeckungen aus der Fremdreferenz',intern)
        print('Bewegte Hüllquader mit Überlappung, geprüft bei Minimum, Mitte und Maximum je freier Achse',kandidaten)
        print('Sonstige Überschneidungen',fehler)
        for x,y in product((-210,0,210),(75,285,495)):
            delta=(x-m.Schlitten.Value,y+m.Vorbau.Value-m.Bruecke.Value,m.Nullhoehe.Value-m.BettZ.Value)
            bewegt=[]
            for o,g in teile:
                q=o.Shape.copy()
                q.translate(App.Vector(*[dd*t for dd,t in zip(delta,v[g])]))
                bewegt.append((o.Label,g,q))
            fehl=[(n,b) for n,g,q in bewegt if n.startswith('K06') for b,h,r in bewegt if h!='kopf' and schnitt(q,r)]
            spitze=next(q for n,g,q in bewegt if n=='K06Spitze').BoundBox
            assert abs(spitze.Center.x-x)<.001 and abs(spitze.Center.y-y)<.001
            print('Düse',x,y,'mm, Bett oben, Kollisionen',fehl)
            fehler.extend(fehl)
    assert not fehler,fehler
    App.closeDocument(d.Name)
    print('Alle obigen Geometrieprüfungen bestanden. Keine Festigkeits-, Wärme- oder Betriebsfreigabe.')
if __name__=='__main__':pruefen()
