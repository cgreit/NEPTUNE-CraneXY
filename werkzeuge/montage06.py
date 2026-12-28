"""Kalte Montageprüfungen für den Satz 06. Prüfhüllen ersetzen keine reale Verschraubung."""
import FreeCAD as App
import Part, Spreadsheet
from itertools import product,combinations
from werkzeuge.teile06 import ROOT,D,lage,V,X,Y,Z,schuh,motor,seite,scheibe
from werkzeuge.bauraum import schnitt,koerper
from werkzeuge.bau06 import kopf,paarcheck

def stift(d,h,x,y,z,achse):
    return Part.makeCylinder(d/2,h,V(x,y,z),achse)

def check(q,teile,name):
    fehler=[n for n,s in teile if schnitt(q,s)]
    if fehler:print('TREFFER',name,fehler)
    return int(bool(fehler))

def innen(d,r,c,p,t):
    # Die bestehenden Referenzkörper werden in Düsenkoordinaten neu kombiniert.
    src=[(o,'',g.Name) for g in d.Objects if g.TypeId=='App::DocumentObjectGroup' for o in g.Group
         if o.Name.startswith('Ref') or g.Name=='Hotend' or o.Name in ('Sensor','Stecker','Hulse0','Hulse1','Hulse2','RadRechts')]
    k=kopf(src,r,p,t,c)
    form={n:q for n,col,g,q in k}
    for n in ('Front','Rotor'):form[n]=d.getObject(n).Shape
    alles=list(form.items())
    inter=[(a,b) for (a,q),(b,s) in combinations(alles,2) if not (a.startswith('Ref') and b.startswith('Ref')) and schnitt(q,s)]
    print('Raster, C, Gebläse, Dicke',r,c,p,t,'Überdeckungen',inter,flush=True)
    err=len(inter)
    pruef=[]
    for a,b in product((-1,1),repeat=2):
        x,z=a*r/2,35+b*r/2
        pruef.extend([('M4-Kopf mit Scheibe',stift(8,3.4,x,35,z,-Y)),('M4-Wagen',stift(4,7,x,35,z,Y))])
        x,z=a*35,54.5 if b<0 else 74
        pruef.extend([('M3-Verbund',stift(3,35,x,11,z,Y)),('M3-Kopf',stift(5.8,1.8,x,11,z,-Y)),('M3-Mutter',stift(6.5,2.5,x,42,z,Y).cut(stift(3.1,3,x,42,z,Y)))])
        x,z=a*12,29+b*12
        pruef.extend([('M2.5 vorn',stift(2.5,16,x,-43.4,z,Y)),('M2.5 Kopf',stift(5,2,x,-43.4,z,-Y))])
        for h in (-1,1):
            y,z=-13+a*p/2,36+b*p/2
            pruef.extend([('Seite',stift(3,t+3,h*(30+t),y,z,X*(-h))),('Gebläsekopf',stift(5.6,2,h*(30+t),y,z,X*h))])
    for h in (-1,1):
        for y in (-15.5,8.5):
            pruef.extend([('Kanal',stift(3,t+3,h*(30+t),y,11.5,X*(-h))),('Kanalkopf',stift(5.6,2,h*(30+t),y,11.5,X*h))])
        for z in (21,39):
            pruef.extend([('Frontkanal',stift(3,6,h*27.65,-21,z,X*(-h))),('Kopf Frontkanal',stift(5.7,1.85,h*27.65,-21,z,X*h))])
        x=-25+h*5.25
        pruef.extend([('Eddy',stift(3,23,x,15.7,25.39,Y)),('Eddy-Kopf',stift(5.7,1.8,x,15.7,25.39,-Y))])
    for x,z in [(0,74-c),(-7.5,74),(7.5,74)]:
        pruef.extend([('Buchse bis Metallauflage',stift(3,14.5,x,22,z,-Y)),('Buchsenkopf',stift(5.7,2,x,22,z,Y))])
    for n,q in pruef:err+=check(q,alles,n+str(q.BoundBox))
    for (a,q),(b,s) in combinations(pruef,2):
        if schnitt(q,s):
            print('TREFFER Schrauben',a,b,q.BoundBox,s.BoundBox)
            err+=1
    for name in ('Frontkanal','KanalRechts','KanalLinks'):
        if name=='Frontkanal':punkte=[(0,-29,29),(0,-11,37),(0,-5,37)]
        else:
            h=1 if name.endswith('Rechts') else -1
            punkte=[(x*h,-3,z) for x,z in [(34,17),(34,10),(30,8),(20,6),(15,4.9)]]
        for a,b in zip(punkte,punkte[1:]):
            dv=V(*b)-V(*a)
            err+=check(stift(2,dv.Length,*a,dv),[(name,form[name])],'Luftweg')
    return err

def antrieb():
    err=0
    for (front,extra),r in product([(True,0),(True,10),(False,0)],[26,27]):
        x,y,u,v=(62+extra,-18,74+extra,27) if front else (1,30,49,-31)
        details=[('Konsole',schuh(front,r,extra=extra)),('T8',stift(8,120,x,y,-60,Z)),('Hals',scheibe(10,8.2,11,x,y,3))]
        for a,b in product([-r/2,r/2],repeat=2):
            for q in [stift(4,8,a,0,b,Y),stift(8,3,a,8,b,Y),stift(6.4,65,a,11,b,Y)]:
                err+=check(q,details,'Z-Wagenschraube/Werkzeug '+str(q.BoundBox))
        for a,b in [(8,0),(-8,0),(0,8),(0,-8)]:
            for q in [stift(3,20,x+a,y+b,14,Z),stift(5.6,2,x+a,y+b,14,-Z),stift(6.4,3,x+a,y+b,30,Z)]:
                err+=check(q,details,'T8 Schraube '+str(q.BoundBox))
        for q in [stift(5,28,u,v,18,Z),stift(10,5,u,v,18,-Z),stift(7,70,u,v,13,-Z)]:
            err+=check(q,details,'M5 Auflage')
    for h in (34,40):
        for a,b in product((-1,1),repeat=2):
            fuss=[('Fuss',motor(h))]
            err+=check(stift(5,h+7,14*a,31*b,0,Z),fuss,'Motorfuß auf Boden')
            err+=check(stift(3,6,15.5*a,15.5*b,h+1,Z),fuss,'Motor')
    return err
def main():
    e=antrieb()
    print('Fehler an Z',e)
    d=App.openDocument(str(D/'CAD/06_Kopf.FCStd'))
    for r,c,p,t in [(26,25.5,32,15),(27,26,33,10),(26,26,33,15),(27,25.5,32,10)]:
        e+=innen(d,r,c,p,t)
    App.closeDocument(d.Name)
    d=App.openDocument(str(D/'CAD/06_Rahmen.FCStd'))
    d.recompute()
    teile=[(o.Label,o.Shape) for o in koerper(d)]
    for h,z in product((-35,35),(54.5,74)):
        e+=check(stift(6.6,90,h,285+42,700+z,Y),teile,'Zugang von hinten '+str((h,z)))
    # Versatz in X bei zwei möglichen Nuten. Vorderen Motor und Auflage gemeinsam prüfen.
    for offset in (-10,0,10):
        lang=max(0,offset)
        bewegt=[]
        fest=[]
        for n,q in teile:
            if n.startswith(('Z-Schiene vorne','Z vorne rechts')):
                bewegt.append((n,lage(q,(offset,0,0))))
            elif n=='Z06SchuhVorne':
                bewegt.append((n,lage(seite(schuh(True,26,extra=lang),-1),(240+offset,48,240))))
            elif n.startswith('Z06') and n.endswith('Vorne'):
                bewegt.append((n,lage(q,(min(0,offset),0,0))))
            else:fest.append((n,q))
        for i,(n,q) in enumerate(bewegt):
            e+=check(q,fest+bewegt[:i],n+' / X '+str(240+offset))
        print('Front in Montageposition, Schienenmitte',240+offset,'T8',178+min(0,offset),'Ausladung',62+lang)
    print('Fehler bei der Montageprüfung',e)
    assert e==0
    App.closeDocument(d.Name)
if __name__=='__main__':main()
