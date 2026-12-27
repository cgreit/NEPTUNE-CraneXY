"""Lokale 420er Variante mit der CC BY-NC 4.0-Referenz von Shadow-_-Dancer und OrzOrzOrz.
Quellen, Änderungen und Prüfgrenzen in docs/flaeche.md. Die Bestandsmodelle bleiben erhalten.
"""
import FreeCAD as App
import FreeCADGui as Gui
import Part, Import
import os, sys, traceback, hashlib, tomllib
from pathlib import Path
from werkzeuge import modell as m

D=m.ROOT/'lokal'/'420'
V=App.Vector
quelle=D/'N4Max.step'
credit='N4 Max and Plus PrintHead v1 • Shadow-_-Dancer nach OrzOrzOrz • CC BY-NC 4.0'
weiten=tomllib.loads((m.ROOT/'daten/bestand.toml').read_text())['rahmen']['lichte_weite_y_profile_mm']
neue={
    'ObenLicht':[min(weiten),'Innenkanten der oberen Y-Profile','Erbauer, 443 bis 444 mm, kleinster Wert'],
    'ObenAussen':['ObenLicht+80 mm','Außenmaß über beide Y-Profile','Annahme, je 40 mm breit'],
    'SpaltBett':['(ObenLicht-BettBreite)/2','Horizontaler Spalt je Seite oben','Bett mittig'],
    'SpaltDuese':['(ObenLicht-420 mm)/2','Seitliche Distanz am Druckfeldrand','Düsenachse zur Profilkante'],
    'SchienenOK':['Hinten+15 mm','Oberkante Y-Schiene','Referenzquerschnitt, nachmessen'],
    'WagenOK':['Hinten+28 mm','Oberkante Y-Wagen','Referenzquerschnitt, nachmessen'],
    'LuftY':[8,'Düse über Y-Schienenoberkante','Zielwert für die Einbauprobe'],
    'Nullhoehe':['SchienenOK+LuftY','Düsenspitze über Deckel','Berechnet'],
    'Brueckenhub':['Nullhoehe+Duesenlage-10 mm-WagenOK','X-Profil über Y-Wagen','Berechnete Sockelhöhe'],
    'ReserveZ':[9,'Schiene über Z-Wagen am oberen Anschlag','Entwurfswert'],
    'Schienenstart':['Nullhoehe-Hubversatz+29 mm+ReserveZ-LaengeZ','Z-Schienen unten über Deckel','Ziel für 58 mm hohe Wagen'],
    'Vorbau':[80,'Düse vor der X-Profilmitte','Entwurf, Flachbandversion'],
    'BettZ':['Nullhoehe-12 mm','Bettoberseite für Ansicht','Vorgabe relativ zur Düse'],
}

def kopf():
    g=m.gruppe('Kopf','09  Wechselplatte, Versuchsaufbau mit Eddy')
    m.box(g,'Grundplatte • Klemmung ausstehend',('Schlitten-37 mm','Bruecke-43 mm','Nullhoehe+8 mm'),
          (74,5,72),'adapter')
    m.box(g,'Wechselplatte • Hülle',('Schlitten-41 mm','Bruecke-48 mm','Nullhoehe+16 mm'),
          (82,5,75),'block')
    # Freier Bereich für eine formschlüssige Adapterkontur. Die Anlageflächen sind offen.
    for sign in (-1,1):
        m.box(g,'Abstand • Schnittstelle prüfen',('Schlitten + %s mm'%(sign*20-4),'Bruecke-Vorbau+16 mm','Nullhoehe+47 mm'),
              (8,'Vorbau-64 mm',32),'adapter')
    modul=Part.makeBox(18.1,18.3,33.78,V(-9.05,-18.3,0))
    for bx in (-5.25,5.25):
        modul=modul.cut(Part.makeCylinder(1.6,21,V(bx,-19,22.88),m.Y))
    m.form(g,'Eddy Coil • Gehäuse, Spulenmitte offen',modul,
         ('Schlitten+EddyX','Bruecke-48 mm','Nullhoehe+EddyZ'),'sonde')
    ref=m.gruppe('Modellkopf','12  '+credit)
    ref.addProperty('App::PropertyString','Quelle','Lizenz')
    ref.Quelle='https://www.printables.com/model/783265-elegoo-neptune-4-maxplus-extruder-and-hotend-assem'
    ref.addProperty('App::PropertyString','Lizenzlink','Lizenz')
    ref.Lizenzlink='https://creativecommons.org/licenses/by-nc/4.0/'
    ref.addProperty('App::PropertyString','Anpassung','Lizenz')
    ref.Anpassung='Ausgerichtet, neu eingefärbt, Seriensensor ausgelassen. Separater Eddy-Platzhalter.'
    solids=Part.read(str(quelle)).Solids
    assert len(solids)==16 and abs(solids[2].BoundBox.ZMin)<0.001 and solids[14].BoundBox.XMax<-18
    labels=['Extrudergehäuse','Motor','Düse und Heizblock','Kühlkörper','Stecker 20-polig','Kopfplatine']+['Buchse']*8+['Alter Sensor','LED']
    farben=['block','dunkel','bronze','stahl','schwarz','petrol']+['licht']*8+['sonde','kappe']
    for i,solid in enumerate(solids):
        if i==14: continue
        # Ein Compound bewahrt die originale Drehung, Translation und analytische Flächen.
        solid=Part.makeCompound([solid])
        assert solid.Placement.isIdentity()
        o=m.form(ref,'N4M %02d • '%i+labels[i],solid,('Schlitten','Bruecke-Vorbau','Nullhoehe'),farben[i])

def aufbau():
    assert hashlib.sha256(quelle.read_bytes()).hexdigest()=='266fd817a1f092cb59f4251fb73e0ef5992dddac908335e3855a631f49e32271', 'N4Max.step aus Printables 783265, Version 13.03.2024 erforderlich.'
    m.PARAMS.pop('BettZ')  # Formel erst eintragen, wenn Nullhoehe bekannt ist.
    m.PARAMS.update(neue)
    for k,n,b in [('Duesenlage',35,'Düse unter X-Wagenmitte'),('Hubversatz',90,'Bettoberseite über Z-Wagenmitte'),
                  ('Bruecke',365,'Y-Position der Brücke'),('Schlitten',0,'X-Position der Düse')]:
        m.PARAMS[k]=[n,b,'Variante 420, Annahme']
    m.doc=d=App.newDocument('N4Max420')
    d.Label='04b • 420 × 420 • Y-Profile 443 bis 444 mm innen'
    m.parts=[]
    m.tabelle(True)
    m.druckkopf=kopf
    m.aufbau(True,oben='ObenAussen')
    for o,col in m.parts:
        if o.Label.startswith('Z-Schiene '):
            m.setzen(o,'Placement.Base.z','Schienenstart')
        if o in d.Bruecken.Group:
            m.setzen(o,'Placement.Base.z','Traeger+Brueckenhub+'+('50.5 mm' if o.Label=='X-Schiene' else '58 mm'))
    g=m.gruppe('SockelXY','13  Brückensockel • Bauraum ohne Lochbild')
    for s,vor in [('links','-'),('rechts','')]:
        x=vor+'(ObenAussen/2-20 mm)'
        m.box(g,'Fußplatte '+s,(x+'-17 mm','Bruecke-18 mm','Traeger+48 mm'),(34,36,5),'adapter')
        m.box(g,'Sattel '+s,(x+'-17 mm','Bruecke-10 mm','Traeger+53 mm'),(34,20,'Brueckenhub-5 mm'),'adapter')
    d.recompute()
    m.pruefen(d,True)
    return d

def export(d):
    from werkzeuge.fahrweg import gruppen
    out=D/'04_Flaeche_420.FCStd'
    view=Gui.getDocument(d.Name).activeView()
    view.viewAxonometric()
    view.fitAll()
    d.saveAs(str(out))
    Import.export([o for o,col in m.parts],str(D/'04_Flaeche_420.step'))
    folder=D/'render'
    folder.mkdir(exist_ok=True)
    colors={o.Name:col for o,col in m.parts}
    with (folder/'teile.txt').open('w') as f:
        for i,(o,t) in enumerate(gruppen(d)):
            o.Shape.exportStl(str(folder/(str(i)+'.stl')))
            print(i,colors[o.Name],t,o.Label,file=f)
    App.closeDocument(d.Name)
    d=App.openDocument(str(out))
    m.pruefen(d,True)
    ursprung=Part.read(str(quelle)).Solids
    for i,element in enumerate(d.Modellkopf.Group):
        orig=ursprung[i if i<14 else 15]
        assert abs(orig.Volume-element.Shape.Volume)<0.001
        assert (element.Shape.Solids[0].CenterOfMass-orig.CenterOfMass-V(0,285,700)).Length<0.0001
    print('Alle 15 übernommenen Körper stimmen mit den Volumina und Schwerpunkten der Quelle überein.',flush=True)
    # Prüfen, ob beide Messgrenzen und die flexible Höhenlage unabhängig
    # von Gehäuse, Portal und Z-Abstand bleiben. Nur im Arbeitsspeicher.
    for breite,hoehe in [(max(weiten),682),(min(weiten),677)]:
        for key,val in (('ObenLicht',breite),('Hinten',hoehe)):
            d.Masse.set('B'+str(list(m.PARAMS).index(key)+2),f'={val} mm')
        m.pruefen(d,True)
        def bb(label):
            return next(o.Shape.BoundBox for o in d.Objects if o.Label==label)
        assert abs(bb('Seitenprofil rechts').XMin-bb('Seitenprofil links').XMax-breite)<.001
        assert abs(bb('Gehäusehülle').XLength-520)<.001
        assert abs(bb('Y-Schiene rechts').ZMax-hoehe-15)<.001
        assert abs(bb('X-Schiene').Center.z-hoehe-58)<.001
        assert abs(d.Modellkopf.Group[2].Shape.BoundBox.ZMin-hoehe-23)<.001
        assert abs(bb('Z-Schiene links').ZMin-hoehe+629)<.001
        print('Maßprobe, obere Weite',breite,'Profilhöhe ab Deckel',hoehe,'Düse',d.Masse.Nullhoehe,flush=True)
    for x,y,z in [(210,575,700),(-210,155,220)]:
        for key,val in (('Schlitten',x),('Bruecke',y),('BettZ',z)):
            d.Masse.set('B'+str(list(m.PARAMS).index(key)+2),f'={val} mm')
        d.recompute()
        q=d.Modellkopf.Group[2].Shape.BoundBox
        assert abs(q.XMin+6-x)<.001 and abs(q.ZMin-700)<.001 and abs(q.YMin+6-y+80)<.001, q
        assert abs(d.Bett.Group[0].Shape.BoundBox.ZMax-z)<.001
        print('Düse',q,'Bett Z',z,flush=True)
    App.closeDocument(d.Name)

def main():
    try:
        Gui.showMainWindow()
        App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('SaveThumbnail',False)
        App.ParamGet('User parameter:BaseApp/Preferences/Document').SetInt('CountBackupFiles',0)
        export(aufbau())
        print('Variantenexport und Parameterprobe erfolgreich',flush=True)
    except BaseException:
        traceback.print_exc()
        sys.stderr.flush()
        os._exit(1)
    os._exit(0)
