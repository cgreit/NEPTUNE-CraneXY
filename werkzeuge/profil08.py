"""08 · Profilbefestigung für drei stehende 42-34. Montagekoordinaten, mm."""
import FreeCAD as App
import Part
from itertools import product
from math import sqrt
from werkzeuge import teile06 as io
from werkzeuge.teile06 import ROOT, V, X, Y, Z, box, rippe, zloch, lage, seite
D=ROOT/'lokal/08'
STL=ROOT/'druck/08'
# Deckel bis Unterkante Motor 3. 34 Gehäuse, 8 Flansch, Wellen nach oben.
BODEN=3.
DECKE=BODEN+34
TOP=DECKE+8
ACHSE={'Links':(-238,315),'Rechts':(238,315),'Vorne':(178,30)}
Z_HALT=(13,34)
SPIEL=.2

def durchlass(q,x,y,z,axis):
    # Druck auf Flanschoberseite. Tangentiales 45°-Dach zur Motorunterkante.
    r=2.8
    u=Y if axis==X else X
    p=V(x,y,z)-axis*12
    a=r/sqrt(2)
    tri=[p+u*a-Z*a,p-u*a-Z*a,p-Z*(2*a)]
    dach=Part.Face(Part.makePolygon(tri+tri[:1])).extrude(axis*24)
    return q.cut(Part.makeCylinder(r,24,p,axis).fuse(dach))
def flansch(q,x,y):
    for i,j in product((-15.5,15.5),repeat=2):
        q=zloch(q,x+i,y+j,3.6)
    return zloch(q,x,y,25).removeSplitter()
def seitenhalter():
    # 40 x 20, Mitte X239 Y383. Schiene an der vorderen Breitseite freihalten.
    q=box(209,291,DECKE,60,62,8,4,'Z')
    for x,dx in [(209,10-SPIEL),(259+SPIEL,10-SPIEL)]:
        q=q.fuse(box(x,341,BODEN,dx,52,42,1.8,'Z'))
    for x,dx in [(209,7),(260,9)]:
        q=q.fuse(rippe(x,dx,[(295,DECKE),(295,34),(342,BODEN),(347,BODEN),(347,DECKE)]))
    q=q.fuse(box(210,340,BODEN,58,10,34,2,'Z'))
    for x,z in product((214,264),Z_HALT):
        q=durchlass(q,x,383,z,X)
    return flansch(q,*ACHSE['Rechts'])
def fronthalter():
    # Schiene +Y, Motor links des Pfostens. Vorderseite mit zwei Nutreihen.
    q=box(149,-9,DECKE,68,64,8,4,'Z')
    q=q.fuse(box(149,-9,BODEN,111,9,42,2,'Z'))
    for x,dx in [(149,7),(201,12)]:
        q=q.fuse(rippe(x,dx,[(-3,BODEN),(8,BODEN),(51,33),(51,DECKE),(-3,DECKE)]))
    # Tiefes Querjoch verbindet die keilförmigen Stege direkt mit der Wange.
    q=q.fuse(box(151,-4,BODEN,65,10,34,2,'Z'))
    for x,z in product((230,250),Z_HALT):
        q=durchlass(q,x,-4.5,z,Y)
    return flansch(q,*ACHSE['Vorne'])
def halter():
    q=seitenhalter()
    return {'Links':seite(q,-1),'Rechts':q,'Vorne':fronthalter()}
def austausch(daten):
    # Sämtliche alten Deckelfüße entfernen, Montagepositionen und Zubehör anheben.
    ha=halter()
    for n,c,g,q in daten:
        if n.startswith('Z06Fuss'):
            k=n[7:]
            yield 'Profil08'+k,'adapter','fest',ha[k]
            continue
        if n.startswith('Z06') and g=='fest':
            assert n.startswith(tuple('Z06'+k for k in ('Motor','Bund','Welle','Klemmung','Spindel'))),n
            q=lage(q,(0,0,BODEN-1))
        yield n,c,g,q
def export():
    alt=io.D,io.STL
    io.D,io.STL=D,STL
    try:
        for n,q in halter().items():
            io.export('Z/Profil_'+n,q,'+z')
    finally:
        io.D,io.STL=alt
if __name__=='__main__':export()
