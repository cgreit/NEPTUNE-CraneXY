"""Ergänzung zur unmarkierten 26er Passprobe. Zwei Kerben kennzeichnen 27 mm."""
import FreeCAD as App
from pathlib import Path
from passproben import rohling, loch, export

def vergleich():
    s=rohling(38,38,4)
    for x in (5.5,32.5):
        for y in (5.5,32.5):
            s=loch(s,x,y,4.6,4)
    s=loch(s,19,19,17,4)
    for x in (16,22):
        s=loch(s,x,0,4,4)
    return s

if __name__=='__main__':
    export('01b_Wagen_27x27_zwei_Kerben',vergleich(),
           Path(__file__).resolve().parents[1]/'druck'/'vergleich')
