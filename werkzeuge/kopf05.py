"""Neuer Kopf, Stand 05. Lokaler Bauraumentwurf ohne Fertigungsfreigabe.
12 Festkörper aus Shadow-_-Dancer/OrzOrzOrz, CC BY-NC 4.0, siehe docs/kopf05.md.
+Y nach hinten, Düsenspitze am Ursprung. Konstruktionsmaße in Millimetern.
"""
import FreeCAD as App
import FreeCADGui as Gui
import Part, Import
import sys, os, traceback, math, hashlib, tomllib
from pathlib import Path
from werkzeuge.modell import ROOT, COLORS, farbe

D = ROOT/'lokal'/'05'/'kopf'
Q = ROOT/'lokal'/'420'/'N4Max.step'
P = tomllib.loads((ROOT/'daten/kopf05.toml').read_text())
V = App.Vector
X,Y,Z = V(1,0,0),V(0,1,0),V(0,0,1)
COLORS.update(sonde='D92C65',adapter='218CC0',stahl='95A8B5',bronze='EC9543',
              luft='08A698',rot='AD3445',alu='536D7D',grau='647D8A')

def quader(x,y,z,dx,dy,dz,r=0,achse='Y'):
    s = Part.makeBox(dx,dy,dz,V(x,y,z))
    if r:
        laenge = dict(X=dx,Y=dy,Z=dz)[achse]
        s = s.makeFillet(r,[e for e in s.Edges if getattr(e.BoundBox,achse+'Length')>laenge-.001])
    return s

def bohren(s,x,z,d):
    b = s.BoundBox
    return s.cut(Part.makeCylinder(d/2,b.YLength+2,V(x,b.YMin-1,z),Y))

def seite(q,sign):
    return q if sign>0 else q.mirror(V(),X)

def plattensatz(raster):
    w,k,p = P['wagen'],P['kassette'],P['sonde']
    y,wz = w['anlage_y']-5,w['mitte_z']
    a,t = k['anlage_y'],k['dicke']
    oben = k['c']+k['f']
    # Leichte U-förmige Rückplatte, Wechselträger mit offenem Kabelraum.
    grund = quader(-40,y,13,80,5,68,4)
    grund = grund.cut(quader(-28,y-1,55,56,7,32,5))
    grund = grund.cut(quader(-7,y-1,18,14,7,32,4))
    grund = grund.cut(quader(20,y-1,18,14,7,30,4))
    br = quader(-40,a,38,80,t,43,4)
    br = br.cut(quader(-20,a-1,k['f']+4,40,t+2,k['c']-8,2))
    br = br.cut(quader(-21,a-1,oben+4,42,t+2,10,2))
    for sx in (-1,1):
        for sz in (-1,1):
            grund = bohren(grund,sx*raster/2,wz+sz*raster/2,4.6)
        # Beide oberen M4-Köpfe bleiben bei ausgebautem Modul zugänglich.
        br = bohren(br,sx*raster/2,wz+raster/2,8.4)
        br = bohren(br,sx*k['b']/2,oben,3.5)
        for z in (54.5,74):
            grund = bohren(grund,sx*35,z,3.5)
            br = bohren(br,sx*35,z,2.5)  # Kernlochvorschlag M3 in Metall
    br = bohren(br,0,k['f'],3.5)
    z0 = p['unterkante'] + p['hoehe'] - p['von_oben']
    pad = quader(p['x']-9.5,p['ruecken_y'],18,19,y-p['ruecken_y'],15,2)
    for sx in (-1,1):
        x = p['x']+sx*p['bohrabstand']/2
        pad = bohren(pad,x,z0,3.5)
        grund = bohren(grund,x,z0,2.5)
    pad = bohren(pad,-raster/2,wz-raster/2,9.4)
    steg = quader(30.5,a+t,38,9.5,y-a-t,43,2)
    for z in (54.5,74):
        steg = bohren(steg,35,z,3.5)
    return grund,br,steg,pad

def kanal():
    """Durchgängig offener, nach innen gerichteter Luftweg, Einlass unten am Gebläse."""
    z = P['luft']['unterkante']
    # x, z, Drehung der Querschnittsbreite, Breite, Tiefe, Y-Mitte.
    stationen = [(33,16,0,10,16,-3),(32,11,26,9.5,16,-2),
                 (27,7.7,62,8.5,16,-1),(20,5.8,79,7,15,0),
                 (15,z+3.1,90,6.2,14,0)]
    def loft(wand):
        schnitte = []
        for i,(cx,cz,w,b,h,cy) in enumerate(stationen):
            u = math.radians(w)
            dx,dz = math.cos(u)*(b/2-wand),-math.sin(u)*(b/2-wand)
            punkte = [V(cx+ax*dx,cy+ay*(h/2-wand),cz+ax*dz)
                      for ax,ay in [(-1,-1),(1,-1),(1,1),(-1,1)]]
            schnitte.append(Part.makePolygon(punkte+punkte[:1]))
        return Part.makeLoft(schnitte,True,True)
    return loft(0).cut(loft(P['luft']['wand']))

def rad(c,axis,r,t,n):
    # Schematisches Laufrad, nicht als Druckteil exportieren.
    u,v = (Y,Z) if axis==X else (Z,X)
    hub = Part.makeCylinder(.36*r,t,c,axis)
    for i in range(n):
        alpha = math.tau*i/n
        def pos(rho,theta):
            return c + (u*math.cos(alpha+theta)+v*math.sin(alpha+theta))*(rho*r)
        punkte = [pos(.3,0),pos(.96,.27),pos(.94,.27+math.pi/n),pos(.3,math.pi/n)]
        blatt = Part.Face(Part.makePolygon(punkte+punkte[:1])).extrude(axis*t)
        hub = hub.fuse(blatt)
    return hub.removeSplitter()

def aufbauen():
    assert hashlib.sha256(Q.read_bytes()).hexdigest()=='266fd817a1f092cb59f4251fb73e0ef5992dddac908335e3855a631f49e32271'
    d = App.newDocument('CraneXY05')
    gruppen,teile = {},[]
    def gruppe(name,label):
        g = d.addObject('App::DocumentObjectGroup',name)
        g.Label = label
        gruppen[name] = g
        return g
    def add(g,n,label,q,col):
        assert len(q.Solids)==1 and q.isValid() and q.Volume>0, (n,q.Volume,len(q.Solids))
        o = d.addObject('Part::Feature',n)
        o.Shape,o.Label = q,label
        o.ViewObject.ShapeColor = farbe(col)
        o.ViewObject.Deviation = .12
        o.ViewObject.AngularDeflection = 10
        o.ViewObject.DisplayMode = 'Shaded'
        gruppen[g].addObject(o)
        teile.append((o,col,g))

    gruppe('Basis','01  Wagenplatte und Distanzstege • Raster als Variante')
    gruppe('Modul','02  Wechselträger • Maße am kalten Kopf prüfen')
    g = gruppe('Bestand','03  N4 Max and Plus • Shadow-_-Dancer nach OrzOrzOrz • CC BY-NC 4.0')
    for key,wert in [('Quelle','https://www.printables.com/model/783265-elegoo-neptune-4-maxplus-extruder-and-hotend-assem'),
                     ('Lizenz','https://creativecommons.org/licenses/by-nc/4.0/'),
                     ('Bearbeitung','Auswahl 0,1,4–13 aus v1 und neue Farben. Düse, Kühler, LED und Seriensensor ausgelassen.')]:
        g.addProperty('App::PropertyString',key,'Nachweis')
        setattr(g,key,wert)
    gruppe('Hotend','04  Hotend • Ersatzgeometrie, Typ Micro Swiss offen')
    gruppe('Kalt','05  Kühlkörperlüfter • Maßannahme')
    gruppe('Links','06  Bauteilkühlung links • Entwurf')
    gruppe('Rechts','07  Bauteilkühlung rechts • Entwurf')
    gruppe('Eddy','08  Sonde • BTT-Maßreferenz für Ausi')
    ref = Part.read(str(Q)).Solids
    for i in [0,1]+list(range(4,14)):
        lab,col = {0:('Förderer','block'),1:('Extrudermotor','dunkel'),4:('Flachbandstecker','schwarz'),
                   5:('Kopfplatine','rot')}.get(i,('Buchse','licht'))
        add('Bestand','Ref%02d'%i,'N4M %02d • '%i+lab,Part.makeCompound([ref[i]]),col)
    w,k,p = P['wagen'],P['kassette'],P['sonde']
    raster = w['raster_mm'][0]
    grund,br,steg,pad = plattensatz(raster)
    add('Basis','Grund','Wagenplatte • %.1f mm als Referenz'%raster,grund,'adapter')
    add('Modul','Traeger','Wechselträger • mit Kabelöffnung',br,'alu')
    add('Eddy','Pad','Sondendistanzstück • M4-Freistellung',pad,'alu')
    for i,(x,z) in enumerate([(0,k['f']),(-k['b']/2,k['f']+k['c']),(k['b']/2,k['f']+k['c'])]):
        ring = Part.makeCylinder(2.8,k['anlage_y']-7.5,V(x,7.5,z),Y)
        add('Modul','Hulse'+str(i),'Anlagehülse %d • Länge offen'%(i+1),bohren(ring,x,z,3.5),'bronze')

    # Eigene Platzhalter. Keine Fertigungsmaße für den Heizkreis.
    spitze = Part.makeCone(.45,3.25,3)
    spitze = spitze.fuse(Part.makeCylinder(3.25,2,V(0,0,3)))
    add('Hotend','Spitze','Düsenspitze • Nullbezug',spitze,'bronze')
    add('Hotend','Socke','Heizzone mit Socke • Ø 21 angenommen',Part.makeCylinder(10.5,21,V(0,0,5)),'schwarz')
    add('Hotend','Hals','Heatbreak • Ersatzkontur',Part.makeCylinder(3.5,4,V(0,0,26)),'stahl')
    block = quader(-6,-4,30,12,12,15.5,1,'Z')
    for j in range(7):
        block = block.fuse(quader(-17.75,-5.5,30+j*2.35,35.5,16,1.4,1.5,'Z'))
    add('Hotend','Kuehler','Kühlkörper • Referenzbreite 35,5',block.removeSplitter(),'stahl')
    luefter = quader(-15,-37,14,30,10,30,3)
    for x in (-12,12):
        for z in (17,41): luefter=bohren(luefter,x,z,2.6)
    add('Kalt','Front','Axiallüfter • 30 × 10 angenommen',bohren(luefter,0,29,27),'dunkel')
    add('Kalt','Rotor','Axiallüfter • Laufrad',rad(V(0,-36,29),Y,13.3,7,7),'grau')
    # Umlenkung oberhalb der Heizzone. Auslass liegt vollständig am Kühlkörper.
    def kuehlluft(innen):
        wires = []
        for y,z0,plus in [(-27,14,1.5),(-14,30,1.6),(-5.5,30,1.6)]:
            x = 15-1.5*innen
            unten,oben = z0+plus*innen,44-1.5*innen
            pts = [V(i,y,j) for i,j in [(-x,unten),(x,unten),(x,oben),(-x,oben)]]
            wires.append(Part.makePolygon(pts+pts[:1]))
        return Part.makeLoft(wires,True,True)
    tunnel = kuehlluft(0).cut(kuehlluft(1))
    add('Kalt','Tunnel','Luftführung zum Kühlkörper • ansteigender Luftweg',tunnel,'luft')

    gehaeuse = quader(28,-33,16,10,40,40,3,'X')
    gehaeuse = gehaeuse.cut(Part.makeCylinder(14.5,10,V(29,-13,36),X))
    wand = P['luft']['wand']
    gehaeuse = gehaeuse.cut(quader(28+wand,-11+wand,15,10-2*wand,16-2*wand,14))
    schaufel = rad(V(30,-13,36),X,14,6,11)
    duct = kanal()
    for sg,g in [(-1,'Links'),(1,'Rechts')]:
        def teil(n,label,q,col):
            add(g,n+g,label+' • '+g,seite(q,sg),col)
        add('Basis','Steg'+g,'Distanzsteg '+g,seite(steg,sg),'stahl')
        teil('Arm','Seitenträger • Anschluss offen',quader(28,7,38,10,9,13,1.5),'alu')
        teil('Geblaese','Radialgebläse • 40 × 10 angenommen',gehaeuse,'dunkel')
        teil('Rad','Bauteillüfter • Laufrad',schaufel,'grau')
        teil('Duct','Bauteilluft • offener Kanal',duct,'luft')
        teil('Lasche','Frontlüfterlasche • Anschluss offen',quader(15,-33,36,13,6,8,1.5),'luft')

    x,y,z = p['x'],p['ruecken_y'],p['unterkante']
    b,h = p['breite'],p['hoehe']
    body = quader(x-b/2,y-p['tiefe'],z,b,p['tiefe'],h,1,'Y')
    fuss = quader(x-b/2,y-p['fuss'],z,b,p['fuss'],8,1,'Y')
    body = body.fuse(fuss).removeSplitter()
    for sg in (-1,1):
        body = bohren(body,x+sg*p['bohrabstand']/2,z+h-p['von_oben'],3.15)
    add('Eddy','Sensor','Eddy • Gehäuse nach Maßreferenz',body,'sonde')
    add('Eddy','Stecker','Steckerfreiraum • keine Kabelführung',quader(x-4,y-9,z+h,8,8,16,1),'licht')
    d.recompute()
    Gui.activeDocument().activeView().viewAxonometric()
    Gui.activeDocument().activeView().fitAll()
    return d,teile

def main():
    try:
        Gui.showMainWindow()
        App.ParamGet('User parameter:BaseApp/Preferences/Document').SetInt('CountBackupFiles',0)
        d,teile = aufbauen()
        cache = D/'render'
        cache.mkdir(parents=True,exist_ok=True)
        d.saveAs(str(D/'05_Kopf.FCStd'))
        Import.export([o for o,_,_ in teile],str(D/'05_Kopf.step'))
        for r in P['wagen']['raster_mm']:
            g,b,s,a = plattensatz(r)
            Part.makeCompound([g,b,s,seite(s,-1),a]).exportStep(str(D/('05_Platten_%g_Studie.step'%r)))
        with (cache/'teile.txt').open('w') as f:
            for o,col,g in teile:
                o.Shape.exportStl(str(cache/(o.Name+'.stl')))
                print(o.Name,col,g,o.Label,file=f)
        print('Kopf 05, exportierte Festkörper',len(teile),flush=True)
        from werkzeuge.einbau05 import einbau
        einbau(d,teile)
        App.closeDocument(d.Name)
    except BaseException:
        traceback.print_exc()
        sys.stderr.flush()
        os._exit(1)
    os._exit(0)
