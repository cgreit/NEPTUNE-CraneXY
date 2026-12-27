"""Lose Sichtschablone für die drei Buchsen am kalten Kopf. Kein Bohrwerkzeug."""
import FreeCAD as App
import tomllib
from pathlib import Path
from passproben import rohling, loch, export

root = Path(__file__).resolve().parents[1]
def lehre(b,c):
    h = 2.0
    a = rohling(52,c+8,h)
    fenster = rohling(42,c-8,h+2,2)
    fenster.translate(App.Vector(5,8,-1))
    a = a.cut(fenster)
    for x,y in [(26,4),(26-b/2,c+4),(26+b/2,c+4)]:
        a = loch(a,x,y,3.6,h)
    # Obere Mittelkerbe zur Orientierung. Fenster bleibt offen für die Stecker.
    return loch(a,26,c+8,4,h)

if __name__ == '__main__':
    p = tomllib.loads((root/'daten/kopf05.toml').read_text())['kassette']
    export('04_Kopf_Sichtprobe',lehre(p['b'],p['c']),root/'druck'/'vergleich')
