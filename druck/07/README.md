# NEPTUNE-CraneXY 07 · X, Y und die beiden Riemen

**Für die [31er-Platte aus 08](../08/README.md)** sind die ersten vier Platten 00 bis 03 bereits enthalten. Aus dieser Liste danach nur die passende 04 wählen. Die Hülsenmaße unten gelten für die BZ-3D-Rollen mit 13 mm Nennhöhe.

**Starte mit [00 · beide Sättel für 26 mm](Platten/00_Saettel_26.3mf).** Das ist die Verbindung vom linken und rechten Y-Wagen zum 540-mm-Querprofil. Die vorhandene Lehre **ohne Kerben** hat an X, beiden Y-Wagen und allen drei Z-Wagen gepasst. Die 27er-Lehre weglegen. Für den Kopf weiterhin die [Wagenplatte 26 aus 06](../06/Platten/03_Wagen_26.3mf) verwenden.

**Kalte Montageprobe.** Netz trennen, Bett und Brücke unabhängig gegen Fallen und Kippen sichern. Stromlos, kalt und zunächst ohne Riemenspannung prüfen. Keine Referenzfahrt. Erst die Führungen einzeln von Hand testen. Die Steifigkeit der Druckteile unter Last, die Lagerung und die Temperaturfestigkeit am Gerät sind offen. Keine Gehäusebohrungen aus dieser Studie übertragen.

## Welche Platten auf den Drucker kommen

| Reihenfolge | Teile pro Platte | ASA | Testzeit |
|---|---|---:|---:|
| [00 · Sättel 26](Platten/00_Saettel_26.3mf) | 2 Sättel, einer je Y-Wagen | 74,8 g | 3 h 18 |
| [01 · Klemmen](Platten/01_Klemmen.3mf) | 2 Träger und 2 gezahnte Backen für den Kopf 06 | 38,8 g | 1 h 47 |
| [02 · X-Arme](Platten/02_X_Arme.3mf) | 2 bewegliche Arme, 2 Türme, 2 Deckel | 118,8 g | 5 h 05 |
| [03 · Heck](Platten/03_Heck.3mf) | 2 feste Heckhalter, 2 Türme, 2 Heckdeckel | 245,0 g | 9 h 44 |
| [04 · 443](Platten/04_Motoren_443.3mf) **oder** [04 · 444](Platten/04_Motoren_444.3mf) | 2 Motorwinkel, 2 Pfostenbeilagen und 2 Heckdistanzen für die gewählte Weite | 239,8 / 235,5 g | 8 h 50 / 8 h 38 |
| [Optional · Schienen ausrichten](Platten/Optional_Ausrichtung.3mf) | 2 lose Lehren für 15-mm-Schiene und 10 mm Achsabstand zur Profilkante | 7,0 g | 29 min |

**Fünf Platten ergeben 24 Montageteile.** Die ersten drei benötigen zusammen 10 h 10 und rund 232 g. Alle fünf liegen bei 28 h 32 bis 28 h 44 und 713 bis 717 g. Eine Spule mit Reserve einplanen. Die große Heckplatte und die Motorwinkel erst nach dem Maßvergleich starten. Bei Bedarf [einzelne Antriebsteile](Antrieb), [Brückenteile](Bruecke) oder [Klemmen](Klemmen) laden. Der Turm ist viermal identisch.

Neutrale 3MF in Drucklage, Millimeter, 100 %, keine automatische Neuausrichtung. OrcaSlicer 2.5.3 hat alle sieben Platten ohne Warnung verarbeitet. Testprofil K2 Plus mit 0,4-mm-Düse, 0,20 mm, 6 Wänden, je 6 Boden- und Deckschichten, 40 % Gyroid, ohne Stützen und ohne Brim. Eigenes kalibriertes ASA-Profil mit wirksamer Abluft verwenden. Bei Verzug außen einen Rand ergänzen. Große Teile einzeln nachdrucken, falls die Auflageflächen kippeln. Zeiten sind Slicerwerte.

## Drei Entscheidungen vor den großen Drucken

**1 · Obere Weite.** Zwischen den Innenflächen der beiden oberen 40 × 20 gemessen, jeweils vorn, mittig und hinten. Das frühere Maß 444 zwischen den Z-Wagen ist ein anderes Maß. Bei 443 durchgehend Platte 04 in 443 wählen, bei 444 durchgehend die 444. Ändert sich der Abstand um 1 mm entlang Y, zuerst den Rahmen parallel stellen. Nicht mit verschieden dicken Platten einen schiefen Rahmen zusammenziehen.

| Innenmaß | Außenmaß oben | Dicke der Pfostenbeilage | Dicke der Heckdistanz | Y-Mitten bei Außennut |
|---:|---:|---:|---:|---:|
| 443 | 523 | 1,5 | 12,5 | 503 |
| 444 | 524 | 2,0 | 12,0 | 504 |

Die beiden Motorwinkel haben verschiedene Rückenstärken je nach Breite. Alle vier Beilagen liegen auf der gewählten Motorplatte. Istmaße der Auflagen prüfen. Für die spätere feste Montage plane, maßhaltige metallische Beilagen verwenden.

**2 · Y-Lage.** Die CAD-Dateien zeigen die **äußeren oberen Nuten** der 40 mm breit liegenden Y-Profile. Die Schienenmitte liegt je 10 mm von der Außenkante. Die inneren Nuten lassen bei 443 mm einen Wagen 0,5 mm ins angehobene 430er Bett ragen. Bei 444 bleibt rechnerisch kein Spiel. Deshalb die inneren Nuten auslassen.

- **Außennut** braucht hinten Platz. Die kurze, bislang nach vorn stehende Lasche am alten Spindelwinkel beginnt im Modell bei Y 602. Die Wagenkappe erreicht Y 605,7. Die CAD-Variante zeigt die Winkel links und rechts getauscht und um die Hochachse gedreht, mit der Lasche zur Rückseite. Nur übernehmen, wenn Lochbild, Auflage, LED, Lagersitz und die Funktion des Rahmens es zulassen. Die obere Wange für die geplante Diagonalstrebe bleibt unter der Profiloberkante, im Modell bis Z 676,5. Sie ist eine Platzreserve. Keinen vorhandenen tragenden Winkel kürzen.
- **Bereits fest montierte, mittige Schienen** mit 483 bzw. 484 mm Achsabstand können die gleichen Sättel verwenden. In dieser zweiten Prüfung bleiben alte Winkel und Wangen wie in 06. Die Sättel verschieben sich über die Nut des X-Profils. Eine mittige Befestigung braucht eine dafür vorhandene tragfähige Metallaufnahme. Zwischen zwei Nuten liegt nicht automatisch ein Gewinde. Bei fehlender Montagefläche oder störendem Winkel die Heckteile zurückstellen.

**3 · Antrieb.** Je ein baugleicher Motor 42-40, 31 × 31 Lochbild, Pilotbund Ø 22, freie Welle Ø 5, im Modell 20 mm lang. Das dickste Aggregat bleibt draußen. Nur Wellen mit genügend freiem Sitz und zugänglicher Klemmung verwenden. Die 20T-Scheibe muss für 9 mm Breite reichen. Ø 25 ist der Durchlass im Motorwinkel. Die Lage der Nabe und der Madenschraube mit der echten Welle zuerst am Tisch prüfen. Das Modell nimmt eine 5 mm lange Nabe zum Motor hin an.

## Option mit zwei 6-mm-Riemen

Je ein 2GT-Riemen auf A und B. Die 9-mm-Auslegung unten bleibt der Referenzstand. Bei identischer Teilung und 20T bleiben Übersetzung und Sollweg gleich. Pro Riemen ergeben sich in Mittelstellung rund 2,33 m inklusive Klemmenden. Erst am Aufbau ablängen.

Bei gleichem Aufbau und gleicher freier Länge hat der schmalere Riemen näherungsweise zwei Drittel der axialen Steifigkeit. Bei gleicher Zugkraft dehnt er sich damit etwa 50 % mehr. Das ist eine [Abschätzung für den Zugstrang](https://www.gates.com/content/dam/documents-library/whitepapers/timing-belt-theory-white-paper.pdf#page=13). Wie stark der Druckkopf schwingt, hängt auch von der bewegten Masse, den Haltern und der Beschleunigung ab.

**Vor dem Komplettdruck** zwei Motorritzel 20T, sechs gelagerte 20T und zwei gelagerte glatte Rollen mit Lauf-Ø 12 prüfen. Die Halter haben Ø-5-Achsen. Je Rollentyp Lagerbohrung, Höhe über die Innenringe, Borddurchmesser und freie Laufbreite messen. Die Hülsen unten gelten nur für die dort beschriebene Bauhöhe. Die Bänder mittig auf den bisherigen Ebenen führen. Die schmalere Auflage in den Backen und den seitlichen Lauf am echten Aufbau kalt prüfen. Die Z-Platte A bleibt unabhängig davon.

## Was zusätzlich gebraucht wird

Ein kleines seitliches Innensechskantloch an einer Nabe spricht für eine **Madenschraube**. Bei einer Antriebsscheibe klemmt sie das Rad auf der Motorwelle fest. Bei einer Umlenkrolle kann man den Lagerinnenring festhalten und den Außenkörper unabhängig drehen. Eine blanke Bohrung ohne Lager darf nicht auf einer feststehenden Schraube laufen. Von den acht TUZUK-Rädern werden zwei passende als Antrieb gebraucht. Die fünf glatten 6-mm-Rollen mit 3-mm-Bohrung passen nicht zu diesen Haltern.

| Stück | Bauteil | Maß oder Verwendung |
|---:|---|---|
| 2 | 20T-Antrieb für 2GT, 2 mm Teilung, 9 mm breit, Ø 5 | Je einer pro Motor. Echte Breite zwischen den Borden und Wellenlänge messen |
| 6 | [BZ 3D 20T mit Lager](https://www.amazon.de/dp/B0CNRWDD1H) | Für 9 mm, Ø 5 innen, Höhe 13, Bord Ø 18. Vier hinten und je eine außen am X-Arm |
| 2 | [BZ 3D glatt mit Lager](https://www.amazon.de/dp/B0CNRWF6J8) | Für 9 mm, Ø 5 innen, Lauffläche Ø 12, Höhe 13, Bord Ø 18. Je eine innen am X-Arm, nur am Riemenrücken |
| 4 + 2 | Stahlachsen mit glattem Ø-5-Sitz und M5-Sicherung | 4 bewegte Achsen ca. 70 mm unter Kopf, 2 Heckachsen ca. 75 mm. Klemmstrecke 60,5 / 65. Gewinde außerhalb der Lager. Kopfhöhe am Arm höchstens 4,0 bei Ø 10. Innenringe dürfen kein Gewinde berühren |
| 8 + 2 + 4 | Präzisionshülsen für Ø 5 | 8 × 5,5 mm, 2 × 9 mm, 4 × 27,5 mm. Modell Ø 7 außen, 5,1 innen. Außenmaß nach Innenring wählen. Vorhandene Ø 8 × 5 nur verwenden, wenn sie Dichtung und Außenring freilassen |
| 8 | M5 × 75 für die vier Türme | Je zwei Schrauben von unten, flacher Kopf, Klemmlänge 65 mm. Für Türme und Rollenachsen zusammen 14 Sicherungsmuttern M5 plus passende Scheiben. Reale Gewindelänge prüfen |
| 8 | M4 für die beiden Y-Wagen | Ø 4,6 Durchgang, 6,5 mm Material. M4 × 10 ergibt 3,5 mm Eingriff. M4 × 12 mit 1,5-mm-Scheibe ergibt 4 mm. Kopf und Scheibe zusammen höchstens Ø 8,8 und 5 mm hoch. Auf erlaubte Gewindetiefe abstimmen |
| 24 | M5 mit passenden Nutensteinen | 4 oben durch 11 mm Arm, 4 hinten durch 12 mm Sattel, 6 durch die Motorwangen mit 8 / 7,5 mm, 4 am Frontpfosten durch insgesamt 9,5 mm, 6 am Heck durch 24,5 / 24 mm. Dazu Scheibendicke und erlaubten Eingriff in die Nut rechnen. M5 × 20 passt nicht pauschal |
| 8 | M3 für die Motorflansche | 6 mm Kunststoff plus breite flache Scheibe. Länge und sicheren Gewindeeingriff am Motor prüfen. 2 optionale M5-Druckschrauben mit Schutzplättchen und passenden kurzen Einsätzen in Pilot Ø 6,4 zum Verstellen |
| 14 | M3-Einsätze in Pilot Ø 4,1 | 10 für Backen, 4 zur Kopfplatte. Kurz, ca. 5 mm lang. Zuerst Einsatzprobe 06. Dazu 10 × M3 × 12 mit niedrigem Kopf und die 4 langen M3 × 35 aus 06 |
| je Schienenbohrung | Passende niedrig sitzende Schienenschraube und Nutenstein | Durchmesser, Tiefe der Kopfbohrung, reale Lochteilung und Nut messen. Nur voll aufliegende Stellen nutzen. Metallische Schienenanschläge und Fangsicherung ergänzen |

## Montage von vorn zur LED

1. **Schienen auf Metall setzen.** X-Profil 2020 × 540 mittig, X-Schiene 600 vorn mittig auf der 20er Fläche. Sie steht je 30 mm über. Die Enden bleiben frei von Last. Am Feldrand liegt die Wagenkappe maximal 240,7 mm von der Mitte, also noch 29,3 mm innerhalb des Profilendes. Die optionale Lehre mit langer Lippe über die Kante legen, die 15er Schiene an die 2,5-mm-Schulter schieben. Lehren nach dem Ausrichten abnehmen. Am Y-Profil von der äußeren Kante anlegen. Nur verwenden, wenn die Lehre maßhaltig und die Schiene 15 mm breit ist.
2. **Y-Wagen verbinden.** Die senkrechte Sattelwand zeigt zur LED, der lange Überstand zur Druckermitte. Alle acht M4 zuerst lose ansetzen. Dann das X-Profil mit vorab eingeschobenen Nutensteinen von hinten an die zwei Wände setzen. Bei Außennut liegen die rückseitigen M5 je 29 mm auseinander. Die beiden oberen M5 je Arm sitzen bei 209 und 237 mm von der X-Mitte. Nutensteine der drei Profilseiten dürfen sich innen nicht gegenseitig blockieren. Parallelität mit abgenommenen Riemen prüfen.
3. **Bewegte Rollenarme.** Die breite Ausladung mit zwei Rollen zeigt nach außen und nach vorn. Rollenachsen vor Montage der Arme von unten in die Senkungen stecken. Köpfe bündig versenken, über der X-Schiene freihalten. Bei Bedarf die Schiene erst danach montieren. Je einen Turm außen setzen, Deckel zunächst lose lassen.
4. **Heckstationen.** Pro Seite die lange Beilage an der äußeren Y-Nut anlegen. Die drei Schraubenmitten liegen 470 / 498 / 526 mm hinter dem vorderen Ende des Y-Profils. Die Heckachse liegt 20 mm hinter dem Profilende. Kurze Heckdeckel mit nur einer Rollenachse verwenden. Überstand, alte Winkel und Seitenwangen nochmals prüfen.
5. **Motoren vorne außen.** Blick vom hohen Bügel zur LED. A rechts unten, B links oben, Wellen nach oben. Pfostenbeilage unter die beiden vorderen Befestigungspunkte legen. Motorachse mittig im Verstellweg bei Y 65, entsprechend 45 mm hinter dem vorderen Y-Profilende. Schrauben der seitlichen Profilnut liegen 22 / 46 / 70 mm hinter diesem Ende. Kabel seitlich frei herausführen. Riemenmitten liegen 14 mm über der jeweiligen Motorstirn. Wenn der Klemmsitz im Durchlass verschwindet, Scheibe bei ausgebautem Motor richtig positionieren und sichern. Schrauben und Motorhalter dürfen die Welle nicht seitlich zwingen.
6. **Klemme am Kopf 06.** Die zwei hinteren Träger ersetzen die vier M3-Muttern der Kopfverbindung. Jede lange Schraube läuft von vorn durch 31 mm Aufbau in einen Einsatz, bei 35 mm Länge verbleiben 4 mm. Die schmalen Füße liegen an der Wagenplatte neben den Endkappen. Vor dem Anbau der Lüfter prüfen. Die fünf kurzen Schrauben je Backe sind von hinten zugänglich. Einen ungeschnittenen Riemen am Ende einlegen, Zahnseite zur LED, 2-mm-Rippen einrasten lassen. Die Backen müssen parallel bleiben. Bei gequetschten Zähnen oder ungleichem Spalt stoppen.

## Riemen auflegen

![Beide Riemenwege und die drei Achsstapel](Riemenplan.svg)

**L und R beziehen sich immer auf den Blick von vorn zur LED.** Beide offenen Riemen verlaufen ohne Verdrehung. Jeder benutzt zwei Rollen am Heck, zwei auf der Brücke und genau einen Motor. Am Kopf sitzt pro Seite eine gemeinsame Backe für beide Ebenen. Beide Riemen einlegen, bevor die Backen gleichmäßig geschlossen werden.

| Ebene | Vollständiger Weg von einem Ende zum anderen |
|---|---|
| A · orange · 91 mm über Oberkante Y-Profil | Klemme links unten → außen am linken Arm 20T → Heck links unten → hinter der LED quer zum Heck rechts unten → außen nach vorn zum rechten Motor → um dessen Vorderseite 180° herum → auf der Innenspur zurück zum rechten Arm, glatte Rolle → Klemme rechts unten |
| B · blau · 113 mm über Oberkante Y-Profil | Klemme rechts oben → außen am rechten Arm 20T → Heck rechts oben → hinten quer zum Heck links oben → außen nach vorn zum linken Motor → um dessen Vorderseite 180° herum → auf der Innenspur zurück zum linken Arm, glatte Rolle → Klemme links oben |

**BZ 3D · Stapel jeweils von der Grundplatte zum Deckel.** Die neue Rechnung nimmt 13 mm wirksame Breite von Innenring zu Innenring, mittige Laufbahn, Borde Ø 18 und im Modell 11 mm lichte Breite an. Beide Varianten bei Ankunft nachmessen. Ein Überstand am Lager ändert die nötige Hülsenlänge. Die Antriebsräder bleiben separat. Freie Höhe 46 mm. Die beiden Rollen hinten müssen sich unabhängig drehen lassen. Die Anschläge der Hülsen auf den realen Lagerinnenringen kontrollieren, auch wenn die Gesamthöhe passt.

- Beide Heckachsen jeweils 5,5 / Zahnrolle 13 / 9 / Zahnrolle 13 / 5,5.
- Links außen und rechts innen jeweils 5,5 / Rolle 13 / 27,5. Links Zahnrolle, rechts glatt.
- Rechts außen und links innen jeweils 27,5 / Rolle 13 / 5,5. Rechts Zahnrolle, links glatt.

**Die fünf Meter zunächst ungeteilt lassen.** Motoren auf Mitte des 10-mm-Verstellwegs stellen. Den Verlauf je Ebene zuerst mit einem unelastischen Streifen kontrollieren. Danach den echten Riemen für jede Bahn einzeln spannungsfrei auflegen und an beiden Klemmen markieren. Überstand beim Anhalten seitlich wegführen. Vor dem Schnitt die beiden markierten Längen samt Klemmung, Zahnposition und Reserve addieren. Der Platz für freie Enden zwischen den zwei Trägern ist begrenzt. Keine Schlaufen in den Kopf führen.

Das Rechenmodell ergibt je Riemen **2.280,4 mm zwischen den Außenkanten der Klemmen**, zuzüglich zweimal 27 mm Klemmzone etwa **2.334,4 mm**. Zusammen bleiben rund 331 mm für beide Riemen. Das ist eine Materialrechnung. Maß am Aufbau hat Vorrang. Den Motor 1 mm nach vorn zu verschieben verlängert den benötigten Weg um 2 mm. Zum Prüfen nur loses Spiel herausnehmen, kein Vorspannen am ungetesteten Aufbau. Die Motorflanschschrauben halten die Position. Die optionale Druckschraube dient nur dem Einstellen über ein Schutzplättchen.

## Prüfung vor der nächsten Baustufe

1. **Ohne Riemen** Verfahrweg, mechanische Sicherungen und freien Werkzeugzugang prüfen. Kein Wagen darf über ein ungesichertes Schienenende laufen. Bei Kontakt oder schwergängigen Stellen anhalten. Die Endkappen der Y-Wagen dürfen weder alte Winkel noch Schrauben berühren.
2. **Mit lose aufgelegten Riemen** nacheinander jede Rolle von Hand prüfen. Der glatte Rücken darf nur auf glatten Rollen laufen. Jede Ebene muss auf einer Höhe bleiben. An den Klemmen dürfen weder Zähne abgeschert noch Fäden herausgezogen werden. Auf Schräglauf und Schleifen an den Borden achten.
3. **Mit unabhängig gesichertem Bett und kaltem Kopf** zuerst in der Mitte die Abstände prüfen. Die volle Druckfläche im Modell setzt 430 × 430 mm Bett, 80 mm Düsenversatz nach vorn und 420 mm freien Weg pro Achse voraus. Für die spätere Einhausung mindestens die Modellhülle berücksichtigen. Die Arme reichen von X −320 bis +320, die Heckteile bis Y 658, die Bolzen bis rund Z 820 über Deckel. Kabel, Stecker, Werkzeuge, Riemenwechsel und Einstellschrauben brauchen zusätzlich Platz.
4. **Vor Betrieb offen** sind mechanische Endanschläge, Belastungs- und Dauertest, Temperaturverhalten, freie Kabelschleife, gesicherte Bettaufnahme, reale Düsenhöhe und Sensorlage, Elektrik sowie Klipper. Die Massen und zulässigen Spannkräfte sind unbekannt. Die Druckteile sind Passmuster. Eine Kollisionsprüfung belegt keine Steifigkeit.

### Nachvollziehbare Geometrie

Ursprung in der Mitte der Vorderkante des Deckels, Y positiv zur LED, Höhen in mm ab Deckel. Für alle Motor- und Rollenachsen ist X der Betrag ab Rahmenmitte. Der Buchstabe G bezeichnet hier die Y-Position der X-Profilmitte.

| Achse | Betrag X | Y | Z der Riemenmitte |
|---|---:|---:|---:|
| Motor vorn | 294,5 | 65 ± 5 | rechts 768, links 790 |
| Heck | 294,5 | 640 | beide 768 und 790 |
| Bewegte Zahnrolle | 294,5 | G − 13,634 | links 768, rechts 790 |
| Bewegte glatte Rolle | 281,484 | G − 26,650 | rechts 768, links 790 |
| Querstränge zur Klemme | ab 41 von der Kopfmitte | G − 20 | 768 und 790 |

20T mit 2 mm Teilung ergibt 40 mm je Umdrehung und einen Wirkradius von 20/π mm. An der glatten Rolle sind 6 mm Radius plus geschätzte 0,65 mm bis zur Wirklinie angesetzt. Die Querstränge müssen real parallel zum X-Profil und die Längsstränge parallel zu den Y-Führungen laufen. Abweichende Rollen, Riemen oder Naben erfordern einen neuen Vergleich. [Prinzip der gestapelten Riemenführung](https://3ddistributed.com/corexy-3d-printer/corexy-belt-routing/).

Geprüft wurden 54 Pfade für A und B, jeweils neun Positionen und drei Motorstellungen. Die freie Länge bleibt bei festem Motor konstant. Die Wege vom jeweiligen Start bis zum Motor ändern sich um ΔX − ΔY und −ΔX − ΔY. Das sind geometrische Vorzeichen, keine Motorkonfiguration. Die Kollisionsprüfung verglich die neuen Körper mit 06 an X −210 / 0 / 210 und G 155 / 365 / 575 bei beiden Rahmenweiten und zwei Schienenlagen. Alle 36 Kombinationen waren mit den beschriebenen Einbaubedingungen ohne neue Volumenüberschneidung. Gurte als vereinfachte 1,3 × 9-mm-Bänder in mittlerer Motorstellung, Wellen, Hülsen und ausgewählte Schraubenköpfe als Hüllen. Keine vollständige Schrauben-, Kabel- oder Toleranzsimulation. 06 enthält bereits drei interne Überdeckungen im importierten Referenzkopf.

**Wiederaufbau im Projekt** mit FreeCAD im Python-Suchpfad. Zuerst python3 -m werkzeuge.xy07 für STL und Einzel-STEP, dann python3 -m werkzeuge.platten07 für 3MF und python3 -m werkzeuge.plan07 für die Skizze. Die Baugruppe benötigt das lokale 06-Modell. Mit bash werkzeuge/bau07.sh beide statischen Stände neu erzeugen, anschließend python3 -m werkzeuge.pruefe07 ausführen. Die 06-Datei bleibt unverändert.

**Herkunft der lokalen Gesamtmodelle und Bilder.** Die eigene Konstruktion verwendet im Kopf eine eingefärbte und positionierte Auswahl der Körper 0, 1 und 4 bis 13 aus [N4 Max and Plus PrintHead v1 von Shadow-_-Dancer nach OrzOrzOrz](https://www.printables.com/model/783265-elegoo-neptune-4-maxplus-extruder-and-hotend-assem/files), Stand 13.03.2024, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Bearbeitete Referenzen nur nichtkommerziell mit Namensnennung, Änderung und Lizenz weitergeben. Die neuen 07-Druckteile sind eigene Geometrien.
