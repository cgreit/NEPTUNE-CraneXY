"""Unbelastetes, zweiteiliges Funktionsmuster. Keine fertige Bettaufhängung."""
import FreeCAD as App
import Part
import tomllib
from pathlib import Path
from passproben import rohling, loch, export

ROOT=Path(__file__).resolve().parents[1]
P=tomllib.loads((ROOT/'daten/tischmuster.toml').read_text())
V=App.Vector
OUT=ROOT/'druck'/'tischmuster'
H=P['platte_dicke']
K=P['deckel_dicke']
D=P['sitz_durchmesser']
T=P['sitz_tiefe']
F=P['freie_oeffnung']


def probe():
    # Bezug des Wagens (20,20). Die Lagerachse ist für die Tischprobe 40 mm versetzt.
    if not (13.8<=D<=14.6 and 3.8<=T<=4.6 and 10.6<=F<=12 and 7<=H<=10 and 3<=K<=5):
        raise ValueError('Außerhalb des vorgesehenen Bereichs für die Tischprobe')
    if not (24<=P['bohrabstand']<=27 and 4.2<=P['durchgang_m4']<=5 and 3.2<=P['durchgang_m3']<=3.9):
        raise ValueError('Lochbild prüfen')
    grund=rohling(74,40,H,6)
    deckel=rohling(24,40,K,7)
    for dx in [-0.5,0.5]:
        for dy in [-0.5,0.5]:
            grund=loch(grund,20+dx*P['bohrabstand'],20+dy*P['bohrabstand'],P['durchgang_m4'],H)
    for y in [7,33]:
        grund=loch(grund,60,y,P['durchgang_m3'],H)
        deckel=loch(deckel,12,y,P['durchgang_m3'],K)
    grund=loch(grund,60,20,F,H)
    grund=grund.cut(Part.makeCylinder(D/2,T+1,V(60,20,H-T)))
    deckel=loch(deckel,12,20,F,K)
    return grund,deckel


def bauen():
    platte,deckel=probe()
    export('03a_GE5C_Tischmuster_Platte',platte,OUT)
    export('03b_GE5C_Tischmuster_Deckel',deckel,OUT)
    deckel.translate(V(48,0,H))
    assert platte.common(deckel).Volume<1e-6
    # STEP zeigt nur die beiden gedruckten Teile in Montageposition.
    paar=Part.makeCompound([platte,deckel])
    step=ROOT/'cad'/'03_GE5C_Tischmuster.step'
    step.parent.mkdir(exist_ok=True)
    paar.exportStep(str(step))
    neu=Part.read(str(step))
    assert len(neu.Solids)==2 and neu.isValid() and abs(neu.Volume-paar.Volume)<0.001
    # Prüfkörper für den unbewegten Außenring. Die Gelenkfunktion muss real geprüft werden.
    ring=Part.makeCylinder(7,4,V(60,20,H-T)).cut(Part.makeCylinder(5,4,V(60,20,H-T)))
    print('Überschneidung mit Nennring in mm³',round(paar.common(ring).Volume,4))


if __name__=='__main__':
    bauen()
