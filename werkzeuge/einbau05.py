"""Den 04b-Kopf in einer neuen lokalen Kopie vollständig durch 05 ersetzen."""
import FreeCAD as App
import FreeCADGui as Gui
import Part, Import, Spreadsheet
from werkzeuge.bauraum import koerper
from werkzeuge.kopf05 import ROOT,D,P,V,farbe

def einbau(kopf,teile):
    d = App.openDocument(str(ROOT/'lokal/420/04_Flaeche_420.FCStd'))
    for g in (d.Kopf,d.Modellkopf):
        for o in list(g.Group):
            d.removeObject(o.Name)
    d.Kopf.Label = '09  Kopf 05 • Baugruppen und Maßhüllen'
    d.Modellkopf.Anpassung = kopf.Bestand.Bearbeitung
    for o,col,typ in teile:
        g = d.Modellkopf if typ=='Bestand' else d.Kopf
        n = d.addObject('Part::Feature','Modul05'+o.Name)
        n.Label = o.Label
        n.Shape = Part.makeCompound([o.Shape])
        assert n.Shape.Placement.isIdentity()
        for axis,expr in zip('xyz',('Masse.Schlitten','Masse.Bruecke-Masse.Vorbau','Masse.Nullhoehe')):
            n.setExpression('Placement.Base.'+axis,expr)
        n.ViewObject.ShapeColor = farbe(col)
        n.ViewObject.DisplayMode = 'Shaded'
        g.addObject(n)
    m = d.Masse
    for key,wert in [('EddyX',P['sonde']['x']),('EddyZ',P['sonde']['unterkante']),('Schlitten',210),('Bruecke',575)]:
        cell = m.getCellFromAlias(key)
        m.set(cell,f'={wert} mm')
        if key.startswith('Eddy'):
            m.set('C'+cell[1:],'Kopf 05 • nur Anzeige, Änderung über daten/kopf05.toml')
    d.Label = '05 • Kopfeinbau hinten rechts • 420 × 420'
    d.recompute()
    ansicht = Gui.getDocument(d.Name).activeView()
    ansicht.viewAxonometric()
    ansicht.fitAll()
    out = D/'05_Rahmen.FCStd'
    d.saveAs(str(out))
    assert len(koerper(d))==129
    Import.export(koerper(d),str(D/'05_Rahmen.step'))
    App.closeDocument(d.Name)
    d = App.openDocument(str(out))
    for x,y in [(210,495),(0,285),(-210,75)]:
        d.Masse.set(d.Masse.getCellFromAlias('Schlitten'),f'={x} mm')
        d.Masse.set(d.Masse.getCellFromAlias('Bruecke'),f'={y+80} mm')
        d.recompute()
        assert not [o for o in d.Objects if 'Invalid' in o.State or 'Error' in o.State]
        for o,col,typ in teile:
            neu = d.getObject('Modul05'+o.Name).Shape.Solids[0]
            assert (neu.CenterOfMass-o.Shape.Solids[0].CenterOfMass-V(x,y,700)).Length < .001
        print('Einbau bestätigt • 39 Teile folgen der Düse',x,y,700,flush=True)
    App.closeDocument(d.Name)
