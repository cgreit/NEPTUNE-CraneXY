"""Vergleich zum vorhandenen 06-Modell. Kein Festigkeits- oder Toleranznachweis."""
import FreeCAD as App
import Part,Spreadsheet,os
from itertools import product,combinations
from werkzeuge.fahrweg import gruppen,abstand,bereich
from werkzeuge.bauraum import schnitt,koerper
from werkzeuge.xy07 import D,ROOT,V,Y,lage,box
from werkzeuge.riemen07 import aufbau,band,test

def rahmen(d,w,innen=-10):
    d.Masse.set(d.Masse.getCellFromAlias('ObenLicht'),f'={w} mm')
    p=next(o for o in koerper(d) if o.Label.startswith('Bewegliches X-Profil'))
    p.setExpression('LengthFwd','540 mm')
    p.setExpression('Placement.Base.x','-270 mm')
    d.recompute()
    assert abs(p.Shape.BoundBox.XMin+270)<.001 and abs(p.Shape.BoundBox.XMax-270)<.001
    assert abs(d.Masse.LaengeX.Value-600)<.001
    assert abs(d.Masse.Bruecke.Value-365)<.001 and abs(d.Masse.Schlitten.Value)<.001
    teile=[]
    for o,g in gruppen(d):
        if o in d.SockelXY.Group:continue
        q=o.Shape
        if o.Label.startswith(('Y-Schiene','Y rechts •','Y links •')):
            q=lage(q,(-innen if q.BoundBox.Center.x>0 else innen,0,0))
            assert abs(abs(q.BoundBox.Center.x)-(w/2+20-innen))<.001
        # Nur bei der Außennut die Endwinkel L/R tauschen, Laschen zur Rückseite.
        # Die Wange war in 06 eine Platzbedarfshülle ohne Bohrbild oder Anbindung.
        if innen==-10 and o.Label.startswith('Altes Spindellager'):
            q=q.mirror(V(0,621,0),Y)
            assert abs(q.BoundBox.YMin-620)<.001 and abs(q.BoundBox.YMax-640)<.001
        if innen==-10 and o.Label.startswith('Obere Wange'):
            q=q.cut(box(-350,550,676.5,700,60,30))
            assert abs(q.BoundBox.ZMax-676.5)<.001
        teile.append((o.Label,g,q))
    return teile
def pruefen(stellungen=(-10,0),weiten=(443,444)):
    test()
    d=App.openDocument(str(ROOT/'lokal/06/CAD/06_Rahmen.FCStd'))
    v={'kopf':(1,1,0),'bruecke':(0,1,0),'fest':(0,0,0),'bett':(0,0,1)}
    hub=[(-210,210),(-210,210),(-110,370)]
    fehler=set()
    def pruefe(a,b,x,y,ort):
        if schnitt(x,y):
            if (a,b) not in fehler: print('Kollision',a,b,ort,x.common(y).Volume,flush=True)
            fehler.add((a,b))
    for w,innen in product(weiten,stellungen):
        alt=rahmen(d,w,innen)
        neu=[(n,g,q) for n,c,g,q in aufbau(w,innen=innen)]
        assert all(q.isValid() and len(q.Solids)==1 for n,g,q in neu)
        alle=neu+alt
        print(w,len(neu),'hinzugefügt,',len(alt),'aus 06 inkl. Profil 540',flush=True)
        aenderung=namen(neu)|{n for n,_,_ in alt if n.startswith(('Bewegliches X-Profil','Y-Schiene','Y rechts •','Y links •','Altes Spindellager','Obere Wange'))}
        print('Y-Einzug',innen,flush=True)
        for (n,g,q),(m,k,t) in combinations(alle,2):
            if not {n,m}&aenderung:continue
            sp=bereich(v[g],v[k],hub)
            if abstand(q.BoundBox,t.BoundBox,sp)[0]>=-.0001:continue
            for delta in product(*[sorted({l,h,(l+h)/2}) for l,h in sp]):
                pruefe(n,m,lage(q,delta),t,delta)
        print('Starre Bauteile',len(fehler),'Treffer',flush=True)
        for f in (60,70):
            verschoben=[(n,g,q) for n,c,g,q in aufbau(w,f,innen) if n.startswith(('Motor42','Motorbund','Motorwelle','Antrieb20','M3Flansch'))]
            for n,g,q in verschoben:
                for m,k,t in alle:
                    if m in namen(verschoben) or k!='fest':continue
                    pruefe(n,m,q,t,f)
        for dx,b in product((-210,0,210),(155,365,575)):
            gestellt=[(n,lage(q,(dx*v[g][0],(b-365)*v[g][1],370*v[g][2]))) for n,g,q in alle]
            for sig in (-1,1):
                for i,st in enumerate(band(dx,b,sig)):
                    for n,t in gestellt:
                        pruefe('AB'[sig<0]+str(i),n,st,t,(dx,b))
            print(w,dx,b,'Summierte Treffer',len(fehler),flush=True)
    App.closeDocument(d.Name)
    assert not fehler,fehler
def namen(a):return {n for n,_,_ in a}
if __name__=='__main__':pruefen()
