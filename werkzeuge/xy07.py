"""CraneXY 07, CoreXY auf zwei Ebenen. Kaltmuster. Koordinaten in mm."""
import FreeCAD as App
import Part,MeshPart
from math import pi
from werkzeuge.teile06 import ROOT, V,X,Y,Z, box, poly, rippe, lage, seite, scheibe, zloch
from werkzeuge import teile06 as io

D=ROOT/'lokal'/'07'
STL=ROOT/'druck'/'07'
R=20/pi # Wirkradius des 20T, GT2
S=6.65 # Referenz Ø12 glatt plus Abstand Rücken bis Zugstrang. Am echten Riemen prüfen.
M=294.5
F=65
H=640
E=20 # Querstränge liegen vor der X-Profilmitte
A,B=768,790
T=261.5 # rechte Außenfläche bei 443 mm innen, linke Station gespiegelt
I=M-R-S

def cyl(x,y,z,d,l,axis=Z):
    return Part.makeCylinder(d/2,l,V(x,y,z),axis)

def cut(s,x,y,z,d,l,axis=Z):
    return s.cut(cyl(x,y,z,d,l,axis))

def slot(s,x,y,z,d,dy,h):
    # Y-Langloch, Einstellweg über beide Enden dy
    for v in (-dy/2,dy/2):s=cut(s,x,y+v,z,d,h)
    return s.cut(box(x-d/2,y-dy/2,z,d,dy,h)).removeSplitter()

def sattel(r):
    # Lokaler Bezug Mitte Y-Wagen. Vorne bleibt die Bahn des X-Wagens frei.
    s=box(-39,-21,0,58,43,11,3,'Z')
    s=s.fuse(box(-39,-10,11,58,32,9))
    s=s.fuse(box(-39,10,20,58,12,20,2,'Y'))
    for x in (-r/2,r/2):
        for y in (-r/2,r/2):
            s=cut(s,x,y,-1,4.6,45)
            s=cut(s,x,y,6.5,9.3,36)
    # Zwei M5 zur hinteren Nut des 2020. Vor dem Einsetzen des Profils montieren.
    for x in (-29,0):s=cut(s,x,9,30,5.6,16,Y)
    return s.removeSplitter()

def bruecke():
    # Montage in der oberen Nut. Linke und rechte Grundplatte sind gespiegelt.
    s=poly([(202,-9.6),(253,-9.6),(257,-13.6),(257,-40),(320,-40),(320,9.6),(202,9.6)],745,11,2.8)
    for x in (209,237):s=zloch(s,x,0,5.6)
    for x,y in [(M,-E+R),(I,-E-S)]:
        s=zloch(s,x,y,5.4)
        s=cut(s,x,y,744,10.8,5.5)
    for y in (-31,-9):s=zloch(s,313,y,5.6)
    return s.removeSplitter()

def turm(y0,abstand):
    s=box(306,y0-7,756,14,abstand+14,46,2,'Z')
    for y in (y0,y0+abstand):s=zloch(s,313,y,5.6)
    return s
def deckel(hinten=False):
    if hinten:
        s=box(282,H-18,802,38,36,8,3,'Z')
        s=zloch(s,M,H,5.4)
        yy=(H-11,H+11)
    else:
        s=poly([(270,-38),(320,-38),(320,-2),(284,-2),(270,-16)],802,8,3)
        for x,y in [(M,-E+R),(I,-E-S)]:s=zloch(s,x,y,5.4)
        yy=(-31,-9)
    for y in yy:s=zloch(s,313,y,5.6)
    return s

def motor(z,b=443):
    # Welle zeigt nach oben. Rücken liegt an der äußeren Y-Nut und über
    # eine Beilage am Frontpfosten. Drucklage auf der langen Innenfläche.
    top=z-8
    s=rippe(T,8,[(1,682),(24,682),(33,657.3),(97,657.3),(106,681),(106,top),(26,top),(1,top-12)])
    s=s.fuse(box(T,25,top-6,58.5,81,6,3,'Z'))
    for y in (25,98):
        s=s.fuse(poly_xz([(T,top-68),(T+8,top-68),(320,top-33),(320,top-6),(T,top-6)],y,8))
    # M5-Schieber drückt gegen das hintere Motorgehäuse. Langlöcher klemmen.
    s=cut(s,M,97,top-24,6.4,11,Y)
    for x in (-15.5,15.5):
        for y in (-15.5,15.5):s=slot(s,M+x,F+y,top-7,3.6,10,9)
    s=slot(s,M,F,top-7,25,10,9)
    for y,h in [(42,667),(66,667),(90,667),(10,697),(10,733)]:
        s=cut(s,T-1,y,h,5.6,11,X)
    if b==444:s=s.cut(box(T-1,0,650,1.5,120,150))
    return s.removeSplitter()
def poly_xz(p,y,h):
    v=[V(x,y,z) for x,z in p]
    return Part.Face(Part.makePolygon(v+v[:1])).extrude(Y*h)

def beilage(t):
    s=box(0,0,0,17,51,t,2,'Z')
    for y in (7.5,43.5):s=zloch(s,8.5,y,5.6)
    return s

def heck():
    # Von außen an die freie Profilnut, vor der Strebenwange. Absatz über
    # der Wange, Aussparung für den Endwinkel durch die separate Beilage.
    s=rippe(274,12,[(478,657.3),(557,657.3),(557,677),(580,693),(658,693),
                   (658,756),(603,756),(589,715),(478,715)])
    # Freier Bereich unter der auskragenden Endplatte, zwei Stege.
    s=s.fuse(box(286,609,745,34,49,11))
    for y in (609,650):
        s=s.fuse(poly_xz([(286,697),(291,697),(320,740),(320,745),(286,745)],y,8))
    # Die Gewindeachsen für den Deckelturm liegen zwischen den Stegen.
    for y in (490,518,546):s=cut(s,273,y,667,5.6,15,X)
    for x,y in [(M,H),(313,H-11),(313,H+11)]:
        s=cut(s,x,y,690,5.4 if x==M else 5.6,70)
        s=cut(s,x,y,691,11.4,54)
    return s.removeSplitter()

def unterlage(t):
    s=box(0,0,0,76,19.5,t,2,'Z')
    for x in (10,38,66):s=zloch(s,x,9.75,5.6)
    return s

def klemme():
    # Rechter Träger. Außenfläche X=41 als Druckbasis, hinten zwei Querverbindungen.
    p=box(14,-30,754,27,9.35,51,2,'Y')
    p=p.fuse(box(31.5,-38,750,9.5,8,31,1.3,'Y'))
    p=p.fuse(box(31.5,-30,750,9.5,9.35,10,1.3,'Y'))
    for z in (754.5,774):p=cut(p,35,-39,z,4.1,8,Y)
    for x,z in presspunkte():p=cut(p,x,-20,z,4.1,7,-Y)
    return p.removeSplitter()

def presspunkte():
    return [(x,z) for x in (19.5,36) for z in (759,800)]+[(23,779)]

def backe():
    # Zahnseite +Y. Offene Rippen greifen zwischen die Zähne des echten Riemens.
    # Zahnpitch 2 mm. Über die Kompression entscheidet eine echte Passprobe.
    q=box(14,-19.0,754,27,5.7,51,2,'Y')
    for x in range(16,41,2):
        for z in (A,B):
            q=q.fuse(poly([(x-.50,-19),(x-.34,-19.98),(x+.34,-19.98),(x+.50,-19)],z-5,10))
    for x,z in presspunkte():q=cut(q,x,-20,z,3.5,9,Y)
    return q.removeSplitter()

def richtlehre():
    # Bezug an einer Profilkante. Bei aufliegender Lasche ist die innere
    # Schienenflanke 2,5 mm von der Kante entfernt. Freiraum über der Schiene.
    return poly([(-4,-9),(0,-9),(0,0),(2.5,0),(2.5,16),(18,16),(18,3),
                 (21.5,3),(21.5,20),(-4,20)],0,12)

def module():
    yield 'Bruecke/Lehre_15_10',richtlehre(),'-z'
    for r in (26,):
        for s,n in ((1,'R'),(-1,'L')):
            yield 'Bruecke/Sattel_'+n+'_'+str(r),seite(sattel(r),s),'-z'
    for s,n,band,z in [(1,'R','A',A),(-1,'L','B',B)]:
        yield 'Bruecke/Arm_'+n,seite(bruecke(),s),'+z'
        yield 'Bruecke/Deckel_'+n,seite(deckel(),s),'-z'
        for b in (443,444):
            yield 'Antrieb/Motor_'+band+'_'+n+'_'+str(b),seite(motor(z,b),s),'-x' if s==1 else '+x'
        yield 'Antrieb/Heck_'+n,seite(heck(),s),'-x' if s==1 else '+x'
        yield 'Antrieb/Heckdeckel_'+n,seite(deckel(True),s),'-z'
        yield 'Klemmen/Traeger_'+n,seite(klemme(),s),'+x' if s==1 else '-x'
        yield 'Klemmen/Backe_'+n,seite(backe(),s),'+y'
    yield 'Antrieb/Turm',turm(-31,22),'-z'
    for b in (443,444):
        yield 'Antrieb/Pfosten_'+str(b),beilage((b-440)/2),'-z'
        yield 'Antrieb/Heckdistanz_'+str(b),unterlage(274-(b/2+40)),'-z'

def main():
    D.mkdir(parents=True,exist_ok=True)
    io.D,io.STL=D,STL
    for n,q,unten in module():io.export(n,q,unten)
if __name__=='__main__':main()
