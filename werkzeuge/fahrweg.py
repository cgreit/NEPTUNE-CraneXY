"""Kollisionsprüfung des lokalen 420er Entwurfs bei gemeinsamer Bewegung der Achsgruppen."""
import FreeCAD as App
import Part, Spreadsheet
from itertools import combinations
from math import sqrt
from pathlib import Path
import tomllib
from werkzeuge.bauraum import schnitt, koerper
D=Path(__file__).resolve().parents[1]/'lokal'/'420'
def gruppen(d):
    for o in koerper(d):
        if o in d.Modellkopf.Group or o in d.Kopf.Group or o.Label.startswith('X • HGH'):
            yield o,'kopf'
        elif o in d.Bruecken.Group or o in d.SockelXY.Group or o.Label.startswith(('Y links •','Y rechts •')):
            yield o,'bruecke'
        elif o in d.Bett.Group+d.Tragwerk.Group+d.Konsolen.Group or o.Label.startswith(('Z links •','Z rechts •','Z vorne rechts •','Mutter •')):
            yield o,'bett'
        else:
            yield o,'fest'

def bereich(a,b,w):
    # A und B bewegen sich synchron entlang der jeweiligen gemeinsamen Achse.
    return [(0,0) if a[i]==b[i] else (l,h) if a[i] else (-h,-l) for i,(l,h) in enumerate(w)]

def abstand(a,b,grenzen):
    l=[]
    for (lo,hi),c in zip(grenzen,'XYZ'):
        l.append(max(getattr(b,c+'Min')-getattr(a,c+'Max')-hi,
                     getattr(a,c+'Min')+lo-getattr(b,c+'Max')))
    return max(l),sqrt(sum(max(0,v)**2 for v in l))

def pruefen():
    d=App.openDocument(str(D/'04_Flaeche_420.FCStd'))
    d.recompute()
    teile=list(gruppen(d))
    stp=Part.read(str(D/'04_Flaeche_420.step'))
    assert stp.isValid() and len(stp.Solids)==len(teile)
    werte=tomllib.loads((D.parents[1]/'daten/bestand.toml').read_text())
    weiten=werte['rahmen']['lichte_weite_y_profile_mm']
    assert abs(d.Masse.ObenLicht.Value-min(weiten))<.001
    print('Körper FCStd und STEP',len(teile),'im gespeicherten Stand',min(weiten),'mm')
    for breite in sorted(set(weiten)):
        if breite!=min(weiten):
            d.Masse.set(d.Masse.getCellFromAlias('ObenLicht'),f'={breite} mm')
            d.recompute()
        assert not [o.Label for o in d.Objects if 'Invalid' in o.State or 'Error' in o.State]
        variante(d,breite,werte['z_achse']['lichte_weite_wagen_mm'])
    App.closeDocument(d.Name)

def variante(d,breite,zabstand):
    teile=list(gruppen(d))
    m=d.Masse
    def teil(name):
        return next(o.Shape.BoundBox for o,g in teile if o.Label.startswith(name))
    def pruefwert(text,ist,soll):
        assert abs(ist-soll)<.001,(text,ist,soll)
        print(text,round(ist,3),'mm')
    print('\nPrüfung mit',breite,'mm oberer Öffnung, symmetrisch und parallel')
    l,r=teil('Seitenprofil links'),teil('Seitenprofil rechts')
    bett=teil('Bett •')
    pruefwert('Lichte Profilweite',r.XMin-l.XMax,breite)
    pruefwert('Außenbreite der Y-Profile im Modell',r.XMax-l.XMin,m.ObenAussen.Value)
    pruefwert('Gehäusebreite',teil('Gehäusehülle').XLength,520)
    pruefwert('Innere Weite Z-Wagen',teil('Z rechts •').XMin-teil('Z links •').XMax,zabstand)
    pruefwert('Kleinster Bettspalt zu den Y-Profilen in X',min(r.XMin-bett.XMax,bett.XMin-l.XMax),m.SpaltBett.Value)
    pruefwert('Düsenachse am Rand bis zur Profilinnenkante in X',min(r.XMin-210,-210-l.XMax),m.SpaltDuese.Value)
    pruefwert('Düse über Y-Schienen',teil('N4M 02').ZMin-max(teil('Y-Schiene '+s).ZMax for s in ('links','rechts')),m.LuftY.Value)
    pruefwert('Abstand der Y-Schienenmitten bei mittiger Montage',teil('Y-Schiene rechts').Center.x-teil('Y-Schiene links').Center.x,breite+40)
    rand=min(teil('Bewegliches X-Profil').XMax-teil('Sattel rechts').XMax,
             teil('Sattel links').XMin-teil('Bewegliches X-Profil').XMin)
    assert rand>=0
    print('Überstand des X-Profils über den äußeren Sattelrand je Seite',round(rand,3),'mm')
    v={'kopf':(1,1,0),'bruecke':(0,1,0),'bett':(0,0,1),'fest':(0,0,0)}
    w=[(-210-m.Schlitten.Value,210-m.Schlitten.Value),
       (m.BettY.Value-210+m.Vorbau.Value-m.Bruecke.Value,m.BettY.Value+210+m.Vorbau.Value-m.Bruecke.Value),
       (m.Nullhoehe.Value-480-m.BettZ.Value,m.Nullhoehe.Value-m.BettZ.Value)]
    print('Fahrintervalle relativ zur CAD-Stellung',w)
    intern,treffer,kandidaten,abstaende=[],[],[],[]
    for (a,ga),(b,gb) in combinations(teile,2):
        spanne=bereich(v[ga],v[gb],w)
        achse,dist=abstand(a.Shape.BoundBox,b.Shape.BoundBox,spanne)
        if ga!=gb and 'kopf' in (ga,gb) and dist<11:
            abstaende.append((round(dist,3),a.Label,b.Label))
        if achse>=-0.0001:continue
        paar=(a.Label,b.Label)
        if ga==gb:
            if schnitt(a.Shape,b.Shape):
                (intern if all(x.startswith('N4M') for x in paar) else treffer).append(paar)
            continue
        kandidaten.append(paar)
        for t in (0,0.5,1):
            o=a.Shape.copy()
            o.translate(App.Vector(*[lo+(hi-lo)*t for lo,hi in spanne]))
            if schnitt(o,b.Shape):treffer.append((paar,t))
    # Zusätzliche Prüfung mit realen Körpern an sämtlichen Ecken und Kantenmitten.
    # X-Schiene und X-Wagen sind bereits geometrisch als gleitendes Paar geprüft.
    for x in (-210,0,210):
        for y in (m.BettY.Value-210,m.BettY.Value,m.BettY.Value+210):
            z=m.Nullhoehe.Value
            delta=(x-m.Schlitten.Value,y+m.Vorbau.Value-m.Bruecke.Value,z-m.BettZ.Value)
            bewegt=[]
            for o,g in teile:
                if g=='kopf' and o.Label.startswith('X • HGH'): continue
                q=o.Shape.copy()
                q.translate(App.Vector(*[d*t for d,t in zip(delta,v[g])]))
                bewegt.append((o.Label,g,q))
            fehl=[(n,b) for n,g,q in bewegt if g=='kopf' for b,h,r in bewegt if h!='kopf' and schnitt(q,r)]
            assert not fehl, fehl
            spitze=next(q for n,g,q in bewegt if n.startswith('N4M 02')).BoundBox
            assert abs(spitze.XMin+6-x)<.001 and abs(spitze.YMin+6-y)<.001
            print('Düsenort X/Y/Z',x,y,z,'freie Kopfposition, Berührung an der Spitze zulässig')
    for s in ('links','rechts'):
        wagen=next(o for o,g in teile if o.Label=='Y '+s+' • Kappe B')
        halter=next(o for o,g in teile if o.Label.startswith('Altes Spindellager '+s))
        k=wagen.Shape.copy()
        k.translate(App.Vector(0,m.BettY.Value+210+m.Vorbau.Value-m.Bruecke.Value,0))
        print('Abstand Wagenkappe zu altem Halter',s,round(k.distToShape(halter.Shape)[0],3),'mm')
    for a,g in teile:
        if a.Label.startswith('N4M 02'):
            eddy=next(o for o,h in teile if o.Label.startswith('Eddy Coil'))
            print('Freiraum Eddy-Gehäuse zum Heizblock im Modell',round(a.Shape.distToShape(eddy.Shape)[0],3),'mm')
    print('Überdeckungen bereits im fremden STEP',intern)
    print('Bewegte Paare mit überlappenden Hüllquadern',len(kandidaten))
    for p in kandidaten:print('   ',*p)
    print('Sonstige Überschneidungen',treffer)
    print('Kleinste Quaderabstände am Kopf, einschließlich gewollter Kontakte')
    for e in sorted(abstaende)[:40]:print(*e)
    print('Zusatzprüfung Haube, 90 breit, 40 vor und 15 hinter Düse, Z +1 bis +100')
    h=Part.makeBox(90,55,99,App.Vector(m.Schlitten.Value-45,m.Bruecke.Value-m.Vorbau.Value-40,m.Nullhoehe.Value+1))
    haube=[]
    for b,g in teile:
        if g=='kopf': continue
        z,dist=abstand(h.BoundBox,b.Shape.BoundBox,bereich(v['kopf'],v[g],w))
        haube.append((round(dist,3),b.Label))
    print('Kleinste Abstände Haube',sorted(haube)[:12])
    for a,g in teile:
        if a.Label.startswith(('Auflage ','Z-Schiene','Grundplatte','Wechselplatte','Eddy Coil','X • HGH15CA • Loch','Y rechts • Loch')):
            print(a.Label,a.Shape.BoundBox)
    assert not treffer and min(haube)[0]>0
if __name__=='__main__':pruefen()
