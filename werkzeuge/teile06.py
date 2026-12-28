"""CraneXY 06, eigene Teile in Einbaulage. Nur kalte, unbelastete Erstmuster."""
import FreeCAD as App
import Part, MeshPart
import math
from pathlib import Path
from werkzeuge.kopf05 import quader as box, bohren, seite, plattensatz, V,X,Y,Z,ROOT
from werkzeuge.bauraum import schnitt

D=ROOT/'lokal'/'06'
STL=ROOT/'druck'/'06'
def zloch(s,x,y,d):
    b=s.BoundBox
    return s.cut(Part.makeCylinder(d/2,b.ZLength+2,V(x,y,b.ZMin-1)))
def poly(pts,z,h,r=0):
    p=[V(x,y,z) for x,y in pts]
    s=Part.Face(Part.makePolygon(p+p[:1])).extrude(Z*h)
    if r:s=s.makeFillet(r,[e for e in s.Edges if e.BoundBox.ZLength>h-.01])
    return s

def rippe(x,breite,p):
    pts=[V(x,y,z) for y,z in p]
    return Part.Face(Part.makePolygon(pts+pts[:1])).extrude(X*breite)

def scheibe(da,di,h,x=0,y=0,z=0):
    return zloch(Part.makeCylinder(da/2,h,V(x,y,z)),x,y,di)

def schuh(vorn,raster,lk=16,extra=0):
    assert extra==0 or (vorn and extra==10)
    # Lokaler Ursprung liegt auf der Montagefläche, u zur Bettmitte und v vom Wagen weg.
    # Oberseite +30 wird auf dem Druckbett platziert. T8-Flansch von unten an +18.
    if vorn:
        umriss=[(-19.5,0),(26,0),(42+extra,-34),(80+extra,-34),(90+extra,-16),(90+extra,40),(54+extra,40),(-19.5,18)]
        x,y,u,v=62+extra,-18,74+extra,27
    else:
        umriss=[(-20.5,0),(26,0),(26,-35),(38,-45),(65,-45),(65,-15),(25,46),(-20.5,46)]
        x,y,u,v=1,30,49,-31
    s=poly(umriss,18,12,3)
    # Durchgehende 8-mm-Anlage, Querwand und Seitenrippen. Freier Schraubendreherweg.
    s=s.fuse(box(-19.5 if vorn else -20.5,0,-23,75+extra if vorn else 62,8,41))
    s=s.fuse(rippe(18.5,6,[(8,-22),(10,-22),(26 if vorn else 35,15),(26 if vorn else 35,18),(8,18)]))
    if not vorn:s=s.fuse(rippe(28,6,[(0,-21),(0,18),(-34,18),(-34,15)]))
    if vorn:
        s=s.fuse(rippe(43+extra,6,[(0,-21),(0,18),(-27,18),(-27,15)]))
        s=s.fuse(rippe(49+extra,6,[(8,-22),(8,18),(31,18),(31,14)]))
    else:
        s=s.fuse(rippe(-20.5,2.5,[(8,-22),(10,-22),(39,15),(39,18),(8,18)]))
    for a in (-raster/2,raster/2):
        for b in (-raster/2,raster/2):
            s=bohren(s,a,b,4.6)
    s=zloch(s,x,y,10.4)
    for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]:
        s=zloch(s,x+dx*lk/2,y+dy*lk/2,3.5)
    s=zloch(s,u,v,5.6)
    return s.removeSplitter()

def motor(h):
    # Flansch kopfüber drucken. Der Anschluss kann zu einer der beiden offenen Seiten zeigen.
    top=h+1
    s=box(-22,-40,top,44,80,6,3,'Z')
    for sign in (-1,1):
        p=box(-22,22 if sign==1 else -40,0,44,18,top,3,'Z')
        s=s.fuse(p)
        for x in (-14,14):
            s=zloch(s,x,sign*31,5.6)
            s=zloch(s,(15.5 if x>0 else -15.5),sign*15.5,3.6)
    return zloch(s,0,0,25).removeSplitter()

def motorlehre():
    return zloch_basis(2)
def zloch_basis(h):
    s=box(-22,-40,0,44,80,h,3,'Z')
    for sign in (-1,1):
        for x in (-14,14):
            s=zloch(s,x,sign*31,5.6)
            s=zloch(s,(15.5 if x>0 else -15.5),sign*15.5,3.6)
    return zloch(s,0,0,22.6)
def flange(lk=16):
    s=scheibe(29,10.4,2)
    for x,y in [(1,0),(-1,0),(0,1),(0,-1)]:s=zloch(s,x*lk/2,y*lk/2,3.5)
    return s

def lage(s,ort,axis=None,w=0):
    a=s.copy()
    if axis:a.rotate(V(),axis,w)
    a.translate(V(*ort))
    return a
def export(name,s,seite_unten='-z'):
    assert s.isValid() and len(s.Solids)==1 and s.Volume>0,(name,s.Volume,len(s.Solids))
    a=s.copy()
    axis,angle={'-z':(X,0),'+z':(X,180),'-y':(X,90),'+y':(X,-90),
                '-x':(Y,-90),'+x':(Y,90)}[seite_unten]
    if angle:a.rotate(V(),axis,angle)
    b=a.optimalBoundingBox()
    a.translate(V(-b.XMin,-b.YMin,-b.ZMin))
    mesh=MeshPart.meshFromShape(Shape=a,LinearDeflection=.02,AngularDeflection=.12,Relative=False)
    assert mesh.isSolid() and abs(mesh.Volume/s.Volume-1)<.002, (name,mesh.isSolid(),mesh.Volume,s.Volume)
    datei=STL/(name+'.stl')
    datei.parent.mkdir(parents=True,exist_ok=True)
    mesh.write(str(datei))
    step=D/'Einzelteile'/(name+'.step')
    step.parent.mkdir(parents=True,exist_ok=True)
    a.exportStep(str(step))
    check=Part.read(str(step))
    assert check.isValid() and len(check.Solids)==1 and abs(check.Volume/a.Volume-1)<1e-5
    print(name,round(s.Volume/1000,2),'cm³',flush=True)

def zteile():
    export('0_Abgleich/NEMA17_31',motorlehre())
    export('0_Abgleich/T8_LK16',flange())
    for h in (34,40):export('Z/Motor_42x'+str(h),motor(h),'+z')
    export('Z/Abstand_15',scheibe(20,5.6,15))
    for r in (26,27):
        export("Z/Vorne_lang_"+str(r),seite(schuh(True,r,extra=10),-1),"+z")
        v=schuh(True,r)
        l=schuh(False,r)
        for n,s in [('Vorne_rechts',seite(v,-1)),('Links',l.mirror(V(),Y)),('Rechts',lage(l,(0,0,0),Z,180))]:
            export('Z/'+n+'_'+str(r),s,'+z')
    # Die Auflagen werden separat montiert. Diese Positionen beziehen sich auf die Wagenmitte.
    # Vorgeschlagene T8-Mutter mit Hals nach unten und Freibohrung für die Spindel.

# Kopf 06. Unabhängige Maßketten für Wagen, Förderer, Lüfter und Sonde.
def xloch(s,y,z,d):
    b=s.BoundBox
    return s.cut(Part.makeCylinder(d/2,b.XLength+2,V(b.XMin-1,y,z),X))
def platte(r):
    # 7 mm vor dem X-Wagen, 4 mm Eddy-Unterlage, Tor lässt das Flachband frei.
    g=box(-40,35,13,80,7,68,4)
    for x,z,b,h in [(-27,55,54,32),(-6,18,12,32),(20,18,14,30)]:
        g=g.cut(box(x,34,z,b,9,h,4))
    pad=box(-34.5,31,18,19,4,15,2)
    for x in (-30.25,-19.75):
        pad=bohren(pad,x,25.39,3.5)
        g=g.cut(Part.makeCylinder(2.05,5,V(x,35,25.39),Y))
    pad=bohren(pad,-r/2,35-r/2,9.4)
    for a in (-1,1):
        for b in (-1,1):g=bohren(g,a*r/2,35+b*r/2,4.6)
        for z in (54.5,74):g=bohren(g,a*35,z,3.5)
    return g,pad
def bruecke(b=15,c=25.5):
    # Das obere Buchsenpaar ist die Referenz. Nur die untere Achse wurde geschätzt.
    f=74-c
    s=box(-41,16,38,82,6,43,4)
    s=s.cut(box(-20,15,f+4,40,8,c-8,2))
    s=s.cut(box(-21,15,74+4,42,8,10,2))
    for sign in (-1,1):
        for z in (54.5,74):s=bohren(s,sign*35,z,3.5)
        s=bohren(s,sign*b/2,74,3.5)
        s=bohren(s,sign*14,48.2,7.8)
    return bohren(s,0,f,3.5)
def steg():
    s=box(30.5,22,38,9.5,13,43,2)
    for z in (54.5,74):s=bohren(s,35,z,3.5)
    return s
def fluegel(pitch=32):
    # Von außen eingeschraubte Gebläse, darunter zwei Füße für den Kanal.
    s=box(26,-33,16,4,46,40,2,'X')
    s=s.fuse(box(26,11,38,15,5,43,1.8))
    # Rückenrippe auf der Innenseite des hinteren Befestigungsohrs
    s=s.fuse(box(26,6,50,4,10,31,1.3,'X'))
    for y in (-20,5):
        s=s.fuse(box(26,y,6,4,9 if y<0 else 7,13,1.2,'X'))
    for y in (-15.5,8.5):s=xloch(s,y,11.5,4.1)
    for z in (54.5,74):s=bohren(s,35,z,3.5)
    for a in (-1,1):
        for b in (-1,1):
            s=xloch(s,-13+a*pitch/2,36+b*pitch/2,4.1)
    # Versenkte Linsenköpfe zum Frontmodul, vor den Gebläsen montieren.
    for z in (21,39):
        s=xloch(s,-21,z,3.5)
        s=s.cut(Part.makeCylinder(3.35,2.35,V(30,-21,z),-X))
    s=s.cut(box(25,-15,25,6,17,20,3,'X'))
    return s.removeSplitter()
def duct(t=15):
    # Außenfläche auf dem Druckbett. Der Kanal bleibt an Ein- und Austritt offen.
    a=30+t
    q=[(15,1.8),(a-5,3.3),(a,7.3),(a,16),(30,16),(30,11.5),(15,8)]
    innen=[(14,3.4),(a-5.6,4.9),(a-1.6,8.1),(a-1.6,17),(31.6,17),(31.6,10.2),(14,6.45)]
    def bahn(p,y,dy):
        pts=[V(x,y,z) for x,z in p]
        return Part.Face(Part.makePolygon(pts+pts[:1])).extrude(Y*dy)
    s=bahn(q,-11,16).cut(bahn(innen,-9.4,12.8))
    for y,w in [(-20,9),(5,7)]:
        s=s.fuse(box(30,y,7.5,t,w,8.5))
    for y in (-15.5,8.5):s=xloch(s,y,11.5,3.5)
    return s.removeSplitter()
def front():
    def kanal(innen):
        wires=[]
        for y,z0,plus in [(-27,14,2.2),(-11,30,2.2),(-5.5,30,1.8)]:
            x=16-1.8*innen
            unten,oben=z0+plus*innen,44-1.8*innen
            pts=[V(i,y,j) for i,j in [(-x,unten),(x,unten),(x,oben),(-x,oben)]]
            wires.append(Part.makePolygon(pts+pts[:1]))
        return Part.makeLoft(wires,True,True)
    p=bohren(box(-26,-31,13,52,4,31.5,3),0,29,26)
    for sign in (-1,1):
        f=box(18,-27,16,8,12,28,1,'X')
        for z in (21,39):f=xloch(f,-21,z,4.1)
        p=p.fuse(seite(f,sign))
        for z in (17,41):p=bohren(p,sign*12,z,3.55)
    return p.fuse(kanal(0).cut(kanal(1))).removeSplitter()
def gitter():
    s=bohren(box(-15,-43.4,14,30,2.4,30,3),0,29,13.4*2)
    for x in (-12,12):
        for z in (17,41):s=bohren(s,x,z,2.8)
    for winkel in (45,-45):
        steg=box(-.75,-43.4,-14,1.5,2.4,28)
        steg.rotate(V(),Y,winkel)
        steg.translate(V(0,0,29))
        s=s.fuse(steg)
    for r in (5,9.4):
        s=s.fuse(bohren(Part.makeCylinder(r,2.4,V(0,-43.4,29),Y),0,29,2*r-2.6))
    return s.removeSplitter()
def rasterlehre(p):
    s=box(-20,-20,0,40,40,2,2,'Z')
    for a in (-1,1):
        for b in (-1,1):s=zloch(s,a*p/2,b*p/2,3.4)
    s=zloch(s,0,0,31)
    for x in ([-3,3] if p==33 else [0]):s=zloch(s,x,-20,3)
    return s
def einsatz():
    s=box(0,0,0,63,14,6,2,'Z')
    for i,d in enumerate((3.45,3.55,3.65,4.0,4.1,4.2)):
        s=zloch(s,6+10*i+(1 if i>2 else 0),7,d)
    return zloch(s,0,7,3)
def kopfteile():
    for pitch in (32,33):
        export('0_Abgleich/Luefter_'+str(pitch),rasterlehre(pitch))
        f=fluegel(pitch)
        export('Kopf/Seite_R_'+str(pitch),f,'-x')
        export('Kopf/Seite_L_'+str(pitch),seite(f,-1),'+x')
    for r in (26,27):
        g,pad=platte(r)
        export('Kopf/Wagen_'+str(r),g,'+y')
        export('Kopf/Eddy_'+str(r),pad,'-y')
    for t in (10,15):
        s=duct(t)
        export('Kopf/Kanal_R_'+str(t),s,'+x')
        export('Kopf/Kanal_L_'+str(t),seite(s,-1),'-x')
    export('Kopf/Steg',steg(),'-y')
    export('Kopf/Traeger_B15_C25-5',bruecke(),'-y')
    export('Kopf/Traeger_B15_C26',bruecke(15,26),'-y')
    export('Kopf/Frontkanal',front(),'-y')
    export('Kopf/Schutzgitter',gitter(),'-y')
    export('0_Abgleich/Einsatz',einsatz())
if __name__=='__main__':
    zteile()
    kopfteile()
