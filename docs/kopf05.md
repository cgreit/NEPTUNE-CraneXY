# CraneXY 05 · Wechselbarer Kopf

**Jetzt drucken** · [Platte A mit vier Maßproben](../druck/A_Druckplatte.3mf) · [Anleitung und Einzeldateien](../druck/README.md)

Kopf, Wagenplatte und Kanäle sind ein CAD-Entwurf. Die einzige Druckvorlage des neuen Kopfes ist die lose Sichtprobe 04. Keine STEP-Kontur als Halter drucken, bohren oder unter Last verwenden.

## Nächster Abgleich am Tisch

| Teil | Benötigter Abgleich |
| --- | --- |
| Micro Swiss | Artikelnummer, Foto des kompletten Teils neben einem Lineal und Ansicht der Befestigungsseite. Ist das Teil bereits am Förderer montiert, die Düsenlage E und F mitmessen. |
| X-Wagen und Kopf | Lehre 01 oder 01b vergleichen. Lochmitten am X-Wagen waagerecht und senkrecht messen. Die 04 mit Kerbe oben vor die drei Messingbuchsen halten. [B und C sowie den Auflageversatz prüfen](kopf.md). |
| Kühlung und Sonde | Je ein Foto der Lüfterbeschriftung und der Ausi Eddy Coil samt Stecker mit Maßstab. Gehäusedicke, Auslass und Lochmitten an den Gebläsen erfassen. |

Für den Vergleich genügt der stromlose, abgekühlte Aufbau. Die Platine und Stecker dürfen durch die Schablone keine Kraft aufnehmen. Die beiden oberen Buchsen liegen bei den Platinenöffnungen. Die untere Buchse sitzt mittig zwischen den beiden Hotendschrauben. Die Fotos enthalten keinen Maßstab.

## Was weiterverwendet wird

Der Entwurf übernimmt den Förderer mit Motor, die Kopfplatine, den Flachbandstecker und die Buchsen als Referenz. Die Originalhaube, der alte Näherungssensor und das alte Hotend sind aus dem Entwurf entfernt. Eine Ersatz-LED und eine Zugentlastung sind noch offen. Die obere Aussparung soll den Stecker freihalten. Den Hebelweg, das Filament und die Leitungsbögen mit eingestecktem, stromlosem Kabel prüfen.

[Micro Swiss führt das FlowTech M3108 für Neptune 4 Plus und Max](https://store.micro-swiss.com/products/flowtech-hotend-for-elegoo-neptune-4-plus-4-max-1). Die [Anleitung](https://3d.nice-cdn.com/upload/file/M3108_Installation_Instructions.pdf) unterscheidet zwei M3 für die Haube, drei rückseitige M3 für den Kopf und zwei M3 für das Hotend. Das Kit verwendet seinen eigenen Kühlkörper und den mitgelieferten PTFE-Abschnitt. **Die Identität des vorhandenen Micro-Swiss-Teils ist offen.** Die zylindrische Heizzone mit Ø 21 mm, der Kühlkörper und die Düsenspitze im CAD sind eigene, vereinfachte Annahmen. Aus der Herstellerangabe zur Düsenhöhe folgen keine Außenmaße oder Steckerbelegungen.

### Aufbau von hinten nach vorn

1. **Blaue Wagenplatte.** Die Hauptbaugruppe verwendet 26 × 26 mm als [HGH15CA-Referenz](https://www.hiwin.de/de/Produkte/Profilschienenf%C3%BChrungen/Laufwagen/Kugelf%C3%BChrungen/Baureihe-HG-QH/HGH-QHH/HGH15CAZ0C/p/5-001621). Der groben Angabe von 27 mm entspricht eine zweite, separate Variante. Beide wurden mit M4-Prüfkörpern verglichen. Raster je Wagen und Gewindetiefe separat bestätigen. Keinesfalls M4 × 12 durch die 4-mm-Lehre ins Gewinde drehen.
2. **Eddy am festen Teil des X-Wagens.** Das Distanzstück hält die Sonde links hinter der Düse. Sie bleibt beim Abnehmen des Kopfmoduls am Wagen. Die Schrauben sind mit abgenommenem Modul von vorn erreichbar. Die absolute Z-Lage zu jeder eingesetzten Düse muss neu geprüft werden.
3. **Zwei Stege und ein abnehmbarer Träger.** Vier Verschraubungen von hinten sind oberhalb der X-Brücke vorgesehen. Die Kopfseite hat drei Anlagehülsen. Vor der Montage die tatsächlichen Metallauflagen und den Rücksprung jeder Buchse bestimmen. Die Hülsenlänge ist Platzhalter. Kraftschluss und wiederholgenaue Lage erfordern eine definierte Anlage, etwa mit Passstift und zweiter, quer entlasteter Führung. Die Schrauben allein gewährleisten keine reproduzierbare Düsenlage.
4. **Drei Luftwege.** Der vordere Lüfter bläst über einen ansteigenden Kanal auf den Kühlkörper. Die zwei seitlichen Gebläse speisen spiegelbildliche, nach innen gerichtete Kanäle. Abmessungen von 30 × 10 und 40 × 10 mm sind Annahmen. Die Laschen und Seitenträger zeigen die Anbindung. Lüfterverschraubungen, Auslassübergang, Wandstärken im Knick, Schutz gegen Kabelkontakt und Temperaturfestigkeit sind vor der Fertigung auszulegen. Die Modellrotoren sind grafische Hilfen.

## Was geprüft wurde

Der Kopf verwendet die Düsenspitze als Ursprung. X zeigt von vorn gesehen nach rechts, Y zur hinteren LED und Z nach oben. Der Entwurf setzt die erhöhte Brücke aus [04b](flaeche.md) voraus. Die Spitze liegt bei H = 677 mm auf Z = 700 mm und 80 mm vor der Mitte des X-Profils. Die Anlage am X-Wagen liegt 42 mm hinter der Spitze. Die Geometrie des Kopfs ist über [kopf05.toml](../daten/kopf05.toml) und den Generator definiert.

| Prüfung | Ergebnis im CAD |
| --- | --- |
| FreeCAD, STEP und Wiederimport | 39 Festkörper am Kopf, 129 im Rahmen. 12 aus dem Referenzmodell. Keine neuen Überdeckungen. |
| 443 und 444 mm obere Öffnung | Für beide parallelen Einstellungen keine Durchdringung der bewegten Kopfhüllen mit dem Rest des Modells. Zusätzlich jeweils vier Ecken, vier Kantenmitten und Mitte mit Volumenkörpern geprüft. |
| Abstände nach unten | Luftkanäle 1,8 mm und Eddy 2,5 mm über der Düsenspitze. Im Modell mindestens 9,8 mm vom neuen Kopf zur Y-Schiene. |
| Abstand zur angenommenen Heizzone | Luftführung zum Kühlkörper 4,0 mm, seitliche Kanäle je 4,5 mm, Sensor ca. 9,9 mm. Keine thermische Freigabe. |
| Engstelle hinten | Bei Y = 495 mm nur 3 mm zwischen Y-Wagenkappe und altem Spindelhalter. Schraubenköpfe, Kabel und Endanschläge vor Ort einbeziehen. |
| Montage und Kanäle | Vier Werkzeughüllen Ø 6,4 × 90 mm in Mittelstellung frei. Prüfzylinder Ø 2 mm folgen den drei Kanalmitten. Förderleistung und Strömung sind offen. |

Drei Überschneidungen zwischen Förderergehäuse, Steckverbinder und Platine stammen schon aus dem Community-Modell. Die beiden oberen runden Ausschnitte darin haben 15 mm Mittenabstand. Die untere Gewindeachse fehlt im STEP. 25,5 mm Höhe bis zur oberen Reihe sind aus der Höhe benachbarter Schrauben abgeleitet. Die zugehörigen Werte B, C und F sind keine Bohrmaße.

**Druckfeld und Messfeld.** Aus der [BTT-Zeichnung](https://github.com/bigtreetech/Eddy/blob/master/Images/dimensions.jpg) ergibt sich für die gezeichnete Orientierung der Spule X = −25 und Y = +19,67 mm zur Düse. Bei einem Düsenweg von 0 bis 420 mm, gemessen ab der linken vorderen Druckfeldecke, erreicht die Spule im Druckfeld rechnerisch X von 0 bis 395 und Y von 19,67 bis 420 mm. Das lässt die Druckfläche der Düse unverändert. Der reale Sensor ist eine **Ausi Eddy Coil V1.0**. Die Lage der Spule, der erforderliche Randabstand zur metallischen Platte und die Einbauhöhe müssen an genau diesem Modul bestätigt werden. Diese Rechnung ist keine Klipper-Konfiguration.

**Offene Punkte vor dem Betrieb.** Kabel und Zugentlastung, Riemen und Klemmen, Lüfteranschlüsse, reale Schraubenköpfe, Schienenenden, Steifigkeit, Lastwechsel und Wärme fehlen in der Freigabe. Vor dem Motorbetrieb den stromlosen Aufbau mit Abstand zum Bett von Hand durchfahren. Keine unbekannten Stecker anhand der Kabelfarbe anschließen. Versorgung, Signalpegel, Temperaturfühler, Schutzabschaltungen und Kühlung separat prüfen. Keine Referenzfahrt mit unbestätigter Sonde. Zum geplanten BTT Pi siehe [Elektrik in 04b](flaeche.md).

## Dateien und Wiederaufbau

Die lokale Baugruppe und ihre Ansichten enthalten Auszüge des [N4 Max and Plus PrintHead v1 von Shadow-_-Dancer nach OrzOrzOrz](https://www.printables.com/model/783265-elegoo-neptune-4-maxplus-extruder-and-hotend-assem/files), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Aus Version 13.03.2024 wurden die Festkörper 0, 1 und 4 bis 13 ausgewählt, neu eingefärbt und im Rahmen positioniert. Die übrigen Körper wurden ausgelassen. Bei Weitergabe Namensnennung, Quellen, Lizenz und Änderungen beibehalten, nur nichtkommerziell verwenden. Die Fotos und diese abgeleiteten Dateien bleiben lokal.

Zuerst 04b wie in [der Anleitung](flaeche.md) erzeugen. Danach im Projektverzeichnis ausführen.

~~~bash
export PYTHONPATH=/usr/lib/freecad/lib
python3 werkzeuge/wagenvergleich.py
python3 werkzeuge/sichtlehre.py
python3 werkzeuge/druckstart.py
bash werkzeuge/kopf05_bauen.sh
python3 -m werkzeuge.pruefe_kopf05 > lokal/05/kopf/Pruefbericht.txt
blender -b --factory-startup --threads 8 -P werkzeuge/ansicht05.py
blender -b --factory-startup --threads 8 -P werkzeuge/ansicht05.py -- --rahmen
~~~

In lokal/05/kopf liegen der Einzelkopf 05_Kopf, der Gesamteinbau 05_Rahmen und die zwei alternativen Plattensätze. Die Gesamtdarstellung startet hinten rechts mit 12 mm Abstand zum Bett. In FreeCAD steuert Schlitten die X-Lage und Bruecke die Y-Lage des Profils. Mit Schlitten = 0 und Bruecke = 365 mm steht die Düse mittig. Das türkisfarbene Rechteck der gerenderten Rahmenbilder zeigt das Druckfeld. Orange markiert den alten Halter, Pink die rechte hintere Wagenkappe und die Eddy. Darstellungsfarben im STEP können abweichen. Die Parameter für die Sonde in der Rahmentabelle dienen nur der Anzeige.
