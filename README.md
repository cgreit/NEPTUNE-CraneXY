# NEPTUNE-CraneXY

CoreXY-Umbau eines ELEGOO Neptune 4 Max mit drei unabhängigen Z-Antrieben, einem wechselbaren Flachbanddruckkopf und Klipper. Ziel ist eine Druckfläche von 420 × 420 mm auf dem vorhandenen Bett.

## 08 · Drei Z-Motoren am Profil und 9-mm-Riemen

**[Maße und Montage](druck/08/README.md)** · [1:1-Schablone](druck/08/output/pdf/CraneXY_Z_Messblatt.pdf) · [A · neun Z-Teile](druck/08/Platten/A_Z9_Profil_Passprobe.3mf) · [B · alle 31 Teile](druck/08/Platten/B_Alles31_statt_A_und_22.3mf)

A und B sind Alternativen für eine kalte Passprobe nach Maßvergleich. Die Z-Halter ersetzen die Deckelfüße aus 06. B enthält A und die bisherige 22er-Auswahl. Die XY-Motorwinkel bleiben breitenabhängig. Der [Riemenplan](druck/07/Riemenplan.svg) berücksichtigt die BZ-3D-Rollen mit 13 mm Nennhöhe.

## 07 · X- und Y-Halter mit zwei Riemenebenen

**[Zuerst die beiden Y-Sättel für 26 mm drucken](druck/07/Platten/00_Saettel_26.3mf)** · [Platten und Stückliste](druck/07/README.md) · [Alle 3MF](druck/07/Platten) · [Riemenplan](druck/07/Riemenplan.svg)

Die Lehre ohne Kerben passt an X und beiden Y-Wagen. Der neue Entwurf nutzt das 540-mm-Querprofil mit 600-mm-Schiene, zwei Motoren vorn außen und vier Rollen pro Riemen. Für die 9-mm-Riemen sind sechs gelagerte Zahnrollen und zwei gelagerte glatte Rollen vorgesehen. Bei Montage in der äußeren Y-Nut brauchen die alten Spindelwinkel mit ihren kurzen Laschen Platz nach hinten. Erst die Einbaulage prüfen, dann eine der beiden Motorplatten wählen. Alle 07-Teile sind für die kalte Montageprobe vorgesehen.

## 06 · Montageprobe mit korrigierter Frontschiene

**[Zuerst die acht Maßproben drucken](druck/06/Platten/00_Zuerst.3mf)** · [Dateiauswahl, Stückliste und Montagereihenfolge](druck/06/README.md) · [Druckplatten](druck/06/Platten) · [Einzelteile für Z](druck/06/Z) · [Einzelteile für den Kopf](druck/06/Kopf)

Die Schiene sitzt an der Rückseite des rechten Frontpfostens. Ihre Wagenfläche zeigt zur LED. Der vordere Motor steht links neben dem Pfosten und treibt die T8 direkt an. Der Kopf hat einen abnehmbaren Träger, zwei Gebläsehalter, drei Luftkanäle und eine separate Eddy-Aufnahme. Die lokale Baugruppe steht unter `lokal/06/CAD/`. Die Druckteile sind für kalte, separat abgestützte Passproben ausgelegt. Heizbetrieb, motorische Bewegung und die Lastaufnahme des Betts sind offen.

![Draufsicht mit korrigiertem rechten Wagen und drei T8-Achsen](docs/bilder/Messpunkte.svg)

## Ältere Versuche bis 05

**Erste Passproben** · [Platte A mit vier Maßproben als 3MF](druck/A_Druckplatte.3mf) · [Einzel-STL und bedingtes Tischmuster](druck/README.md) · [Kurzanleitung](druck/Start.txt)

**Entwurf 05** · [Modularer Kopf mit Micro-Swiss-Bauraum und separater Eddy](docs/kopf05.md)

Die neue Wagenplatte nimmt einen abnehmbaren Träger mit eigener Luftführung auf. Die drei hinteren Schrauben des Kopfs und die zwei Haubenschrauben haben unterschiedliche Aufgaben. Die Düse erreicht im Modell 420 × 420 mm. Das tatsächliche Hotend, die Auflageflächen und die Lüfter sind noch zu vermessen. [Messskizze und Referenzen](docs/kopf.md)

**Vorstudie 04b · [420 × 420 mit importiertem Flachbandkopf](docs/flaeche.md)**

Die lokale Variante 04b unter `lokal/420/` kombiniert den Max/Plus-Referenzkopf mit einer erhöhten Brücke. Bei 443 und 444 mm zwischen den oberen Profilen erreicht der Kopf im Modell jeweils alle neun geprüften Düsenpositionen. Die [bemaßte Vorderansicht](docs/bilder/Rand420.svg) zeigt die Lage von Düse, Bett und Y-Schiene am Rand. Die ursprüngliche STEP-Datei und die davon abgeleiteten CAD-Dateien und Bilder werden wegen der Lizenz CC BY-NC 4.0 separat gehalten. Der verlinkte Bericht enthält Quelle, Messvorbehalte und den Wiederaufbau.

## Vergleichsbasis aus der früheren Einbaustudie

**Entwurf 02 · teilvermessener Rahmen.** Der hohe schwarze Bügel steht vorn, die niedrige LED-Leiste hinten. Der Entwurf nutzt drei einzeln angetriebene T8-Spindeln, die vier ungekürzten 400-mm-Profile, den serienmäßigen Kopf und ausschließlich die zusätzlich bestellte Eddy Coil als Sonde.

| [Bestand in FreeCAD](cad/01_Fotobestand.FCStd) | [Einbaustudie in FreeCAD](cad/02_Strebenstudie.FCStd) |
| --- | --- |
| ![Rahmen mit altem Spindelgegenlager](docs/bilder/01_Fotobestand.png) | ![Einbaustudie mit Außenstreben, bewegtem Bett und Kopf](docs/bilder/02_Strebenstudie.png) |
| Originalsäulen, vorderes Portal, Führungen und hintere Spindelhalter | Außenstreben mit separater Aufnahme, 2020-Träger, drei Z-Antriebe und wechselbare Kopfplatte |

[STEP für andere CAD-Systeme](cad/02_Strebenstudie.step) · [Bemaßte Ansichten](docs/bilder/Messpunkte.svg) · [Messstand und nächste Messungen](docs/aufnahme.md) · [Berechnungen und Prüfungen](docs/konstruktion.md)

## Was der Entwurf zeigt

- Das 430-mm-Bett hat mittig **7 mm bis zum jeweiligen Z-Wagen**. Bei den angenommenen Pfosten bleiben nur 4 mm. Die drei Spindeln stehen außerhalb des Bettumrisses und jeweils versetzt zum Wagen.
- Bei beispielhaft 697 mm zwischen den Strebenaugen liegt der untere Anschlusspunkt etwa 321 mm ab der Gehäusefront. Für die endgültige Position fehlen die tatsächlichen Lochmittenabstände und die nutzbaren Nutlängen.
- In der gezeigten Lage haben die 93 modellierten Körper keine Volumenüberschneidung. Die angenommene Kopfhülle stößt bei X = ±210 mm an den Rahmen. Variante 04b löst diesen Konflikt im Modell mit einer erhöhten Brücke.
- **Keine Fertigungsfreigabe.** Die Konsolen zeigen Platzbedarf und Auflageorte. Befestigungen, belastbare Gelenke, Wärmeausdehnung, tatsächliche Kopfgeometrie, Riemenführung, Kabel und Elektrik sind noch auszulegen. Die [sechs ASA-Proben](druck/README.md) dienen nur unbelasteten Tests. Die [Bestellliste](docs/bestellungen.md) enthält den Abgleich von Riemen, Rollen und Sonde.

## Modell verwenden

Beide FreeCAD-Dokumente enthalten die Tabelle **00 Maße und Annahmen**. Grün steht für Eingaben des Erbauers, Gelb für vorläufige Werte und Blau für Formeln. Das ehemalige Gegenlager ist im Abschnitt „Y-Träger“ enthalten. Seine vier Messwerte stehen in [bestand.toml](daten/bestand.toml). Für die Strebe in der Studie zuerst den Wert „Stab“ auf die Länge zwischen den Bohrungsmitten setzen. „Absenkung“ ist der Abstand der **neuen** Aufnahme unter der Y-Profiloberkante. „UntenY“ berechnet die Position ab Gehäusefront. Der Stab muss länger sein als die Höhendifferenz der beiden Augen.

Die Konsolenkonturen und die Winkelbleche sind vereinfachte, feste Formen. Sie laufen mit ihren jeweiligen Bezugspunkten mit. Bei geänderten Achsabständen müssen Konturen, Auflagen und Wangen neu abgestimmt werden. Die [Skizze](docs/bilder/Messpunkte.svg) zeigt die Rahmenmaße und die vorgeschlagenen Auflageorte aus 06. Geänderte Tabellenwerte in FreeCAD werden nicht automatisch in die TOML-Dateien zurückgeschrieben. Ein Neuaufbau ersetzt die generierten CAD-Dateien. Eigene Varianten unter anderem Namen speichern.

## Reproduzieren und prüfen

Eingaben für [Bestand](daten/bestand.toml), [CAD](daten/modell.toml), [Lastbeispiele](daten/rechenbeispiel.toml) und [Tischmuster](daten/tischmuster.toml) sind getrennt. Getestet unter Linux mit Python 3.14 und FreeCAD 26.3. Das FreeCAD-Modul muss zur Python-Version passen.

~~~bash
python3 werkzeuge/z_last.py
export FREECAD_LIB=/usr/lib/freecad/lib
PYTHONPATH="$FREECAD_LIB" python3 werkzeuge/passproben.py
PYTHONPATH="$FREECAD_LIB" python3 werkzeuge/tischmuster.py
CAD_VORSCHAU=1 bash werkzeuge/modell_bauen.sh
PYTHONPATH="$FREECAD_LIB" python3 werkzeuge/bauraum.py
blender -b --factory-startup -P werkzeuge/vorschau.py -- --nur-rahmen
~~~

Die Originalfotos, fremde Referenzteile und Arbeitsdateien unter lokal/ sowie die gespeicherten Bestellseiten mit ihren Ressourcen sind per .gitignore ausgeschlossen. Ein vollständiges ZIP des Arbeitsordners würde private Daten enthalten. Für die Weitergabe nur die bereinigten Projektdateien verwenden.
