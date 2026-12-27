"""Vergleiche Bohrungsachsen in zwei STEP-Adaptern. Quellen in docs/kopf.md.

Die Messung betrifft Fremdadapter. Sie beschreibt kein OEM-Bohrbild.
"""
import FreeCAD  # Vor der Standardbibliothek laden, da FreeCAD den Namensraum initialisiert.
from hashlib import sha256
from pathlib import Path
from math import hypot
import argparse
import Part

QUELLEN = [
    ('Greenboy3D', 'b054b2866a5af88785ea1c61a542e29129372c4e1f4a5c17e60d871e848f1a36'),
    ('Co Print', '96348f5b9a93dc9c6e0e6241387b78c38800dd10507236c3f9605495ac66b4dc'),
]


def achsen(datei, quelle):
    name, kennung = quelle
    if sha256(datei.read_bytes()).hexdigest() != kennung:
        raise ValueError(f'{name} hat einen anderen Dateistand. Auswahl der Flächen prüfen.')
    modell = Part.read(str(datei))
    if not modell.isValid() or len(modell.Solids) != 1:
        raise ValueError(f'{name} ist kein einzelner gültiger Körper.')
    kreise = set()
    for f in modell.Faces:
        s = f.Surface
        if isinstance(s, Part.Cylinder) and abs(s.Axis.y) > 0.99999:
            # Bei geteilten Zylindern die Achse nur einmal zählen.
            kreise.add(tuple(round(v, 5) for v in (s.Radius, s.Center.x, s.Center.z)))
    return sorted(kreise)


def paar(kreise, radius, z_min):
    # Die beiden Konstruktionen verwenden verschiedene Koordinatensysteme.
    # Pro Radius die Schnittkonturen anhand ihrer Z-Lage im jeweiligen STEP wählen.
    punkte = [(x,z) for r,x,z in kreise if abs(r-radius)<0.005 and z>z_min]
    if len(punkte) != 2 or abs(punkte[0][1] - punkte[1][1]) > 0.01:
        raise ValueError(f'Kein eindeutiges Paar für Radius {radius}: {punkte}')
    print(f'  Ø ca. {2*radius:g} mm, Achsen (X, Z) in Datei: {punkte}')
    return hypot(punkte[0][0]-punkte[1][0], punkte[0][1]-punkte[1][1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('greenboy', type=Path)
    parser.add_argument('coprint', type=Path)
    args = parser.parse_args()
    for pfad, quelle, auswahl in zip((args.greenboy,args.coprint), QUELLEN,
                                     (((1.7,60), (3,70)), ((1.6,-205), (4.75,-215)))):
        print(quelle[0])
        k = achsen(pfad,quelle)
        seitlich, innen = [paar(k,*p) for p in auswahl]
        print(f'  Seitliches Paar {seitlich:.3f} mm, innere Konturen {innen:.3f} mm')
    print('Innere Konturen sind Freistellungen bzw. Stufen. Kein Nachweis der OEM-Gewinde.')


if __name__ == '__main__':
    main()
