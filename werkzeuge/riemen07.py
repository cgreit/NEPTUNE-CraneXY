"""Verlauf auf der Wirklinie. Eingabe X und Brückenmitte, nicht Düsen-Y. Maße in mm."""
import FreeCAD as App
import Part
from math import pi,dist,isclose
from itertools import product
from werkzeuge.xy07 import (R,S,M,F,H,E,A,B,I,V,X,Y,Z,cyl,box,seite,lage,
    scheibe,deckel,turm,bruecke,motor,heck,unterlage,beilage,klemme,backe,sattel,presspunkte)

def weg(x,b,f=F):
    q=b-E
    # Ebene A. In Laufrichtung mit Uhrzeigersinn außer an der glatten Rolle.
    # B entsteht durch Spiegelung des Wegs für -X. Gradwerte für die CAD-Sektoren positiv.
    l=[((x-41,q),(-M,q)),((-M-R,q+R),(-M-R,H)),((-M,H+R),(M,H+R)),
       ((M+R,H),(M+R,f)),((M-R,f),(M-R,q-S)),((I,q),(x+41,q))]
    a=[(-M,q+R,R,180,90),(-M,H,R,90,90),(M,H,R,0,90),(M,f,R,180,180),(I,q-S,S,0,90)]
    return l,a

def laenge(x,b,f=F):
    l,a=weg(x,b,f)
    ls=[dist(u,v) for u,v in l]
    la=[r*winkel*pi/180 for _,_,r,_,winkel in a]
    for i,(cx,cy,r,_,_) in enumerate(a):
        for j,k in ((i,1),(i+1,0)):
            p=l[j][k]
            assert isclose(dist(p,(cx,cy)),r)
            assert abs(sum((u-v)*(w-v) for u,v,w in zip(l[j][1-k],p,(cx,cy))))<1e-6
    return sum(ls)+sum(la),sum(ls[:4])+sum(la[:3]),min(ls)
def test():
    L,start,_=laenge(0,365)
    for s,x,b,f in product((1,-1),(-210,0,210),(155,365,575),(60,65,70)):
        l,anfang,gerade=laenge(s*x,b,f)
        assert isclose(l,L+2*(F-f)) and gerade>0
        assert isclose(anfang-start,s*x-(b-365)+F-f,abs_tol=1e-8)
    print('54 Wege, Zugstrang frei',round(L,3),'mit 2 × 27',round(L+54,3),'Rest von 5000',round(5000-2*(L+54),3),flush=True)

def band(x,b,s,f=F):
    l,a=weg(s*x,b,f)
    z=(A if s==1 else B)-4.5
    teile=[]
    for (x1,y1),(x2,y2) in l:
        dx=abs(x1-x2)
        dy=abs(y1-y2)
        teile.append(box(min(x1,x2)-(0 if dx else .65),min(y1,y2)-(0 if dy else .65),
                         z,dx or 1.3,dy or 1.3,9))
    for cx,cy,r,anfang,winkel in a:
        t=Part.makeCylinder(r+.65,9,V(cx,cy,z),Z,winkel).cut(cyl(cx,cy,z-1,2*(r-.65),11))
        t.rotate(V(cx,cy,z),Z,anfang)
        teile.append(t)
    return [seite(q,s) for q in teile]

def antrieb(x,y,z,r):
    # Hüllmodell der Lauffläche, ohne Zähne. Flanschabstand 11 mm.
    q=scheibe((r-.65)*2,5.1,14,x,y,z-7)
    for h in (z-7,z+5.5):q=q.fuse(scheibe(15,5.1,1.5,x,y,h))
    return q.removeSplitter()

def rolle(x,y,z,r):
    # BZ 3D, Nennhöhe 13, Borde Ø18. Die Zahnung ist als Wirkkontur vereinfacht.
    q=scheibe(12 if r==S else 2*(r-.65),5.1,13,x,y,z-6.5)
    for h in (z-6.5,z+5.5):
        q=q.fuse(scheibe(18,5.1,1,x,y,h))
    return q.removeSplitter()

def aufbau(breite=443,f=F,innen=-10):
    """Alle neuen Teile in Montagekoordinaten, bei X = 0 und Brücke = 365."""
    for s,n,z in [(1,'R',A),(-1,'L',B)]:
        def add(name,col,q,g='fest'):
            return name+'_'+n,col,g,seite(q,s)
        aussen=breite/2+40
        yield add('Sattel26','adapter',lage(sattel(26),(aussen-20-innen,365,705)),'bruecke')
        yield add('Arm','luft',lage(bruecke(),(0,365,0)),'bruecke')
        yield add('Motorhalter','adapter',motor(z,breite))
        yield add('Pfosten','bronze',lage(lage(beilage(aussen-260),(0,0,0),Y,90),(260,1.5,689.5),X,90))
        yield add('Heck','adapter',heck())
        yield add('Heckdistanz','bronze',lage(lage(unterlage(274-aussen),(0,0,0),X,90),(aussen,480,657.25),Z,90))
        yield add('Motor42x40','dunkel',box(M-21,f-21,z-54,42,42,40,2,'Z'))
        yield add('Motorbund','stahl',cyl(M,f,z-14,22,2))
        yield add('Motorwelle','stahl',cyl(M,f,z-12,5,18))
        yield add('Antrieb20','bronze',antrieb(M,f,z,R).fuse(scheibe(15,5.1,5,M,f,z-12)).removeSplitter())
        for j,(u,v) in enumerate(product((-15.5,15.5),repeat=2)):
            yield add('M3Flansch'+str(j),'stahl',cyl(M+u,f+v,z-8,6.6,2.4))
        for rear,g,tag in [(False,'bruecke','X'),(True,'fest','H')]:
            dy=0 if rear else 365
            yt=H if rear else 365-E
            yield add('Turm'+tag,'alu',turm(yt-11,22),g)
            yield add('Deckel'+tag,'luft',lage(deckel(rear),(0,dy,0)),g)
            for i,y in enumerate((yt-11,yt+11)):
                yield add('Turmbolzen'+tag+str(i),'stahl',cyl(313,y,745,5,75).fuse(cyl(313,y,742,9.5,3)).fuse(cyl(313,y,810,9.5,6)),g)
            achsen=[(M,H,[(A,R),(B,R)])] if rear else [
                (M,yt+R,[(A if s==-1 else B,R)]),(I,yt-S,[(z,S)])]
            for k,(x,y,rollen) in enumerate(achsen):
                h=745 if rear else 749.5
                t=tag+str(k)
                yield add('Achse'+t,'stahl',cyl(x,y,h,5,75 if rear else 70).fuse(cyl(x,y,h-3,9.5,3)).fuse(cyl(x,y,810,9.5,6)),g)
                unten=756
                for m,(zz,r) in enumerate(rollen):
                    yield add(('Glatt' if r==S else 'Zahn')+tag+str(m),'stahl' if r==S else 'bronze',rolle(x,y,zz,r),g)
                    yield add('Huelse'+t+str(m),'stahl',scheibe(7,5.1,zz-6.5-unten,x,y,unten),g)
                    unten=zz+6.5
                yield add('Huelse'+t+'oben','stahl',scheibe(7,5.1,802-unten,x,y,unten),g)
        yield add('Traeger','adapter',lage(klemme(),(0,365,0)),'kopf')
        yield add('Backe','luft',lage(backe(),(0,365,0)),'kopf')
        for k,(x,h) in enumerate(presspunkte()):
            yield add('M3Backe'+str(k),'stahl',cyl(x,365-13.3,h,5.8,1.8,Y),'kopf')
        for j,x in enumerate((209,237)):
            yield add('M5Arm'+str(j),'stahl',cyl(x,365,756,10,3.8),'bruecke')
        for j,x in enumerate((aussen-49-innen,aussen-20-innen)):
            yield add('M5Sattel'+str(j),'stahl',cyl(x,387,735,10,3.8,Y),'bruecke')
        for j,(u,v) in enumerate(product((-13,13),repeat=2)):
            yield add('M4Sattel'+str(j),'stahl',cyl(aussen-20-innen+u,365+v,711.5,8,3.5),'bruecke')
if __name__=='__main__':test()
