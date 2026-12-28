"""Statische Montage. Das Original aus 06 bleibt unverändert. Quelle der Kopf-STEP in druck/07."""
import FreeCAD as App
import FreeCADGui as Gui
import Part,Import,Spreadsheet
import os,traceback,sys
from werkzeuge import bau06 as basis
from werkzeuge.xy07 import D,ROOT
from werkzeuge.pruefe07 import rahmen
from werkzeuge.riemen07 import aufbau,band
from werkzeuge.kopf05 import farbe,COLORS
from werkzeuge.bauraum import koerper

def bauen(w,profil=False):
    from werkzeuge import profil08
    ziel=profil08.D if profil else D
    version='08' if profil else '07'
    ziel.mkdir(exist_ok=True,parents=True)
    src=App.openDocument(str(ROOT/'lokal/06/CAD/06_Rahmen.FCStd'))
    alt=rahmen(src,w)
    farben={o.Label:min(COLORS,key=lambda c:sum((a-b)**2 for a,b in zip(o.ViewObject.ShapeColor,farbe(c)))) for o in koerper(src)}
    d=App.newDocument('CraneXY'+version)
    d.Label=version+' • Montage bei '+str(w)+' mm • statisch'
    gruppen={}
    for i,(tag,label) in enumerate([('fest','Rahmen und Z-Antrieb'),('bett','Bett und Z-Wagen'),('bruecke','X-Profil und Führungen'),
            ('kopf','Kopf 06 mit Referenzteilen'),('stat','Motorstationen und Heck'),('arm','Y-Sättel und Rollenarme'),
            ('grip','Klemmen'),('bandA','A unten • rechts'),('bandB','B oben • links')]):
        g=gruppen[tag]=d.addObject('App::DocumentObjectGroup',tag)
        g.Label=f'{i+1:02d}   {label}'
    for prop in ['Quelle','Lizenz','Anpassung']:
        g=gruppen['kopf']
        g.addProperty('App::PropertyString',prop,'Herkunft')
        setattr(g,prop,getattr(src.Modellkopf,prop,'siehe druck/07/README.md'))
    daten=[(n,farben[n],g,q) for n,g,q in alt]
    if profil:daten=list(profil08.austausch(daten))
    daten.extend((n,c,{'fest':'stat','bruecke':'arm','kopf':'grip'}[g],q) for n,c,g,q in aufbau(w))
    for s,k in ((1,'bandA'),(-1,'bandB')):
        q=band(0,365,s)
        bandteil=q[0].multiFuse(q[1:]).removeSplitter()
        assert bandteil.isValid() and len(bandteil.Solids)==1
        daten.append((k,k,k,bandteil))
    cache=ziel/'render'
    cache.mkdir(exist_ok=True)
    for i,(n,c,g,q) in enumerate(daten):
        o=basis.teil(d,gruppen[g],'Teil%03d'%i,c,q)
        o.Label=n
        if w==443:q.exportStl(str(cache/(str(i)+'.stl')))
    if w==443:
        (cache/'teile.txt').write_text(''.join(f'{i} {c} {g} {n}\n' for i,(n,c,g,q) in enumerate(daten)))
    basis.D=ziel
    basis.speichern(d,('08_Profil_' if profil else '07_XY_')+str(w))
    App.closeDocument(src.Name)
    App.closeDocument(d.Name)
    print(w,len(daten),'Objekte fertig',flush=True)

def main():
    try:
        Gui.showMainWindow()
        App.ParamGet('User parameter:BaseApp/Preferences/Document').SetInt('CountBackupFiles',0)
        COLORS.update(bandA='FF671A',bandB='13C5F5')
        for w in [443,444]:bauen(w,profil=os.environ.get("PROFIL08")=="1")
    except BaseException:
        traceback.print_exc()
        sys.stderr.flush()
        os._exit(1)
    os._exit(0)
