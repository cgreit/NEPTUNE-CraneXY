"""Erzeugt zwei flache Passproben in Drucklage. Benötigt das FreeCAD-Python-Modul."""
import FreeCAD as App
import Part
import MeshPart
import math
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "druck" / "passproben"
V = App.Vector


def rohling(x, y, z, r=3):
    body = Part.makeBox(x, y, z)
    return body.makeFillet(r, [e for e in body.Edges if e.BoundBox.ZLength > z-0.01])


def loch(body, x, y, d, h):
    return body.cut(Part.makeCylinder(d/2, h+2, V(x, y, -1)))


def wagen():
    # Nennlochbild 26 mm. Die Öffnung in der Mitte macht den Aufdruck sichtbar.
    body = rohling(38, 38, 4)
    for x in (6, 32):
        for y in (6, 32):
            body = loch(body, x, y, 4.6, 4)
    return loch(body, 19, 19, 17, 4)


def lager():
    # Kerbe vor dem kleinsten Loch. Punkte zählen von 1 bis 5, von oben sichtbar.
    body = rohling(114, 26, 4)
    body = loch(body, 0, 14, 5, 4)
    for i in range(5):
        x = 13 + 22*i
        body = loch(body, x, 14.5, 14 + i*0.1, 4)
        for k in range(i+1):
            body = body.cut(Part.makeCylinder(0.9, 1, V(x+(k-i/2)*3, 3.6, 3.4)))
    return body


def export(name, body, ziel=OUT):
    assert body.isValid() and len(body.Solids) == 1
    mesh = MeshPart.meshFromShape(Shape=body, LinearDeflection=0.012,
                                  AngularDeflection=math.radians(4), Relative=False)
    assert mesh.isSolid() and mesh.Volume > 0
    assert abs(mesh.Volume/body.Volume-1) < 0.001
    ziel.mkdir(parents=True, exist_ok=True)
    mesh.write(str(ziel / (name + ".stl")))
    print(name, mesh.CountFacets, "Dreiecke", round(mesh.Volume/1000, 2), "cm³")


if __name__ == "__main__":
    export("01_Wagen_26x26", wagen())
    export("02_GE5C_14-0_bis_14-4", lager())
