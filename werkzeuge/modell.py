"""Erzeugt zwei native FreeCAD-Modelle aus denselben Parametern, ohne Add-ons."""
import FreeCAD as App
import FreeCADGui as Gui
import Part
import Spreadsheet
import os
import re
import sys
import tomllib
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'cad'
PARAMS = tomllib.loads((ROOT / 'daten/modell.toml').read_text())
HALTER = tomllib.loads((ROOT / 'daten/bestand.toml').read_text())['alte_spindelhalter']
V = App.Vector
X, Y, Z = V(1,0,0), V(0,1,0), V(0,0,1)
COLORS = dict(dunkel='243540', schwarz='141F29', petrol='315965', stahl='B3C3CA',
              block='425865', kappe='00A887', licht='FBE5AC', kupfer='E97B35',
              gelenk='FFB650', platte='8DB8C6', zpunkt='2CB8A3', sockel='344653', sonde='B33860', bronze='CF9654', adapter='5786A5')


def farbe(name):
    return tuple(int(COLORS[name][i:i+2],16)/255 for i in (0,2,4))


def expr(s):
    """Präfix für Tabellen-Aliase. Jeder Parameter ist eine Länge in mm."""
    return re.sub(r'\b[A-Z][A-Za-z]+\b',
                  lambda m: 'Masse.'+m[0] if m[0] in PARAMS or m[0]=='UntenY' else m[0], s)


def setzen(obj, prop, wert):
    if isinstance(wert, str):
        obj.setExpression(prop, expr(wert))
    else:
        setattr(obj, prop, wert)


def ort(obj, xyz):
    for axis, val in zip('xyz', xyz):
        if isinstance(val, str):
            obj.setExpression('Placement.Base.'+axis, expr(val))
        else:
            p = obj.Placement
            b = p.Base
            setattr(b,axis,float(val))
            p.Base = b
            obj.Placement = p


def gruppe(name, label):
    g = doc.addObject('App::DocumentObjectGroup',name)
    g.Label = label
    return g


def objekt(g,typ,name,label,col):
    obj = doc.addObject(typ,name)
    g.addObject(obj)
    obj.Label = label
    obj.ViewObject.ShapeColor = farbe(col)
    obj.ViewObject.LineColor = farbe('schwarz')
    obj.ViewObject.LineWidth = 0.8
    obj.ViewObject.DisplayMode = 'Flat Lines'
    parts.append((obj,col))
    return obj


def box(g,label,pos,size,col):
    obj = objekt(g,'Part::Box','Koerper',label,col)
    for k,v in zip(('Length','Width','Height'),size):
        setzen(obj,k,v)
    ort(obj,pos)
    return obj


def form(g,label,shape,pos,col,rot=None):
    obj = objekt(g,'Part::Feature','Form',label,col)
    obj.Shape = shape
    if rot:
        obj.Placement = App.Placement(V(),rot)
    ort(obj,pos)
    return obj


def profil(g,label,pos,axis,w,h,length,col):
    # Vereinfachter Nutquerschnitt. Außenmaße und Nutlage sind Annahmen.
    u,v = {'x':(Y,Z), 'y':(X,Z), 'z':(X,Y)}[axis]
    richtung = {'x':X, 'y':Y, 'z':Z}[axis]
    def pt(x,y): return u*x+v*y
    def rand(a,b):
        schritte = int(round(2*a/20))
        pts = [(-a,-b)]
        for i in range(schritte):
            m=-a+10+20*i
            pts.extend([(m-3,-b),(m-3,-b+2),(m-5,-b+2),(m-5,-b+4),
                        (m+5,-b+4),(m+5,-b+2),(m+3,-b+2),(m+3,-b)])
        return pts
    a,b=w/2,h/2
    punkte = (rand(a,b) + [(-j,i) for i,j in rand(b,a)] +
              [(-i,-j) for i,j in rand(a,b)] + [(j,-i) for i,j in rand(b,a)])
    pts=[pt(i,j) for i,j in punkte]
    section=doc.addObject('Part::Feature','Nutprofil')
    section.Label='Querschnitt • '+label
    section.Shape=Part.makePolygon(pts+[pts[0]])
    section.Visibility=False
    obj=objekt(g,'Part::Extrusion','Profil',label,col)
    obj.Base=section
    obj.DirMode='Custom'
    obj.Dir=richtung
    obj.Solid=True
    setzen(obj,'LengthFwd',length)
    ort(obj,pos)
    section.Visibility=False
    return obj


def wagen(g,label,pos,richtung,normale):
    # Lokales X quer zur Schiene, Y in Laufrichtung, Z normal zur Montagefläche.
    # Wagen als Hüllkörper mit 26er Lochbild, umlaufenden Kappen und freier Schienennut.
    rot=App.Rotation(richtung.cross(normale),richtung,normale,'ZXY')
    def rumpf(start,laenge):
        s=Part.makeBox(34,laenge,23,V(-17,start,5))
        s=s.cut(Part.makeBox(15.6,laenge+2,11.1,V(-7.8,start-1,4.5)))
        return s
    block=rumpf(-23,46)
    for a in [-13,13]:
        for b in [-13,13]:
            block=block.cut(Part.makeCylinder(2,6,V(a,b,23)))
    form(g,label+' • Lochbild als Referenz',block,pos,'block',rot)
    kappe=6 if richtung==Z else 7.7  # Ein Z-Wagen mit 58 mm Gesamtlänge gemessen
    for n,start in [('A',-23-kappe),('B',23)]:
        form(g,label+' • Kappe '+n,rumpf(start,kappe),pos,'kappe',rot)


def tabelle(studie):
    t=doc.addObject('Spreadsheet::Sheet','Masse')
    t.Label='00  Maße und Annahmen'
    for k,w in zip('ABC',[158,112,440]): t.setColumnWidth(k,w)
    for k,s in zip('ABC',['Parameter','Wert','Bezug / Herkunft']): t.set(k+'1',s)
    t.setBackground('A1:C1',(0.13,0.27,0.32))
    t.setForeground('A1:C1',(1.,1.,1.))
    t.setStyle('A1:C1','bold','add')
    for num,(name,(n,beschr,quelle)) in enumerate(PARAMS.items(),2):
        if name=='Rohr' and not studie: break
        t.set('A'+str(num),name)
        cell='B'+str(num)
        t.set(cell,'='+n if isinstance(n,str) else f'={n} mm')
        t.setAlias(cell,name)
        t.set('C'+str(num),beschr+'  ·  '+quelle)
        t.setBackground(cell,(0.7,0.85,0.97) if isinstance(n,str) else (0.8,0.94,0.91) if quelle.startswith('Erbauer') else (1.,0.92,0.74))
    if studie:
        num=len(PARAMS)+2
        t.set(f'A{num}','UntenY')
        t.set(f'B{num}','=ObenY - sqrt(Stab ^ 2 - (ObenZ - UntenZ) ^ 2)')
        t.setAlias(f'B{num}','UntenY')
        t.set(f'C{num}','Errechnete untere Position ab Vorderkante. Beide Aufnahmen gleich weit außen.')
        t.setBackground(f'B{num}',(0.7,0.85,0.97))
    doc.recompute()
    return t


def aufbau(studie, oben='Breite'):
    # Nur die seitlichen Y-Profile samt Anbauteilen und der LED-Querträger
    # folgen der oberen Breite. Frontportal, Gehäuse und Z bleiben unabhängig.
    basis=gruppe('Basis','01  Originalgehäuse • vereinfacht')
    zbau=gruppe('Stander','02  Ständer und vorderer Bügel')
    achsen=gruppe('ZFuehrung','03  Drei Z-Führungen')
    ybau=gruppe('Rahmen','04  Y-Träger und hintere LED-Leiste')
    xbau=gruppe('Bruecken','05  X-Brücke • provisorische Lage')
    box(basis,'Gehäusehülle',('-Breite/2',0,'-Sockel'),('Breite','Tiefe','Sockel'),'sockel')
    for x in ('-Breite/2+36 mm','Breite/2-36 mm'):
        for y in (36,'Tiefe-36 mm'):
            obj=objekt(basis,'Part::Cylinder','Fuss','Standfuß','schwarz')
            obj.Radius=21
            obj.Height=16
            ort(obj,(x,y,'-Sockel-16 mm'))
    for side,sgn in [('links','-'),('rechts','')]:
        x=sgn+'(Breite/2-20 mm)'
        profil(zbau,'Hohe Säule '+side,(x,10,0),'z',40,20,'Portal-20 mm','schwarz')
        zx=sgn+'((LichteWeite+34 mm)/2)'
        profil(zbau,'Originalsäule '+side,(zx,'Saeule',0),'z',40,20,'Traeger','petrol')
        box(achsen,'Z-Schiene '+side,(zx+'-7.5 mm','Saeule-25 mm',0),(15,15,'LaengeZ'),'stahl')
        z = 'BettZ-Hubversatz' if studie else ('WagenLinks' if sgn else 'WagenRechts')
        wagen(achsen,'Z '+side,(zx,'Saeule-10 mm',z),Z,-Y)
        x=sgn+f'({oben}/2-20 mm)'
        profil(ybau,'Seitenprofil '+side,(x,20,'Traeger+10 mm'),'y',40,20,'LaengeY','petrol')
        box(ybau,'Y-Schiene '+side,(x+'-7.5 mm',20,'Traeger+20 mm'),(15,'LaengeY',15),'stahl')
        wagen(ybau,'Y '+side,(x,'Bruecke','Traeger+20 mm'),Y,Z)
        # Das ehemalige Spindellager sitzt an der Stirnseite. Bohrungsachse parallel zu Y
        # und 2 mm Blech sind Annahmen aus Foto 9. Die kleine Außenlasche zeigt nach vorne.
        b,h,t,c=[HALTER[k] for k in ('breite_mm','hoehe_mm','tiefe_nach_vorne_mm','mitte_ab_unterkante_mm')]
        kontur=[(-b/2,0),(b/2,0),(b/2,h),(b/2-12,h),(b/2-14,h-10),
                (-b/2+4,h-10),(-b/2,h-15)]
        pts=[V(-u if sgn else u,0,v) for u,v in kontur]
        winkel=Part.Face(Part.makePolygon(pts+[pts[0]])).extrude(Y*2)
        winkel=winkel.fuse(Part.makeBox(2,t-2,h,V(-b/2-2 if sgn else b/2,2-t,0)))
        winkel=winkel.fuse(Part.makeBox(2,2,h,V(-b/2-2 if sgn else b/2,0,0))).removeSplitter()
        winkel=winkel.cut(Part.makeCylinder(5,6,V(0,-2,c),Y))
        form(ybau,'Altes Spindellager '+side+' • 62 × 40 × 20',winkel,
             (x,'LaengeY+20 mm','Traeger'),'schwarz')
        lager=Part.makeCylinder(8,4,V(0,0,c),Y).cut(Part.makeCylinder(5,6,V(0,-1,c),Y))
        form(ybau,'Lagerring '+side+' • Ø schematisch',lager,(x,'LaengeY+22 mm','Traeger'),'stahl')
    profil(zbau,'Querprofil vorne oben',('-Breite/2',10,'Portal-10 mm'),'x',40,20,'Breite','schwarz')
    # Rechter Frontpfosten, Rückseite bei Y=20. Der Wagen zeigt zur LED (+Y).
    box(achsen,'Z-Schiene vorne rechts',('Breite/2-27.5 mm',20,0),(15,15,'LaengeZ'),'stahl')
    wagen(achsen,'Z vorne rechts',('Breite/2-20 mm',20,'BettZ-Hubversatz' if studie else 'WagenVorn'),Z,Y)
    profil(ybau,'Hintere Querstrebe',(f'-{oben}/2+40 mm','LaengeY+10 mm','Traeger+10 mm'),
           'x',20,20,f'{oben}-80 mm','petrol')
    box(ybau,'LED-Leiste hinten',(f'-{oben}/2+42 mm','LaengeY+7 mm','Traeger-2 mm'),
        (f'{oben}-84 mm',6,2),'licht')
    profil(xbau,'Bewegliches X-Profil',('-Breite/2','Bruecke','Traeger+58 mm'),
           'x',20,20,'Breite','schwarz')
    box(xbau,'X-Schiene',('-LaengeX/2','Bruecke-25 mm','Traeger+50.5 mm'),
        ('LaengeX',15,15),'stahl')
    wagen(xbau,'X • HGH15CA',('Schlitten','Bruecke-10 mm','Traeger+58 mm'),X,-Y)
    if studie:
        bett=gruppe('Bett','06  Bettfläche • Heizplatte vereinfacht')
        box(bett,'Bett • Hüllfläche ohne Halter',('-BettBreite/2','BettY-BettTiefe/2','BettZ-8 mm'),
            ('BettBreite','BettTiefe',8),'platte')
        st=gruppe('Streben','07  Streben • geometrische Studie')
        for side,sgn in [('links','-'),('rechts','')]:
            x=sgn+'(Breite/2 + Versatz)'
            # Das Rohr bleibt symmetrisch zwischen den Augen. Endgeometrie nur symbolisch.
            for name,lab,radius,col,h,rand in [
                    ('Strebe','Rohr ',8,'kupfer','Rohr','(Stab-Rohr)/2'),
                    ('Ende','Augenschraube unten ',2.5,'stahl','(Stab-Rohr)/2-5 mm','5 mm'),
                    ('Ende','Augenschraube oben ',2.5,'stahl','(Stab-Rohr)/2-5 mm','(Stab+Rohr)/2')]:
                r=objekt(st,'Part::Cylinder',name,lab+side,col)
                r.Radius=radius
                r.setExpression('Height',expr(h))
                r.Placement=App.Placement(V(),App.Rotation(-X,30))
                r.setExpression('Placement.Rotation.Angle',expr('acos((ObenZ-UntenZ)/Stab)'))
                ort(r,(x,'UntenY + (ObenY-UntenY)*('+rand+')/Stab',
                        'UntenZ + (ObenZ-UntenZ)*('+rand+')/Stab'))
            for lab,yy,zz in [('oben','ObenY','ObenZ'),('unten','UntenY','UntenZ')]:
                ring=Part.makeCylinder(5,6,V(-3,0,0),X).cut(Part.makeCylinder(2.65,8,V(-4,0,0),X))
                form(st,'Auge '+side+' '+lab,ring,(x,yy,zz),'gelenk')
                pin=objekt(st,'Part::Cylinder','Abstand','Bezugsachse • kein fertiger Bolzen','gelenk')
                pin.Radius=2.5
                # Die Achsen der beiden Augen fluchten auch bei breiterem Oberrahmen.
                aussen=oben if lab=='oben' else 'Breite'
                pin.setExpression('Height',expr(f'Versatz + 5 mm + (Breite-{aussen})/2'))
                pin.Placement=App.Placement(V(),App.Rotation(Y,-90 if sgn else 90))
                ort(pin,(sgn+aussen+'/2',yy,zz))
            # Die Wange verdeutlicht die Absenkung vom Knoten. Bohrbild und Festigkeit offen.
            # Schematische Wange mit freier Bohrung. Die Verbindung zum Profil fehlt.
            wange=Part.makeBox(6,30,68,V(-3,-15,-8)).cut(Part.makeCylinder(2.7,8,V(-4,0,0),X))
            form(st,'Obere Wange • Platzbedarf '+side,wange,
                 (sgn+f'({oben}/2+3 mm)','ObenY','ObenZ'),'adapter')
        antriebe()
        druckkopf()
        betttraeger()


def antriebe():
    g=gruppe('Hub','08  Z-Antrieb • Bauraum auf dem Deckel')
    for n,x,y in [('links','-SeitlichX','SeitlichY'),('rechts','SeitlichX','SeitlichY'),
                  ('vorne rechts','VorneX','VorneY')]:
        box(g,'42-34 • Einbauraum '+n,(x+'-21 mm',y+'-21 mm',0),(42,42,34),'schwarz')
        kupplung=Part.makeCylinder(9.5,25).cut(Part.makeCylinder(4.1,27,V(0,0,-1)))
        form(g,'Kupplung • Platzbedarf '+n,kupplung,(x,y,34),'block')
        obj=objekt(g,'Part::Cylinder','Hubstab','T8 • '+n,'stahl')
        obj.Radius=4
        setzen(obj,'Height','Spindel')
        ort(obj,(x,y,'SpindelZ'))
        nut=Part.makeCylinder(6,16).fuse(Part.makeCylinder(11,4,V(0,0,12)))
        nut=nut.cut(Part.makeCylinder(4.1,18,V(0,0,-1)))
        form(g,'Mutter • Platzhalter '+n,nut,(x,y,'BettZ-Hubversatz-8 mm'),'bronze')


def druckkopf():
    g=gruppe('Kopf','09  Neptune 4 Max • Bauraum, kein OEM-Bohrbild')
    # Rückseitige Anlage am X-Wagen, stilisierte Baugruppe. Maße nur zur Erprobung des Konzepts.
    box(g,'Grundplatte • Riemenklemmen offen',('Schlitten-37 mm','Bruecke-43 mm','Traeger+21 mm'),
        (74,5,74),'adapter')
    duese='Traeger+58 mm-Duesenlage'
    box(g,'Wechselplatte • Anschluss zu vermessen',('Schlitten-41 mm','Bruecke-48 mm',duese+'+21 mm'),
        (82,5,88),'block')
    box(g,'Originalkopf • angenommene Hülle',('Schlitten-40 mm','Bruecke-105 mm',duese+'+17 mm'),
        (80,57,90),'dunkel')
    ring=Part.makeCylinder(23,5,V(),-Y).cut(Part.makeCylinder(18,7,V(0,1,0),-Y))
    form(g,'Lüfter • Symbol',ring,('Schlitten','Bruecke-105 mm',duese+'+58 mm'),'block')
    form(g,'Düse • Bezugsort',Part.makeCone(0.7,5,9),
        ('Schlitten','Bruecke-75 mm',duese),'bronze')
    box(g,'Heizblock • Symbol',('Schlitten-9 mm','Bruecke-83 mm',duese+'+9 mm'),(18,16,8),'stahl')
    modul=Part.makeBox(18.1,18.3,33.78,V(-9.05,-9.15,0))
    for bx in (-5.25,5.25):
        modul=modul.cut(Part.makeCylinder(1.6,21,V(bx,-10,22.88),Y))
    form(g,'Eddy Coil • BTT-Referenzhülle, Ausi prüfen',modul,
         ('Schlitten+EddyX','Bruecke-33.85 mm',duese+'+EddyZ'),'sonde')


def betttraeger():
    g=gruppe('Tragwerk','10  Variante 2020 • vier ungekürzte 400er')
    for s,k in [('links','-'),('rechts','')]:
        profil(g,'Längsträger '+s,(k+'190 mm','BettY-200 mm','BettZ-35 mm'),'y',20,20,400,'petrol')
    for s,k in [('vorne','-'),('hinten','+')]:
        profil(g,'Querträger '+s,(-200,'BettY'+k+'210 mm','BettZ-35 mm'),'x',20,20,400,'petrol')
    for x in [-180,180]:
        for y in ['BettY-210 mm','BettY+210 mm']:
            form(g,'Distanzstück • Lage offen',Part.makeCylinder(5,17),(x,y,'BettZ-25 mm'),'block')
    g=gruppe('Konsolen','11  Auflagen • feste Beispielkonturen ohne Bohrbild')
    # Projektionsflächen in der Ausgangslage. Parametrischer Ursprung an der jeweiligen Mutter.
    # Bei anderer X/Y-Lage der Stützen oder des Bettes die Auflagepunkte neu festlegen.
    for n,x,y,sign in [('links','-SeitlichX','SeitlichY',-1),('rechts','SeitlichX','SeitlichY',1),
                       ('vorne rechts','VorneX','VorneY',1)]:
        front=n.startswith('vorne')
        if front:
            kontur=[(-25,1),(-14,-14),(13,-14),(39,18),(78,18),(78,35),(35,35),(-2,55),(-25,55)]
            anlage=Part.makeBox(32,6,40,V(46,18,-28))
            px,py=-12,45
        else:
            kontur=[(-14,-13),(13,-13),(16,23),(-16,23),(-28,23),(-38,40),(-59,40),(-59,20),(-26,5)]
            anlage=Part.makeBox(32,6,40,V(-16,23,-28))
            px,py=-48*sign,30
        pts=[V(sign*xx,yy,0) for xx,yy in kontur]
        arm=Part.Face(Part.makePolygon(pts+[pts[0]])).extrude(Z*8)
        arm=arm.cut(Part.makeCylinder(5,10,V(0,0,-1))).fuse(anlage).removeSplitter()
        form(g,'Konsole '+n+' • Hülle',arm,(x,y,'BettZ-Hubversatz+8 mm'),'adapter')
        o=objekt(g,'Part::Cylinder','Gelenkort','Auflage '+n+' • Gelenkort','gelenk')
        o.Radius=8
        setzen(o,'Height','Hubversatz-61 mm')
        ort(o,(x+f' + ({px} mm)',y+f' + ({py} mm)','BettZ-Hubversatz+16 mm'))


def pruefen(d,studie):
    d.recompute()
    for o in d.Objects:
        if 'Invalid' in o.State or 'Error' in o.State:
            raise RuntimeError(f'{o.Label} {o.State} {o.getStatusString()}')
        if hasattr(o,'Shape') and o.Visibility:
            if o.Shape.isNull() or not o.Shape.isValid() or o.Shape.Volume<=0:
                raise RuntimeError('Ungültiger Körper '+o.Label)
    m=d.Masse
    def teil(name):
        return next(o.Shape.BoundBox for o in d.Objects if o.Label.startswith(name+' • Lochbild'))
    l,r,f=[teil(name) for name in ('Z links','Z rechts','Z vorne rechts')]
    assert abs(r.XMin-l.XMax-m.LichteWeite.Value)<1e-5
    assert abs(r.YMin-f.YMax-m.LichteTiefe.Value)<1e-5
    pf=next(o.Shape.BoundBox for o in d.Objects if o.Label=='Hohe Säule rechts')
    sch=next(o.Shape.BoundBox for o in d.Objects if o.Label=='Z-Schiene vorne rechts')
    assert abs(pf.YMax-sch.YMin)<1e-5 and abs(pf.Center.x-f.Center.x)<1e-5
    assert abs(f.YMax-pf.YMax-28)<1e-5 and f.XLength==34
    if studie:
        assert abs(r.ZLength-46)<1e-5
        assert abs(next(o.Shape.BoundBox for o in d.Objects if o.Label=='Z links • Kappe B').ZMax-
                   next(o.Shape.BoundBox for o in d.Objects if o.Label=='Z links • Kappe A').ZMin-58)<1e-5
        dy=m.ObenY.Value-m.UntenY.Value
        dz=m.ObenZ.Value-m.UntenZ.Value
        assert 0<m.UntenY.Value<m.Tiefe.Value
        assert abs(dy**2+dz**2-m.Stab.Value**2)<1e-4
        assert m.Stab.Value>m.Rohr.Value+10 and m.Traeger.Value>m.SpindelZ.Value+m.Spindel.Value
        for obj in [o for o in d.Objects if o.Name.startswith('Strebe') and hasattr(o,'Height')]:
            tip=obj.Placement.multVec(V(0,0,(m.Stab.Value+m.Rohr.Value)/2))
            assert abs(tip.y-m.ObenY.Value)<1e-5 and abs(tip.z-m.ObenZ.Value)<1e-5, tip
        bett=next(o.Shape for o in d.Objects if o.Label.startswith('Bett • Hüllfläche'))
        stangen=[o.Shape for o in d.Objects if o.Name.startswith('Hubstab')]
        assert len(stangen)==3
        for stab in stangen:
            assert stab.distToShape(bett)[0]>0.01
        for o in d.Objects:
            if o.Label.startswith(('Originalsäule ','Z-Schiene ','Z links •','Z rechts •','Z vorne rechts •','Mutter •')):
                assert bett.distToShape(o.Shape)[0]>0.01, o.Label
        print('Abstände Bett–T8 in mm', [round(stab.distToShape(bett)[0],2) for stab in stangen],flush=True)
        print('Untere Aufnahme ab Vorderkante',m.UntenY,flush=True)


def bauen(studie):
    global doc,parts
    name='02_Strebenstudie' if studie else '01_Fotobestand'
    doc=App.newDocument('Studie' if studie else 'Bestand')
    doc.Label=name+' • teilvermessen'
    parts=[]
    tabelle(studie)
    aufbau(studie)
    pruefen(doc,studie)
    view=Gui.getDocument(doc.Name).activeView()
    if view:
        view.viewAxonometric()
        view.fitAll()
    out=OUT/(name+'.FCStd')
    doc.saveAs(str(out))
    if studie:
        import Import
        Import.export([o for o,col in parts],str(OUT/'02_Strebenstudie.step'))
    if os.getenv('CAD_VORSCHAU'):
        cache=ROOT/'lokal'/'render'/name
        cache.mkdir(exist_ok=True,parents=True)
        for typ in ['Bruecken','Kopf','Tragwerk','Konsolen','Hub','ZFuehrung']:
            gruppe_obj=doc.getObject(typ)
            if gruppe_obj:
                (cache/(typ+'.txt')).write_text(' '.join(o.Name for o in gruppe_obj.Group))
        for obj,col in parts:
            obj.Shape.exportStl(str(cache/(col+'_'+obj.Name+'.stl')))
    print(out.name,len(parts),'Körper',flush=True)
    App.closeDocument(doc.Name)
    d=App.openDocument(str(out))
    pruefen(d,studie)
    # Änderungen nur in der Testkopie im Speicher, anschließend ohne Speichern schließen.
    d.Masse.set('B2','612 mm')
    if studie: d.Masse.set('B'+str(list(PARAMS).index('Stab')+2),'702 mm')
    pruefen(d,studie)
    assert abs(d.Koerper.Length.Value-612)<0.001
    App.closeDocument(d.Name)


def main():
    try:
        OUT.mkdir(exist_ok=True)
        Gui.showMainWindow()
        App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('SaveThumbnail',False)
        App.ParamGet('User parameter:BaseApp/Preferences/Document').SetInt('CountBackupFiles',0)
        bauen(False)
        bauen(True)
        print('Beide Dokumente nach dem Speichern und nach Parameteränderung geprüft.',flush=True)
    except BaseException:
        traceback.print_exc()
        sys.stderr.flush()
        os._exit(1)
    os._exit(0)
