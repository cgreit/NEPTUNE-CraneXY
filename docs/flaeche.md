# 420 × 420 mm mit dem Flachbandkopf

**Einbauprüfung 04b.** Bei 443 und 444 mm zwischen den Innenkanten der oberen Y-Profile erreicht der Modellkopf jeweils alle neun geprüften Düsenpositionen. Die breite Baugruppe fährt über den Y-Schienen. Für die endgültige Auslegung fehlen noch die reale Lüfterhaube, der Kabelbogen, Riemen und Klemmen, die genaue Montage der Y-Schienen, Anschläge und das Bohrbild. Die Variante dient der Maßprüfung. Sie ist keine Druck-, Bohr- oder Betriebsfreigabe.

![Bemaßter Schnitt am rechten Druckfeldrand](bilder/Rand420.svg)

## Welche Maße die Breite bestimmen

Die obere Öffnung und der freie Abstand zwischen den seitlichen Z-Wagen sind getrennt erfasst. Das Gehäuse bleibt 520 mm breit, die Z-Wagen haben 444 mm lichte Weite. Gespeichert ist die engere obere Öffnung von 443 mm. Die zweite Rechnung mit 444 mm ändert im Speicher nur die obere Öffnung und die davon abhängigen Teile.

| Obere Öffnung | Bett bis Profil je Seite in X | Düsenachse am Rand bis Profil in X | Schienenmitten* | Außenbreite oben* |
| ---: | ---: | ---: | ---: | ---: |
| 443 mm | 6,5 mm | 11,5 mm | 483 mm | 523 mm |
| 444 mm | 7 mm | 12 mm | 484 mm | 524 mm |

\* Das Modell setzt zwei 40 mm breite Y-Profile mit jeweils mittig montierter Schiene voraus. Bei einem 520 mm langen X-Profil bleiben über den 34 mm breiten Sätteln außen nur 1,5 bzw. 1 mm Überstand. Vor den Halterbohrungen den wirklichen Abstand der Schienenmitten und die Länge des X-Profils prüfen. Die Außenmaße sind Rechenwerte und keine Zuschnittmaße.

Beide Rechnungen setzen parallele Schienen und ein zentriertes Bett voraus. Falls die 443 und 444 mm an unterschiedlichen Stellen entlang der Y-Achse gemessen wurden, vor dem Festziehen den Schienenabstand vorn, mittig und hinten an denselben Bezugskanten kontrollieren. Die Rechnung mit zwei gleichmäßigen Öffnungen prüft keine Schrägstellung. Die modellierten Originalsäulen lassen der Bettplatte weiter unten nur 4 mm je Seite.

## Welches Kopfmodell verwendet wurde

[N4 Max and Plus PrintHead v1 von Shadow-_-Dancer](https://www.printables.com/model/783265-elegoo-neptune-4-maxplus-extruder-and-hotend-assem/files) ist ein Community-Modell. Es basiert auf der Neptune-4-Pro-Baugruppe von OrzOrzOrz. Der Autor hat Hotend, Heatbreak und Sondenlage für Max und Plus angepasst. [ELEGOO führt zwei Steckervarianten](https://us.elegoo.com/products/assembled-extruder-kit-for-neptune-4-plus-4-max). Für diesen Drucker ist die Flachbandversion bestätigt.

Die STEP-Datei vom 13.03.2024 enthält 16 gültige Festkörper. Dazu gehören die 20-polige Steckverbindung, die Platine, der Motor, der Kühlkörper, die Düse, der Heizblock, die LED und der Seriensensor. Die Außenhaube, die vollständigen Lüfterkanäle und der Kabelbogen fehlen. Das unvollständige Modell misst mit Originalsensor etwa 56 × 64,2 × 100 mm, ohne ihn 51 × 53,5 × 100 mm. Aus diesen Maßen folgt keine Gesamtbreite des betriebsfertigen Kopfs.

Im lokalen Entwurf entfällt nur Körper 14, der ursprüngliche Nivelliersensor. Die übrigen 15 Körper sind verschoben und neu eingefärbt. Nach dem Wiederöffnen wurden Volumen und Schwerpunkt mit der Quelle verglichen. An der Platine, dem 20-poligen Stecker und dem Gehäuse liegen bereits im Ausgangsmodell drei kleine interne Überschneidungen vor. Die Geometrie ist für den Bauraum hilfreich. Bohrbild, Steckerfreiraum und Befestigung müssen am Original überprüft werden.

**Lizenz des Fremdmodells und seiner Bearbeitung** ist [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Die lokale Baugruppe und ihre Ansichten enthalten die Bearbeitung. Bei Weitergabe Quelle, Urheber, Lizenz und Änderungsvermerk mitgeben und die nichtkommerzielle Beschränkung beachten. Das neutrale Projektarchiv enthält nur die eigenen Skripte und Quellenverweise zu dieser Variante.

## Warum der Kopf jetzt über die Seiten kommt

Das 430-mm-Bett lässt bei 420 mm zentriertem Druckfeld 5 mm Rand je Seite. Am Druckfeldrand reichen 11,5 bis 12 mm seitlicher Platz für den 51 mm breiten Grundkörper auf Höhe der Profile nicht aus. Deshalb sitzt der Kopf höher.

**Bezug für den noch verstellbaren Aufbau.** Als lokale Null dient die Oberkante des seitlichen Y-Profils. Die Y-Schiene endet im Modell bei +15 mm, die Oberseite des Y-Wagens bei +28 mm. Die Düsenspitze liegt bei +23 mm und die X-Wagenmitte bei +58 mm. Der absolute Wert 700 mm gilt nur bei H = 677 mm. Die ungefähre Flucht der Gehäusevorderkante mit dem vorderen Profil bleibt eine Annahme. Der vordere Abstand von 5 mm zur Prüfhülle hängt davon ab.

| Maß in mm, ab Gehäusedeckel | Vorstudie 02 | Variante 420 |
| --- | ---: | ---: |
| Y-Profil oben, gemessen | 677 | 677 |
| Y-Schiene oben, 15 mm angenommen | 692 | 692 |
| Oberseite des Y-Wagens, 28 mm angenommen | 705 | 705 |
| Abstand zwischen Y-Wagen und X-Profil | 0 | 20 |
| Mitte X-Wagen | 715 | 735 |
| Abstand X-Wagenmitte bis zur Düse nach unten | 89 | 35 |
| Düsenspitze und Bettoberfläche bei erster Berührung | 626 | **700** |
| Unterkante der drei Z-Schienen | 0 | 48 |
| Bettoberfläche über Z-Wagenmitte | 65 | 90 |
| Düse vor X-Profilmitte in Y | 75 | 80 |

Alle Änderungen in der rechten Spalte sind zu erprobende Maße. Der ursprüngliche Abstand von 89 mm war geschätzt. Die Düse im Entwurf liegt **8 mm über der Y-Schiene**. Gegenüber Studie 02 steigt die Düsenhöhe um 74 mm. Die 20-mm-Sockel tragen dazu einen Teil bei. Weitere 54 mm kommen aus der höheren Position des Kopfs an der neu zu konstruierenden Wechselplatte. Der Y-Wagen liegt höher als die Düsenspitze und hinter ihr. Sein Platzbedarf wird separat geprüft.

**Konsequenz für das Bett.** Die Schienen lassen sich nur dann um 48 mm höher setzen, wenn Befestigung und Enden frei sind. Sie enden dann bei 648 mm. Ein 58 mm hoher Wagen mit Mitte bei 610 mm endet bei 639 mm. Oben bleiben 9 mm Schienenreserve. Die in der Platte liegenden Auflagepunkte sind im Modell mit 29 mm hohen Platzhaltern dargestellt. Für einen steifen Aufbau kurze abgestützte Verbindungen mit gesicherten Gelenken konstruieren. Bei einer Bettoberseite von 220 bis 700 mm liegen die Wagenmitten bei 130 bis 610 mm. Das entspricht rechnerisch 480 mm Hub. Endschalter, Reserve zum Ausrichten, Führungslängen, Mutter, Last und Leitungen sind am Gerät zu prüfen.

## Prüfergebnisse und reale Engstellen

Der Ursprung liegt mittig an der vorderen Deckelkante, positive Y-Richtung zur LED. Diese Koordinaten dienen dem CAD. Die 420-mm-Druckfläche reicht in X von −210 bis +210 und in Y von 75 bis 495. Die Brücke fährt von Y = 155 bis 575. Bei einer angenommenen Y-Schiene von 20 bis 620 und einer Y-Wagenlänge von 61,4 bleiben am hinteren Ende rechnerisch 14,3 mm.

- Der Quadervergleich berücksichtigt die gemeinsame Fahrt der X- und Y-Baugruppen über die Bewegungsintervalle. 26 bewegte Paare mit überlappenden Hüllquadern wurden zusätzlich an Anfang, Mitte und Ende geprüft. Dazu gehören Führungen, Spindeln und die beiden alten Lagerlaschen.
- Der Modellkopf wurde außerdem bei Bettkontakt an neun Positionen pro Öffnungsweite geprüft. X = −210, 0, +210 wurde jeweils mit Y = 75, 285, 495 kombiniert. Dabei traten in den 18 Prüfungen keine weiteren Volumenüberschneidungen auf. Die Spitze darf die Druckfläche berühren. Die Prüfung deckt keine Toleranzen, Schwingungen oder Verformungen ab.
- Die alte Spindelhalterung kommt der hinteren Y-Wagenkappe bei maximaler Tiefe auf **3 mm** nahe. Eine schräg gebogene Lasche oder ein vorstehender Schraubenkopf kann diese Reserve verbrauchen. Zuerst bei von Hand bewegter, gesicherter Achse messen.
- Der X-Wagen hat nominell 5 mm Luft zum modellierten Sattel. Riemenklemmen und Schraubenköpfe sind noch nicht berücksichtigt.
- Eine zusätzliche Prüfhülle von 90 mm Breite, 40 mm vor und 15 mm hinter der Düse, von 1 bis 100 mm oberhalb der Düsenspitze, bleibt 5 mm vom vorderen oberen Querprofil und 9 mm von der Y-Schiene entfernt. Dies ist ein Testmaß für den Rahmen. Die Haube ist weder vermessen noch auf die neue Wechselplatte abgestimmt. Das Flachbandkabel kann weiter ausladen.
- Die rosa Eddy-Hülle sitzt mittig mit der Unterseite 2,5 mm über der Düse. Zum Heizblock bleiben an der engsten Stelle nur **4,2 mm**. Freiraum zu Silikonsocke, Wärmeeintrag, Luftführung und metallische Umgebung prüfen. Vor einer Fertigung eine seitliche Position nahe der bisherigen Sonde mitprüfen. Die nominelle Gehäusemitte liegt 22,85 mm hinter der Düse. Nur die echte Spulenmitte ergibt den Klipper-Offset. Eine erreichbare Druckfläche garantiert keine gleich große Messfläche. Für die vordere Messreihe kann eine weiter vorfahrende Düse oder ein Randabstand nötig sein.

## Was zuerst am aufgebauten Rahmen messen

1. **Höhen mit demselben Bezug.** Die gemessene Y-Profiloberkante als Null verwenden. Oberseite Y-Schiene, Oberseite Y-Wagen und X-Wagenmitte messen. Die Schienenoberkante plus 8 mm markiert die Zielhöhe der Düse in diesem Entwurf. Den Kopf in dieser Lage mit einer provisorischen Lehre vor die Brücke halten. Auf die Befestigung zur Wechselplatte achten.
2. **Höhenweg des Betts.** Die höchste vollständig auf der Schiene geführte Z-Wagenmitte und die Position der Mutter auf der Spindel bestimmen. Ziel ist eine Mitte bei 610 mm über dem Deckel mit nutzbarer Reserve. Die erforderliche Trägerhöhe folgt aus Düsenhöhe minus erlaubter Wagenmittenhöhe. Die Annahmen 48 und 90 mm nur gemeinsam mit der realen Mechanik bewerten.
3. **Vorne und hinten.** Bei 80 mm Vorbau müssen die Y-Wagenmitten von 155 bis 575 mm kommen. Vorn Kabelbogen, Lüfterkanäle, Portal und Haube prüfen. Hinten die beiden alten Lagerlaschen prüfen. Bei ausgeschaltetem, kaltem Gerät die Z-Baugruppe gegen Absinken sichern.
4. **Druckfeld und Messfeld trennen.** Erst die vier Düsenpositionen mit befestigtem Kopf, Riemen, Klemmen, freiem Kabel und sicherem Höhenabstand prüfen. Dann die tatsächliche Lage der Eddy ermitteln und nur erreichbare Punkte auf der metallischen Platte als Mesh und für Z-Tilt wählen.

## BTT Pi V1.2 und Eddy Coil

Der Pi übernimmt Klipper. Die drei Z-Treiber sollen gemeinsam auf dem großen BTT-Board bleiben. Bei einem getrennten Sensorcontroller verlangt [Klipper für das Multi-MCU-Homing](https://www.klipper3d.org/Multi_MCU_Homing.html) geringe und stabile Latenzen sowie alle Motoren einer Achse auf derselben MCU.

Die [BTT-Dokumentation für Pi 1 und CB1](https://github.com/bigtreetech/CB1) beschreibt die Freigabe von I²C0 über das Overlay i2c0. In einem dazu passenden Image wird der Benutzerbus als /dev/i2c-0 auf PI5/PI6 bereitgestellt. Die Namen bezeichnen SoC-Signale. Die tatsächliche Pinbelegung am Stecker und das installierte Image müssen bestätigt sein. [Klipper kann auf Linux eine zusätzliche MCU verwenden](https://www.klipper3d.org/RPi_microcontroller.html). Der [Linux-Treiber](https://github.com/Klipper3d/klipper/blob/master/src/linux/i2c.c) bezeichnet Bus 0 als i2c.0 und überlässt die Geschwindigkeit dem Kernel. Der [LDC1612-Treiber](https://github.com/Klipper3d/klipper/blob/master/klippy/extras/ldc1612.py) setzt standardmäßig 400 kHz an. Die Raspberry-Pi-spezifischen Einrichtungsschritte lassen sich nicht unverändert auf den BTT Pi übertragen.

**Empfehlung für die Verkabelung.** Zuerst prüfen, ob die Ausi-Platine tatsächlich dem [BTT-Coil-Typ](https://neo.bttwiki.com/en/docs/accessories-docs/sensor/eddy/) entspricht. BTT nennt für seine Coil ein 15-cm-I²C-Kabel zum Toolboard und keine integrierte Temperaturkompensation. Bei einem 420er Quadrat ist der größte Abstand zu einem festen Punkt selbst bei idealer Platzierung mindestens 297 mm. Der Kabelbogen kommt hinzu. Das mitgelieferte kurze Kabel wäre dafür zu kurz.

Für einen Test am Tisch kommt der Pi nach Bestätigung von Modul, Versorgung, Pegeln, Pull-ups und Bus infrage. Im bewegten Drucker ist eine kleine kompatible Klipper-MCU mit USB oder CAN nahe der Sonde und kurzer I²C-Strecke vorzuziehen. Die 20-polige Steckerform belegt keinen I²C-Bus. Keine unbestätigten Pins verbinden. Vor einem Einsatz als alleiniger Z-Sensor muss die [Eddy-Kalibrierung](https://www.klipper3d.org/Eddy_Probe.html) kalt und warm geprüft werden. Der Pi wurde nicht angeschlossen oder konfiguriert.

## Dateien und Wiederaufbau

In der FreeCAD-Tabelle steuert **ObenLicht** die gemessene Profilöffnung, **LichteWeite** den Abstand der Z-Wagen. **Hinten** verschiebt die Y-Profile in der Höhe. **LuftY** gibt die gewünschte Düsenhöhe über der Y-Schiene vor. Die Höhe der Brückensockel und der Zielwert für die Unterkante der Z-Schienen folgen daraus. Der Querschnitt der Schiene und die Wagenhöhe sind im Generator mit 15 und 28 mm modelliert. Bei abweichenden realen Bauteilen müssen Geometrie und Maßformeln gemeinsam angepasst werden. Eine geänderte Tabelle verlangt eine neue Prüfung.

Im lokalen Ordner lokal/420 liegen das unveränderte N4Max.step, die neue FreeCAD- und STEP-Baugruppe, die Bilder und das Prüfprotokoll. Die türkisfarbene Linie in den Ansichten markiert die Druckfläche 5 mm innerhalb der Außenkante. Die gerenderten Ansichten zeigen die Düse am rechten Rand mit 12 mm Abstand zum Bett. In FreeCAD öffnet die Datei in der Mitte. In der Maßtabelle steuert Schlitten die X-Lage, Bruecke die Y-Lage des Profils und BettZ die Oberseite.

Für einen Neuaufbau die verlinkte STEP-Datei in der Version vom 13.03.2024 unter lokal/420/N4Max.step ablegen. Der Generator prüft die Dateisignatur, damit die Nummer des auszulassenden Seriensensors eindeutig bleibt. Die Skripte verwenden die gleichen Systemvoraussetzungen wie die Vorstudie.

~~~bash
bash werkzeuge/flaeche_bauen.sh
PYTHONPATH=/usr/lib/freecad/lib python3 -m werkzeuge.fahrweg
blender -b --factory-startup --threads 9 -P werkzeuge/ansicht420.py
~~~
