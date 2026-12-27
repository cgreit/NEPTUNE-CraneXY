"""Kopf 05 gegen die internen Bauteile und das bewegliche Modell 04b prüfen."""
import FreeCAD as App
import Part, Spreadsheet
from itertools import combinations
from pathlib import Path
import tomllib
from werkzeuge.bauraum import schnitt, koerper
from werkzeuge.fahrweg import gruppen, bereich, abstand

root = Path(__file__).resolve().parents[1]
folder = root/'lokal'/'05'/'kopf'
werte = tomllib.loads((root/'daten/kopf05.toml').read_text())
V = App.Vector

def versatz(q,*xyz):
    s = q.copy()
    s.translate(V(*xyz))
    return s

def lokal(d):
    teile = koerper(d)
    s = Part.read(str(folder/'05_Kopf.step'))
    assert len(teile)==len(s.Solids)==39 and s.isValid()
    assert all(o.Shape.isValid() and len(o.Shape.Solids)==1 for o in teile)
    assert abs(sum(o.Shape.Volume for o in teile)-sum(q.Volume for q in s.Solids)) < .1
    print('Kopf 05 • FreeCAD und STEP, je',len(teile),'gültige Körper. Maße in mm.')
    refs = Part.read(str(root/'lokal/420/N4Max.step')).Solids
    for o in d.Bestand.Group:
        ref = refs[int(o.Name[3:])]
        assert abs(ref.Volume-o.Shape.Volume)<.001 and (ref.CenterOfMass-o.Shape.Solids[0].CenterOfMass).Length<.001
    funde = {(a.Name,b.Name) for a,b in combinations(teile,2) if schnitt(a.Shape,b.Shape)}
    assert funde=={('Ref00','Ref04'),('Ref00','Ref05'),('Ref04','Ref05')}, funde
    print('Bereits in der Quelle vorhandene Überdeckungen',sorted(funde))
    print('Keine zusätzlichen Volumenüberschneidungen. 12 Referenzkörper lage- und volumengleich.')
    for obj in [d.Front,d.Tunnel,d.DuctLinks,d.DuctRechts,d.Sensor]:
        print(obj.Name,'zur angenommenen Heizzone',round(obj.Shape.distToShape(d.Socke.Shape)[0],3))
    assert abs(d.Spitze.Shape.BoundBox.ZMin)<.001
    assert min(o.Shape.optimalBoundingBox().ZMin for o in teile if o!=d.Spitze)>1.79
    for o in (d.DuctRechts,d.DuctLinks,d.Tunnel):
        # Mittenverlauf im Innenraum auf Durchgang prüfen.
        if o==d.Tunnel:
            punkte = [(0,-27,29),(0,-14,37),(0,-5.5,37)]
        else:
            sign = 1 if o==d.DuctRechts else -1
            punkte = [(sign*x,y,z) for x,y,z in [(33,-3,16),(32,-2,11),(27,-1,7.7),
                                                   (20,0,5.8),(15,0,werte['luft']['unterkante']+3.1)]]
        for a,b in zip(punkte,punkte[1:]):
            richtung=V(*b)-V(*a)
            pruefer=Part.makeCylinder(1,richtung.Length,V(*a),richtung)
            assert not schnitt(pruefer,o.Shape),o.Name
    print('Alle drei Luftkanäle mit Ø 2 entlang der Mittellinie durchgängig. Keine Strömungsberechnung.')
    p = werte['sonde']
    print('Unterkante der Kanäle',round(d.DuctLinks.Shape.optimalBoundingBox().ZMin,3),
          'Eddy',round(d.Sensor.Shape.BoundBox.ZMin,3))
    dx,dy=p['x'],p['ruecken_y']-p['spulenabstand']
    print('Nur BTT-Bezugsmodell, Offset zur Düse X/Y',dx,round(dy,2))
    print('Erreichbarer Sondenbereich im Druckfeld ab dessen Vorderkante links',
          (max(0,dx),min(420,420+dx)),(max(0,dy),min(420,420+dy)))
    # Bauraum für Schraubenköpfe. Keine Annahme zu den Gewindetiefen.
    for r in werte['wagen']['raster_mm']:
        teile_step = Part.read(str(folder/('05_Platten_%g_Studie.step'%r)))
        assert teile_step.isValid() and len(teile_step.Solids)==5
        assert not any(schnitt(a,b) for a,b in combinations(teile_step.Solids,2))
        umgebung = [o.Shape for o in teile if o.Name not in ('Grund','Traeger','StegRechts','StegLinks','Pad')]
        for sx in (-1,1):
            for sz in (-1,1):
                x,z = sx*r/2,werte['wagen']['mitte_z']+sz*r/2
                kopf = Part.makeCylinder(4,4,V(x,33,z),V(0,1,0))
                schaft = Part.makeCylinder(2,5,V(x,37,z),V(0,1,0))
                assert not any(schnitt(q,b) for q in (kopf,schaft) for b in teile_step.Solids+umgebung), (r,x,z)
        print('Variante',r,'• 5 Platten-/Distanzkörper, 4 M4-Prüfhüllen Ø 8 × 4 frei. Wagengewinde offen.')
    # Werkzeug erst nach Abziehen der Kopfkassette an der Sonde ansetzen.
    basis = d.Basis.Group + d.Eddy.Group
    for sx in (-1,1):
        x,z = p['x']+sx*p['bohrabstand']/2,p['unterkante']+p['hoehe']-p['von_oben']
        werkzeug = Part.makeCylinder(3.1,50,V(x,p['ruecken_y']-p['tiefe'],z),V(0,-1,0))
        assert not any(schnitt(werkzeug,o.Shape) for o in basis)
    print('Eddy-Zugang von vorne mit abgenommener Kassette im Kopfmodell frei.')
    for o in (d.Grund,d.Traeger,d.StegLinks,d.Pad):
        print('Volumen',o.Name,round(o.Shape.Volume/1000,2),'cm³')
    return teile

def fahrweg(d,teile,breite):
    d.Masse.set(d.Masse.getCellFromAlias('ObenLicht'),f'={breite} mm')
    d.recompute()
    m = d.Masse
    assert abs(m.ObenLicht.Value-breite)<.001
    assert not [o.Label for o in d.Objects if 'Invalid' in o.State or 'Error' in o.State]
    v = dict(kopf=(1,1,0),bruecke=(0,1,0),bett=(0,0,1),fest=(0,0,0))
    rest = [(o.Label,g,o.Shape) for o,g in gruppen(d) if g!='kopf' or o.Label.startswith('X • HGH')]
    x0,y0,z0 = m.Schlitten.Value,m.Bruecke.Value-m.Vorbau.Value,m.Nullhoehe.Value
    xy = [(x,y) for x in (-210,0,210) for y in (m.BettY.Value-210,m.BettY.Value,m.BettY.Value+210)]
    delta = [(-210-x0,210-x0),(m.BettY.Value-210-y0,m.BettY.Value+210-y0),(z0-480-m.BettZ.Value,z0-m.BettZ.Value)]
    kopf = [(o.Name,versatz(o.Shape,x0,y0,z0)) for o in teile]
    schlitten = next(q for n,g,q in rest if n.startswith('X • HGH') and 'Lochbild' in n)
    assert abs(schlitten.BoundBox.YMin-dict(kopf)['Grund'].BoundBox.YMax)<.001
    assert abs(schlitten.BoundBox.Center.z-z0-werte['wagen']['mitte_z'])<.001
    abstaende,offen = [],[]
    for name,q in kopf:
        for alt,g,b in rest:
            l,dist = abstand(q.BoundBox,b.BoundBox,bereich(v['kopf'],v[g],delta))
            if l<-.0001: offen.append((name,alt))
            if g in ('fest','bruecke'): abstaende.append((round(dist,3),name,alt))
    print('\nÖffnung',breite,'• Fahrintervalle',delta)
    print('Kleinste Quaderabstände zu Rahmen und Brücke',sorted(abstaende)[:4])
    print('Paare mit möglicher Durchdringung über den ganzen Fahrweg',offen)
    assert not offen
    # Redundanter Abgleich von tatsächlichen Volumenkörpern an neun Punkten.
    for x,y in xy:
        schritt = (x-x0,y-y0,z0-m.BettZ.Value)
        bewegt = [(n,versatz(b,*(a*t for a,t in zip(schritt,v[g])))) for n,g,b in rest]
        for n,q in kopf:
            aktuell = versatz(q,x-x0,y-y0,0)
            assert not [alt for alt,b in bewegt if schnitt(aktuell,b)], (n,x,y)
        print('Düse',x,y,z0,'• frei bei Bettkontakt')
    # Vier zur Rückseite herausnehmbare Schrauben. Platz für den Werkzeugstift
    # separat bei mittiger Brücke prüfen. Keine Aussage über Grifffreiheit.
    for x in (-35,35):
        for z in (54.5,74):
            weg = Part.makeCylinder(3.2,90,V(x0+x,y0+42,z0+z),V(0,1,0))
            blockiert = [n for n,g,q in rest if schnitt(weg,q)]
            assert not blockiert,(x,z,blockiert)
    print('Kassettenzugang bei mittiger Brücke • vier Werkzeughüllen Ø 6,4 × 90 nach hinten frei.')
    for seite in ('links','rechts'):
        kappe = next(q for n,g,q in rest if n=='Y '+seite+' • Kappe B')
        lager = next(q for n,g,q in rest if n.startswith('Altes Spindellager '+seite))
        print('Y-Kappe zum Althalter',seite,round(versatz(kappe,0,delta[1][1],0).distToShape(lager)[0],3))
    print('Grenzen • Platzhalter, ohne Riemen, Leitungsbewegung, Last und Wärme. Keine Betriebsfreigabe.')

def zusammenbau(teile):
    d = App.openDocument(str(folder/'05_Rahmen.FCStd'))
    d.recompute()
    alle = koerper(d)
    s = Part.read(str(folder/'05_Rahmen.step'))
    assert len(alle)==len(s.Solids)==129 and s.isValid()
    assert abs(sum(o.Shape.Volume for o in alle)-sum(q.Volume for q in s.Solids)) < 1
    assert len(d.Kopf.Group)==27 and len(d.Modellkopf.Group)==12
    for o in teile:
        q = d.getObject('Modul05'+o.Name).Shape.Solids[0]
        assert (q.CenterOfMass-o.Shape.Solids[0].CenterOfMass-V(210,495,700)).Length < .001
    print('Rahmen 05 und STEP • je 129 Festkörper, 39 davon am Kopf, Lage hinten rechts geprüft.')
    App.closeDocument(d.Name)

if __name__=='__main__':
    d = App.openDocument(str(folder/'05_Kopf.FCStd'))
    teile = lokal(d)
    zusammenbau(teile)
    rahmen = App.openDocument(str(root/'lokal/420/04_Flaeche_420.FCStd'))
    for b in tomllib.loads((root/'daten/bestand.toml').read_text())['rahmen']['lichte_weite_y_profile_mm']:
        fahrweg(rahmen,teile,b)
    App.closeDocument(rahmen.Name)
    App.closeDocument(d.Name)
