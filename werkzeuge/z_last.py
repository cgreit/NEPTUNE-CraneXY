"""Vergleich dreier Gelenkpunkte. Reine Statik, kein Festigkeitsnachweis."""
from math import hypot, pi, sqrt, degrees, atan2
from pathlib import Path
import tomllib

ROOT = Path(__file__).resolve().parents[1]


def anteile(punkte, schwerpunkt):
    """Gleichgewicht in Z und um X und Y, ideal gelenkige, momentfreie Stützen."""
    (ax, ay), (bx, by), (cx, cy) = punkte
    x, y = schwerpunkt
    d = (by-cy)*(ax-cx) + (cx-bx)*(ay-cy)
    if abs(d) < 1e-8:
        raise ValueError('Gelenke liegen auf einer Linie.')
    a = ((by-cy)*(x-cx)+(cx-bx)*(y-cy))/d
    b = ((cy-ay)*(x-cx)+(ax-cx)*(y-cy))/d
    return (a, b, 1-a-b)


def verteilung(punkte, last):
    m0, m1 = last['masse_tragwerk_kg'], last['masse_druckteil_kg']
    if m0 <= 0 or m1 < 0:
        raise ValueError('Ungültige Massen')
    for pos in last['druckteil_positionen_mm']:
        mitte = [(m0*a+m1*b)/(m0+m1) for a,b in zip(last['schwerpunkt_tragwerk_mm'],pos)]
        yield pos, anteile(punkte,mitte)


def antrieb(kraft_n, vorschub, a):
    eta = a['wirkungsgrad']
    if not (0 < eta <= 1 and vorschub > 0):
        raise ValueError('Wirkungsgrad oder Vorschub ungültig')
    nm = kraft_n*vorschub/1000/(2*pi*eta)
    rpm = 60*a['z_tempo_mm_s']/vorschub
    return nm, rpm


def main():
    cfg = tomllib.loads((ROOT/'daten/rechenbeispiel.toml').read_text())
    last, a = cfg['last'], cfg['antrieb']
    print('BEISPIEL • ohne Reibung der Führungen, lokale Wagenmasse, Vorspannung und Beschleunigung')
    for name,punkte in cfg['beispiele'].items():
        print('\n'+name+' • Position Druckteil | links, rechts, vorne rechts')
        faelle = list(verteilung(punkte,last))
        for pos,werte in faelle:
            print(pos,' '.join(f'{v:6.1%}' for v in werte))
        if min(min(v) for _,v in faelle) < 1e-8:
            print('Mindestens eine Stütze wird entlastet oder auf Zug beansprucht. Geometrie prüfen.')
        masse = last['masse_tragwerk_kg'] + last['masse_druckteil_kg']
        worst = max(max(v) for _,v in faelle)*masse*9.81
        print(f'Größte positive Gewichtskraft {worst:.2f} N')
        for p in a['vorschub_mm_pro_u']:
            nm,tempo=antrieb(worst,p,a)
            print(f'{p} mm/U  {tempo:.1f} U/min  statisch {nm:.4f} Nm  mit Faktor {a["vergleichsfaktor"]}  {nm*a["vergleichsfaktor"]:.4f} Nm')
    m = {k:v[0] for k,v in tomllib.loads((ROOT/'daten/modell.toml').read_text()).items()}
    dz = m['Hinten']-m['Absenkung']-m['UntenZ']
    if not m['Stab'] > abs(dz):
        raise ValueError('Strebe zu kurz für diese Höhendifferenz und einen schrägen Verlauf.')
    print('\nStreben • gleiche seitliche Ausladung an beiden Enden')
    for laenge in sorted(set((687, m['Stab'], 707))):
        for delta in [m['Hinten']-m['UntenZ'],dz]:
            if laenge<=abs(delta):
                print(f'L = {laenge} mm, ΔZ = {delta} mm • keine Schräge möglich')
                continue
            vor=sqrt(laenge**2-delta**2)
            y=m['ObenY']-vor
            print(f'L = {laenge} mm, ΔZ = {delta} mm • Vorlauf {vor:.1f} mm, Fuß ab Front {y:.1f} mm, Winkel zur Senkrechten {degrees(atan2(vor,delta)):.1f}°')
            if not 0 <= y <= m['Tiefe']:
                print('Unterer Punkt außerhalb des Gehäuses. Lage prüfen.')
    print(f'Bis zur Vorderkante wären {hypot(m["ObenY"],dz):.1f} mm Gelenkabstand nötig.')
    print('Luft je Seite am Wagen', (m['LichteWeite']-m['BettBreite'])/2, 'mm')
    print('Masse einer vollen 3-mm-Aluplatte als Vergleich',
          round(m['BettBreite']*m['BettTiefe']*3*2.7e-6,3),'kg')


if __name__ == '__main__':
    main()
