# CraneXY 08 · Z-Motoren direkt an den Profilen

**Mit der [Papierschablone](output/pdf/CraneXY_Z_Messblatt.pdf) anfangen.** Auf A4 bei 100 % ausdrucken und die 50-mm-Linie kontrollieren. Seite 1 zeigt beide Positionen in Originalgröße. Auf Seite 2 stehen die Prüfmaße zur Plattenwahl. Nur stromlos und kalt anpassen. Bett und Brücke unabhängig abstützen.

![Links die Gabel an einer Seitensäule, rechts der Halter am vorderen rechten Pfosten. Profil- und Schienenabschnitte gekürzt.](Profilanschluss.png)

Links ist die rechte Seitensäule zu sehen. Die zweite Seite ist gespiegelt. Rechts ist der Frontpfosten mit der Schiene auf seiner Rückseite zu sehen. Die orange markierten Schraubenköpfe zeigen die Anbindung ans Profil. Im Bild sind Profile und Wellen oben abgeschnitten. Die Kupplungen sind vereinfachte Platzhalter.

## Einmal drucken

| Auswahl nach Maßvergleich | Inhalt | ASA im Test | Zeit im Test |
|---|---|---:|---:|
| [A · nur Z](Platten/A_Z9_Profil_Passprobe.3mf) | 3 Profilhalter, 3 Wagenkonsolen, 3 Distanzringe | 415 g | 15 h 47 min |
| [B · komplette Platte](Platten/B_Alles31_statt_A_und_22.3mf) | Dieselben 9 und die bisherigen 22 Teile | 921 g | 36 h 01 min |

**Entweder A und später die bisherige 22er-Platte oder einmal B.** Wer A gedruckt hat, lässt B aus. Die vier vorhandenen Proben und beide Rasterlehren sind in keiner der beiden Platten enthalten. Die alten Deckelfüße aus 06 entfallen. B enthält zusätzlich zwei Y-Sättel, zwei Arme mit Deckeln, zwei Heckhalter mit Deckeln, vier Türme, zwei Klemmträger und zwei Backen, eine X-Wagenplatte, die Eddy-Unterlage und zwei Stege. Der Inhalt wurde mit den Netzen der ursprünglichen 22er-Platte verglichen.

Die beiden **XY-Motorwinkel mit ihren vier Beilagen** werden nach der oberen Weite aus [07](../07/README.md) gewählt. Sie fehlen bewusst auf beiden Platten. 443 oder 444 mm sind dafür entscheidend. Auch die weiteren Kopfvarianten bleiben separat. Die beiden neuen BZ-3D-Rollentypen ändern die Hülsenlängen und den Prüfraum. Die Aufnahmen der 22 Teile bleiben gleich.

**K2 Plus · 350 × 350 mm.** Als Geometrie in Millimetern öffnen, 100 %, Lage beibehalten, schichtweise drucken. Keine automatische Anordnung. 0,4-mm-Düse, 0,20 mm einschließlich erster Lage, 6 Wände, je 6 obere und untere Schichten, 40 % Gyroid. Test ohne Brim und Stützen. Kalibriertes ASA-Profil und wirksame Abluft verwenden. A hat mindestens 10,5 mm Abstand zwischen Bauteilen und 24 mm zum Rand. B hat 5,5 und 9 mm. Für B eine volle Spule mit Reserve vorsehen, Startlinie, Sperrflächen und tatsächlichen Verbrauch im eigenen Slicer prüfen. Bei Verzug oder notwendigem Brim Teile trennen. Beide 3MF sind in OrcaSlicer ohne Warnung durchgelaufen. Das ist ein virtueller Test.

## Welche Maße entscheiden

| Am Aufbau messen | Annahme der Platte A und des Z-Anteils von B |
|---|---|
| Alle drei Z-Wagen | **26 × 26 mm an allen drei Wagen bestätigt** (Lehre ohne Kerben). M4-Gewinde, Einschraubtiefe und 28 mm von Profilfläche bis Wagenanlage prüfen. Schiene seitlich mittig, vorn 20 mm von der rechten Außenkante. |
| Beide Originalsäulen | 40 breit, 20 tief. Auf beiden schmalen Flächen eine freie Nut, Mitte jeweils 10 mm von vorn. Gabelweite 40,4 mm. Montagefläche bis mindestens 45 mm über dem Deckel frei. |
| Pfosten vorn rechts | 40 breit, 20 tief. Vorne zwei zugängliche Nuten, 10 und 30 mm von rechts. Der Halter ragt 9 mm vor, dazu kommen Schraubenköpfe und Werkzeug. Wagen zeigt nach hinten zur LED. |
| Jede T8-Mutter | Vier Bohrungen auf Lochkreis 16 mm, gegenüberliegende Mitten 16 mm. Flansch Ø 22 × 4 und Hals Ø 10 × 11. Hals nach unten. Die flache Lehre prüft nur das Bohrbild. |
| Drei gleiche 42-34 | Gehäusetiefe 34, Lochbild 31 × 31, Bund Ø 22, freie Welle Ø 5 × 15 ab Stirnfläche. Keine fest montierten Ritzel. Kupplung als Ø 19 × 25 mit 5/8-Bohrung angenommen. |
| Schienen und Spindeln | Unterkante der 600-mm-Schiene im Modell 48 mm über Deckel. Oben darf weder der Wagen auslaufen noch eine Spindel anschlagen. Kupplungslänge, Einstecktiefen, freien Raum und identischen Vorschub aller drei T8 prüfen. |

Für **B oder die bisherige 22** zusätzlich die Y-Mitten, Profilquerschnitte, Wagenhöhe und hinteren Laschen nach [07](../07/README.md) prüfen. Die obere Innenweite vorn, in der Mitte und hinten aufnehmen. Bei durchgehend 443/444 und Außennut sind es 503/504 zwischen den Schienenmitten. Weitere Annahmen sind X 20 × 20 und Y 40 × 20, jeweils 28 mm Aufbau, 2GT mit 9 mm Breite und etwa 1,3 mm einschließlich Zahn, M3-Einsätze für Pilot Ø 4,1 und Eddy mit 10,5 mm Raster sowie 10,9 mm von der Oberkante zur Lochachse. An der Eddy sind nur 5 mm tiefe Sacklöcher vorhanden. [Details zu Einsätzen, Ausführung und Sensor](../06/README.md). Die neue Rollenlieferung kann später geprüft werden.

## Montage am Profil

1. **Passung der Halter.** Die seitlichen Gabeln liegen vor den Säulen, die offene Seite zeigt zur LED. Pro Gabel zwei M5 je Seite, vorn vier M5 von vorne. Schraubenmitten 13 und 34 mm über dem Deckel. Insgesamt 12 passende M5-Nutensteine, Scheiben und Schrauben. Die seitlichen Wangen sind 9,8 mm stark, vorne 9 mm. Hinzu kommen Scheibe, nötiger Ausgleich und der nutzbare Eingriff im Stein. Gewindelänge so wählen, dass die Schraube vor dem Nutgrund klemmt. Das nominelle Spiel von 0,2 mm je Gabelfläche mit passenden planen Metallbeilagen schließen. Die Gabel spannungsfrei montieren.
2. **Motoren.** Zuerst außerhalb der Maschine einen Motor samt Kupplung in einen Halter einpassen. Durch den 8-mm-Flansch mit Ø 25 Durchlass gehen je vier M3, insgesamt zwölf. M3 × 12 ergibt ohne Scheibe rechnerisch 4 mm Eingriff. Zulässige Gewindetiefe und Kopfgröße überprüfen. Kupplung vor Montage der Spindel zugänglich halten. Die Stecker seitlich nach vorn und am Frontmotor zur freien Rückseite orientieren. Freiraum für Stecker und Biegeradius am echten Motor prüfen. Die Motoren stehen aufrecht mit der Welle nach oben. Der Deckel soll frei bleiben.
3. **Flucht.** Die Seitenwellen liegen relativ zur jeweiligen Wagenanlage 30 mm nach vorne und 1 mm zur Bettmitte. Vorn liegt die Welle 62 mm links und 18 mm vor der Mitte der Wagenanlage. Die beiden seitlichen Achsen liegen bei X ±238 und Y 315, die vordere bei X 178 und Y 30. Nullpunkt ist die Mitte der vorderen Deckelkante, Y wächst zur LED. Welle und Mutter an mehreren Höhen mit unabhängig gesichertem Wagen ausrichten. Bei Versatz die Geometrie korrigieren. Kein Zwang über die Kupplung.
4. **Höhe.** Motorunterkante 3 mm über dem Deckel, Motorstirn 37, Flanschoberseite 45. Kupplungsmodell von 40,5 bis 65,5. Die T8 reicht von 53,5 bis 653,5. Bis zum oberen Profil bei 657 bleiben seitlich nur 3,5 mm. Ein weiterer Millimeter unter dem Motor verbraucht oben einen Millimeter. Mögliche Abweichungen von Welle und Klemmzonen direkt messen. Ein 42-40 würde bei gleicher Lage oben 2,5 mm überstehen.
5. **Konsole und Ring.** [Wagenkonsolen 26 aus 06](../06/Z) mit 12 M4 durch 8 mm Wand anpassen. Je vier M3 pro T8-Mutter durch 12 mm Konsole plus 4 mm Flansch. Gewindeeingriff, Muttern, Kopffreiheit und kollisionsfreien Weg kontrollieren. Die drei Ringe Ø 20 × 15 sind Höhenlehren. Der Rahmenentwurf nutzt vier 2020 × 400 und misst außen 400 × 440. Die Ringe prüfen die Lage zwischen Konsolen und Träger.

## Was bis zum belasteten Bett fehlt

Die Profilbefestigung leitet die Kräfte in die Säulen. Für die spätere Maschine sind ein metallischer Anschlag gegen Abrutschen und ein belegter axialer Lastpfad der Spindeln nötig. Motorlager und Kupplungen sind dafür noch ungeprüft. Ein separates Festlager erfordert eine neue Höhenrechnung. Die Spindeln oben nicht mit starr versetzten Lagern verspannen.

Die drei Auflagepunkte liegen bei (−190, 376), (+190, 376) und (+166, 75). Selbst bei mittiger Last ergibt das idealisiert rund **48 % links, 22 % rechts und 30 % vorn**. Die Last verteilt sich ungleich. Zum Auslegen fehlen die Masse des vollständigen bewegten Betts samt Profilrahmen, das Befestigungslochbild relativ zu zwei Bettkanten, die vorhandenen Lager und die größte vorgesehene Druckteilmasse. Die Auflagen benötigen Kippspiel, Wärmeausgleich und Abhebesicherung. Erst nach dieser Auslegung, Lastprüfung, mechanischer Fangsicherung und festen Endanschlägen belasten. Bis dahin keine Motorfahrt und kein Heizen.

### Prüfstand und Dateien

Die neue Z-Geometrie wurde an beiden Rahmenweiten gegen die übrige Baugruppe und die bewegten Gruppen an ausgewählten Stellungen geprüft. Die 3-mm-Bodenfreiheit, Achsgleichheit, 42,5-mm-Motorhülle und ein gerader Zugang Ø 12 × 70 zu den M5 wurden modellseitig geprüft. Keine neue Volumenüberschneidung in den Tests. Die reale Nutgeometrie, Nutensteine, Lasten, Kabel, Wärme und Materialkriechen sind damit nicht nachgewiesen. Die drei bekannten internen Überdeckungen im importierten Referenzkopf bestehen fort.

Die Modelle in `lokal/08/CAD` enthalten jeweils 237 Festkörper. STEP und FCStd wurden erneut geöffnet und verglichen. Den Ursprung der lokal verwendeten Kopfgeometrie und die CC-BY-NC-4.0-Angabe enthält [07](../07/README.md). Im öffentlichen Ordner liegen nur eigene Teile. Für die Umlenkrollen gilt der [aktuelle 9-mm-Riemenplan](../07/Riemenplan.svg).

Erzeugung mit FreeCAD im Python-Suchpfad und lokaler 06-Baugruppe. Druckplattenprüfung mit NumPy und Shapely 2. Die Slicerprofile liegen außerhalb der 3MF.

```bash
python3 -m werkzeuge.profil08
PROFIL08=1 bash werkzeuge/bau07.sh
python3 -m werkzeuge.pruefe07
python3 -m werkzeuge.pruefe08
python3 -m werkzeuge.platten08
blender -b -P werkzeuge/ansicht08.py
```
