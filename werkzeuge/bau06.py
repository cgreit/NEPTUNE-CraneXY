"""CraneXY 06, Montage und Geometrieprüfung. Basis 04b, Referenzteile aus 05."""
import FreeCAD as App
import FreeCADGui as Gui
import Part, Import, Spreadsheet
import sys, os, traceback
from itertools import combinations
from werkzeuge import teile06 as t
from werkzeuge.teile06 import ROOT,D,box,seite,lage,V,X,Y,Z,schuh,motor,scheibe
from werkzeuge.kopf05 import aufbauen,farbe,COLORS
from werkzeuge.fahrweg import gruppen,bereich,abstand
from werkzeuge.bauraum import schnitt,koerper
from werkzeuge.z_last import anteile
from werkzeuge.modell import wagen

def kopf(src,r=26,p=32,tiefe=15,c=25.5):
    extr=[]
    for o,col,grp in src:
        n=o.Name
        if n.startswith('Ref') or grp=='Hotend' or n in ('Sensor','Stecker','Hulse0','Hulse1','Hulse2'):
            q=o.Shape
            if n=='Hulse0' and c!=25.5:
                q=t.bohren(Part.makeCylinder(2.4,8.5,V(0,7.5,74-c),Y),0,74-c,3.3)
            extr.append((n,col,grp,q))
        elif n in ('Front','Rotor'):
            extr.append((n,col,grp,lage(o.Shape,(0,-4,0))))
    g,pad=t.platte(r)
    extr.extend([('Grund','adapter','Basis',g),('Pad','alu','Eddy',pad),
                 ('Traeger','alu','Modul',t.bruecke(15,c)),('Frontkanal','luft','Kalt',t.front()),
                 ('Gitter','bronze','Kalt',t.gitter())])
    f=t.fluegel(p)
    geb=box(30,-33,16,tiefe,40,40,3,'X')
    geb=geb.cut(Part.makeCylinder(14,tiefe,V(31,-13,36),X))
    geb=geb.cut(box(31.6,-9.4,15,tiefe-3.2,12.8,14))
    for a in (-1,1):
        for b in (-1,1):geb=t.xloch(geb,-13+a*p/2,36+b*p/2,3.5)
    for sg,g in [(-1,'Links'),(1,'Rechts')]:
        for name,col,shape in [('Fluegel','adapter',f),('Geblaese','dunkel',geb),('Kanal','luft',t.duct(tiefe)),
                              ('Steg','stahl',t.steg()),('Rad','grau',lage(next(o.Shape for o,_,_ in src if o.Name=='RadRechts'),(tiefe-8,0,0)))]:
            extr.append((name+g,col,g,seite(shape,sg)))
    return extr

def bau_z(r=26,h=34):
    parts=[]
    for i,(name,x,y,cx,cy,px,py) in enumerate([('Links',-238,315,-239,345,-190,376),
              ('Rechts',238,315,239,345,190,376),('Vorne',178,30,240,48,166,75)]):
        def add(n,col,q,beweglich=False):
            parts.append((n+name,col,'bett' if beweglich else 'fest',q))
        fh=i==2
        # Feste Teile ab Deckel. Höhe an der Kupplung nur im Musterstand.
        add('Fuss','adapter',lage(motor(h),(x,y,0),Z,90 if fh else 0))
        add('Motor','dunkel',box(x-21,y-21,1,42,42,h,2,'Z'))
        add('Bund','stahl',Part.makeCylinder(11,2,V(x,y,h+1)))
        add('Welle','stahl',Part.makeCylinder(2.5,13,V(x,y,h+3)))
        add('Klemmung','grau',scheibe(19,8.2,25,x,y,h+4.5))
        add('Spindel','stahl',Part.makeCylinder(4,600,V(x,y,h+17.5)))
        nut=scheibe(22,8.2,4,x,y,14).fuse(scheibe(10,8.2,11,x,y,3))
        for dx,dy in [(8,0),(-8,0),(0,8),(0,-8)]:nut=t.zloch(nut,x+dx,y+dy,3.5)
        add('T8Mutter','bronze',nut,True)
        s=schuh(fh,r)
        s=[lambda q:q.mirror(V(),Y),lambda q:lage(q,(0,0,0),Z,180),lambda q:seite(q,-1)][i](s)
        add('Schuh','luft',lage(s,(cx,cy,0)),True)
        add('Auflage','bronze',scheibe(20,5.6,15,px,py,30),True)
    return parts

def teil(d,g,name,col,q,bewegung=()):
    o=d.addObject('Part::Feature',name)
    o.Shape=Part.makeCompound([q])
    o.Label=name
    assert o.Shape.Placement.isIdentity()
    for a,expr in bewegung:o.setExpression('Placement.Base.'+a,expr)
    o.ViewObject.ShapeColor=farbe(col)
    o.ViewObject.DisplayMode='Shaded'
    o.ViewObject.Deviation=.15
    g.addObject(o)
    return o

def speichern(d,name):
    d.recompute()
    assert not [o for o in d.Objects if 'Invalid' in o.State or 'Error' in o.State]
    v=Gui.getDocument(d.Name).activeView()
    v.viewAxonometric()
    v.fitAll()
    out=D/'CAD'
    out.mkdir(exist_ok=True)
    d.saveAs(str(out/(name+'.FCStd')))
    Import.export(koerper(d),str(out/(name+'.step')))

def montieren(src,k,z):
    d=App.openDocument(str(ROOT/'lokal/420/04_Flaeche_420.FCStd'))
    for g in (d.Kopf,d.Modellkopf,d.Hub,d.Konsolen):
        for o in list(g.Group):d.removeObject(o.Name)
    d.Modellkopf.Anpassung=src.Bestand.Bearbeitung
    d.Kopf.Label='09  CraneXY 06 • Wechselsystem und Kühlung'
    d.Hub.Label='08  Drei Direktantriebe • Bodenanbindung noch offen'
    d.Konsolen.Label='11  Wagenkonsolen • unbelastete Passmuster'
    d.Label='06 • Z vorne rechts nach hinten • Montageprobe'
    colors={o.Name:min(COLORS,key=lambda c:sum((a-b)**2 for a,b in zip(o.ViewObject.ShapeColor,farbe(c)))) for o in koerper(d)}
    for n,col,g,q in k:
        o=teil(d,d.Modellkopf if g=='Bestand' else d.Kopf,'K06'+n,col,q,
               [('x','Masse.Schlitten'),('y','Masse.Bruecke-Masse.Vorbau'),('z','Masse.Nullhoehe')])
        colors[o.Name]=col
    for n,col,g,q in z:
        o=teil(d,d.Konsolen if g=='bett' else d.Hub,'Z06'+n,col,q,
               [('z','Masse.BettZ-Masse.Hubversatz')] if g=='bett' else [])
        colors[o.Name]=col
    for key,value in [('SpindelZ',51.5),('EddyX',-25),('BettZ',330),('Schlitten',0),('Bruecke',365)]:
        cell=d.Masse.getCellFromAlias(key)
        d.Masse.set(cell,'='+str(value)+' mm')
    for key in ('SpindelZ','VorneX','VorneY','SeitlichX','SeitlichY','Saeule','EddyX','EddyZ','LichteTiefe','LichteWeite'):
        d.Masse.set('C'+d.Masse.getCellFromAlias(key)[1:],'06 • Bezugswert. Fest gezeichnete Anschlüsse bei Änderungen neu erzeugen.')
    d.recompute()
    cache=D/'render'
    cache.mkdir(exist_ok=True)
    with (cache/'teile.txt').open('w') as f:
        for i,(o,g) in enumerate(gruppen(d)):
            o.Shape.exportStl(str(cache/(str(i)+'.stl')))
            print(i,colors[o.Name],g,o.Label,file=f)
    speichern(d,'06_Rahmen')
    App.closeDocument(d.Name)
    kopfd=App.newDocument('Kopf06')
    grupp={}
    for n,col,g,q in k:
        if g not in grupp:grupp[g]=kopfd.addObject('App::DocumentObjectGroup',g)
        teil(kopfd,grupp[g],n,col,q)
    ref=grupp['Bestand']
    ref.Label=src.Bestand.Label
    for prop in ['Quelle','Bearbeitung','Lizenz']:
        ref.addProperty('App::PropertyString',prop,'Herkunft')
        setattr(ref,prop,getattr(src.Bestand,prop))
    speichern(kopfd,'06_Kopf')
    App.closeDocument(kopfd.Name)

def paarcheck(teile):
    return [(a,b,round(q.common(s).Volume,3)) for (a,_,_,q),(b,_,_,s) in combinations(teile,2)
            if not (a.startswith('Ref') and b.startswith('Ref')) and schnitt(q,s)]

def main():
    try:
        Gui.showMainWindow()
        App.ParamGet('User parameter:BaseApp/Preferences/Document').SetInt('CountBackupFiles',0)
        src,ref=aufbauen()
        k=kopf(ref)
        z=bau_z()
        print('Interne Kopfkollisionen',paarcheck(k),flush=True)
        montieren(src,k,z)
        App.closeDocument(src.Name)
        print('Fertig',len(k),len(z),flush=True)
    except BaseException:
        traceback.print_exc()
        sys.stderr.flush()
        os._exit(1)
    os._exit(0)
