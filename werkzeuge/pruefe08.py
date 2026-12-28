"""Profilanschlüsse, Änderungsprüfung an 06/07 und Rücklesen der 08-Modelle."""
import FreeCAD as App
import Part,Spreadsheet
from itertools import product,combinations
from werkzeuge.bauraum import schnitt,koerper
from werkzeuge.fahrweg import bereich,abstand
from werkzeuge.profil08 import (D,ROOT,V,X,Y,Z,lage,box,BODEN,TOP,ACHSE,Z_HALT,austausch)
from werkzeuge.pruefe07 import rahmen
from werkzeuge.riemen07 import aufbau
from werkzeuge.z_last import anteile

def probe(w):
    f=D/'CAD'/f'08_Profil_{w}.FCStd'
    src=App.openDocument(str(ROOT/'lokal/06/CAD/06_Rahmen.FCStd'))
    g=list(austausch((n,None,t,q) for n,t,q in rahmen(src,w)))+list(aufbau(w))
    neue={n for n,_,t,q in g if n.startswith('Profil08') or (n.startswith('Z06') and t=='fest')}
    assert len(neue)==18 and not any(n.startswith('Z06Fuss') for n,c,t,q in g)
    formen={n:q for n,c,t,q in g}
    assert all(formen[n].isValid() and len(formen[n].Solids)==1 for n in neue)
    v={'kopf':(1,1,0),'bruecke':(0,1,0),'fest':(0,0,0),'bett':(0,0,1)}
    fehler=[]
    for (n,c,t,q),(m,cc,u,s) in combinations(g,2):
        if not {n,m}&neue:continue
        sp=bereich(v[t],v[u],[(-210,210),(-210,210),(-110,370)])
        if abstand(q.BoundBox,s.BoundBox,sp)[0]>=-.0001:continue
        for delta in product(*[sorted({l,h,(l+h)/2}) for l,h in sp]):
            if schnitt(lage(q,delta),s):fehler.append((n,m,delta))
    assert not fehler,fehler
    for name,(x,y) in ACHSE.items():
        h=formen['Profil08'+name]
        def z(k):return formen['Z06'+k+name].BoundBox
        assert abs(z('Motor').ZMin-BODEN)<1e-4 and abs(h.BoundBox.ZMax-TOP)<1e-4
        for k in ['Welle','Klemmung','Spindel','T8Mutter','Bund']:
            b=z(k)
            assert abs(b.Center.x-x)+abs(b.Center.y-y)<.001
        assert abs(z('Spindel').ZLength-600)<.001
        assert abs(z('Spindel').ZMin-z('Welle').ZMax-1.5)<.001
        assert z('Spindel').ZMax>z('T8Mutter').ZMax+370
        assert z('Klemmung').ZMax<z('T8Mutter').ZMin-110
        # Flanschschrauben und 42,5-mm-Gehäusehülle. Welle verschrauben, dann Spindel einsetzen.
        assert not schnitt(h,box(x-21.25,y-21.25,BODEN,42.5,42.5,34))
        for dx,dy in product([-15.5,15.5],repeat=2):
            assert not schnitt(h,Part.makeCylinder(1.5,11,V(x+dx,y+dy,TOP-9)))
            assert not schnitt(h,Part.makeCylinder(3.5,5,V(x+dx,y+dy,TOP)))
        # Schaft und freier Ansetzweg Ø12 ab Außenfläche, ohne spätere Verkleidung.
        for z0 in Z_HALT:
            if name=='Vorne':
                tests=[(V(xx,-9,z0),-Y) for xx in (230,250)]
            else:
                k=1 if name=='Rechts' else -1
                tests=[(V(209*k,383,z0),-X*k),(V(269*k,383,z0),X*k)]
            for p,ax in tests:
                assert not schnitt(h,Part.makeCylinder(2.5,12,p-ax*11,ax))
                werkzeug=Part.makeCylinder(6,70,p,ax)
                assert not [m for m,cc,u,q in g if schnitt(q,werkzeug)],(name,p)
        print(name,'Motor ab',z('Motor').ZMin,'Spindel',z('Spindel').ZMin,z('Spindel').ZMax,flush=True)
    App.closeDocument(src.Name)
    d=App.openDocument(str(f))
    d.recompute()
    teile=koerper(d)
    step=Part.read(str(f.with_suffix('.step')))
    assert all(o.Shape.isValid() for o in teile) and len(teile)==237
    assert {o.Label for o in teile}==set(formen)|{'bandA','bandB'}
    for o in teile:
        if o.Label in neue:assert abs(o.Shape.Volume-formen[o.Label].Volume)<.001
    assert step.isValid() and len(step.Solids)==sum(len(o.Shape.Solids) for o in teile)
    assert abs(sum(o.Shape.Volume for o in teile)/step.Volume-1)<1e-5
    print(w,len(teile),'Objekte, STEP gültig, keine neuen Überdeckungen im Stichprobentest',flush=True)
    App.closeDocument(d.Name)

if __name__=='__main__':
    print('Stützanteile bei zentrischer Last',anteile([(-190,376),(190,376),(166,75)],(0,285)))
    for w in (443,444):probe(w)
