# NEPTUNE-CraneXY 06 · Druck und Montage

**Mit den [Profilhaltern aus 08](../08/README.md)** entfallen die alten Motorfüße und die gemischten Z-Platten 01 und 02. Die passenden Wagenkonsolen und Ringe sind in 08 enthalten. Vorhandene Lehren weiterverwenden.

**[00_Zuerst.3mf](Platten/00_Zuerst.3mf) einmal drucken.** Die acht kleinen Lehren brauchen zusammen etwa 26 g ASA und 1 h 20 min im Testprofil. Danach jeweils nur die passende Ausführung aus den Gruppen 01 bis 05 drucken. Wer morgen wenig Zeit hat, prüft zuerst die Front oder baut den viel kleineren Kopf am Tisch auf. Alle sechs gewählten Platten zusammen brauchen auf einem Drucker voraussichtlich gut 20 Stunden.

**Nur kalte, unbelastete Passproben.** Vor dem Arbeiten Netzstecker ziehen, abkühlen lassen und Bett samt Träger unabhängig und kippsicher abstützen. Die Druckteile dürfen noch keine Bettlast tragen. Keine Löcher ins Gehäuse bohren, keine Achsen bestromen, keine Referenzfahrt und keine Heizung. Ein erfolgreiches Slicing belegt weder Maßhaltigkeit noch Tragfähigkeit.

## 1 · Auswahl am Tisch

| Platte | So wählst du die Datei | Inhalt und Zeit pro gewählter Platte |
|---|---|---|
| [00](Platten/00_Zuerst.3mf) | Immer zuerst. Alle Lehren nur anlegen | 8 Lehren · 1 h 20 |
| 01 Front | [26](Platten/01_Front_26.3mf) oder [27](Platten/01_Front_27.3mf). Bei äußerer Schienenposition [lang 26](Platten/01_Front_lang_26.3mf) oder [lang 27](Platten/01_Front_lang_27.3mf). Siehe Fronttabelle | 1 Frontkonsole, 1 Motorfuß 42-34, 1 Distanzring · 5 h 11 oder 5 h 23 |
| 02 Seiten | [26](Platten/02_Seiten_26.3mf) oder [27](Platten/02_Seiten_27.3mf). Erst nach erfolgreicher Frontprobe. Bei gemischten Rastern die [Einzelteile](Z) kombinieren | 1 linke und 1 rechte Konsole, 2 Motorfüße 42-34, 2 Ringe · 9 h 26 |
| 03 X-Wagen | [26](Platten/03_Wagen_26.3mf) oder [27](Platten/03_Wagen_27.3mf) gemäß **X-Wagen** | Wagenplatte, Eddy-Unterlage, 2 Stege, Frontkanal und Gitter · 2 h 07 |
| 04 Förderer | B = 15 und C = [25,5](Platten/04_Traeger_C25-5.3mf) oder [26](Platten/04_Traeger_C26.3mf) | 1 Wechselträger · 44 min |
| 05 Bauteilkühlung | Lochraster R und Dicke T messen. [R32 T10](Platten/05_Luft_R32_T10.3mf) · [R32 T15](Platten/05_Luft_R32_T15.3mf) · [R33 T10](Platten/05_Luft_R33_T10.3mf) · [R33 T15](Platten/05_Luft_R33_T15.3mf) | 2 Seitenhalter und 2 gespiegelte Kanäle · 1 h 26 bis 1 h 36 |

**Druckprofil.** Neutrale 3MF ohne Maschinencode, alle Bauteile in Drucklage. In OrcaSlicer als Geometrie in Millimetern öffnen, 100 % verwenden und die Ausrichtung beibehalten. Test mit K2 Plus, 0,4-mm-Düse, 0,20 mm inklusive erster Lage, 6 Wänden, je 6 Deck- und Bodenschichten, 40 % Gyroid, ohne Stützen und ohne Brim. Eigenes kalibriertes ASA-Profil und wirksame Abluft verwenden. Bei abhebenden Ecken Teile vereinzeln und außen einen Rand ergänzen. Keine Stützen in die Luftkanäle legen. Kalte Teile auf Verzug, freie Kanäle, fehlende Schichten, rissige Stege und gleichmäßige Auflagen prüfen. Für ein Druckbett anderer Größe die Einzel-STL verwenden.

### Was die acht Lehren zeigen

- **Wagen** ohne Kerbe 26 × 26, mit zwei Kerben 27 × 27. Vier Achsen zugleich vergleichen, alle drei Z-Wagen und den X-Wagen einzeln prüfen. Für gleiche Bohrungen den Abstand über die Außenkanten messen und einen Durchmesser abziehen. 34 × 58 mm außen beweist kein Raster. [HIWIN nennt für den HGH15CA 26 × 26 und M4](https://www.hiwin.de/de/Produkte/Profilschienenf%C3%BChrungen/Laufwagen/Kugelf%C3%BChrungen/Baureihe-HG-QH/HGH-QHH/HGH15CAZ0C/p/5-001621). Das ist eine Vergleichsgröße. Keine M4 × 12 durch die dünnen Lehren einschrauben.
- **Kopf** mit Kerbe oben über die drei hinteren Messingbuchsen halten. B misst den horizontalen Abstand zwischen den oberen Achsen. C misst senkrecht von ihrer Verbindungslinie bis zur einzelnen unteren Achse. Die Lehre hat B 15 und C 25,5. Die Differenz von 0,5 mm mit dem Messschieber klären. Stecker und Platine frei halten.
- **Motor** mit 31 × 31 mm und Zentrierbund bis etwa Ø 22 prüfen. Das äußere Lochbild 28 × 62 gehört zum Motorfuß. **T8** mit vier Löchern Ø 3,5 auf einem Lochkreis von 16 prüfen. Gegenüberliegende Löcher müssen 16 mm Mitte zu Mitte haben. Bei Langmutter, Federmutter, abweichendem Hals oder anderem Lochkreis stoppen.
- **Radiallüfter** mit einer Kerbe 32 × 32, mit zwei Kerben 33 × 33. Außenmaß 40 × 40, tatsächliche Lochzahl, Dicke und Austrittslage prüfen. **Einsatzleiste** vom gekerbten Ende aus mit Ø 3,45 / 3,55 / 3,65 und 4,0 / 4,1 / 4,2. Erst den passenden Einsatz nach dessen Zeichnung an der Leiste probieren. Pilotdurchmesser sind keine Gewindegrößen. Für dünne Wände zusätzlich die Einsatzlänge prüfen.

## 2 · Vordere rechte Ecke

Von vorn zum LED-Balken gesehen wächst X nach rechts und Y nach hinten. Nullpunkt ist die Mitte der vorderen Deckelkante. Die Schiene sitzt auf der **Rückseite** des rechten Frontpfostens. Ihre Wagenfläche zeigt nach hinten. Bei 20 mm Pfostentiefe und 28 mm Schienenaufbau liegt die Fläche bei Y = 48. Die Vorderkanten der seitlichen Wagen liegen dann bei 48 + 297 = 345. Das sind abgeleitete Werte. Die gemessenen 297 mm und 444 mm sind freie Kantenabstände.

Der Motor steht links neben dem Pfosten und vor der Bettkante. Die Spindel läuft direkt über der Welle. Die Konsole trägt die Spindelmutter in einer 12-mm-Platte. Eine 8-mm-Anlage und dreieckige Rippen verbinden die Platte mit dem Wagen. Der kurze Arm ist der erste Kandidat. Der lange Arm hält den Motor bei einer weiter außen sitzenden Schiene vom Pfosten frei.

| Abstand Schienenmitte von der rechten Außenkante des 520-mm-Rahmens | Frontplatte | T8 und Welle X / Y | Auflage X / Y |
|---|---|---|---|
| 30 mm, X = 230 | 01 normal | 168 / 30 | 156 / 75 |
| 20 mm, X = 240, Hauptmodell | 01 normal | 178 / 30 | 166 / 75 |
| 10 mm, X = 250 | 01 lang | 178 / 30 | 166 / 75 |

Für die normale Konsole liegt die Spindel **62 mm links und 18 mm vor** der Mitte der Wagenanlage, die Auflage **74 mm links und 27 mm dahinter**. Bei der langen Variante jeweils weitere 10 mm nach links. Lage vom realen Wagen übertragen. Vorne ist der Fuß 80 mm breit und 44 mm tief. Im Hauptmodell bleiben rechts nur 2 mm zum Pfosten. Den Motorstecker zur freien Seite ausrichten und die Kabelbiegung prüfen. Falls Rahmen und Pfosten gegeneinander versetzt sind, gelten die relativen Maße. Bei Abweichungen die Platte zuerst lose auflegen. Keine Teile durch Anschrauben zurechtziehen.

| Seitenstation | T8 und Welle X / Y | Auflage X / Y |
|---|---|---|
| Links | −238 / 315 | −190 / 376 |
| Rechts | +238 / 315 | +190 / 376 |

### Z-Stückliste und Reihenfolge für die kalte Probe

1. **Drei gleiche 42-34** mit tatsächlich freier Welle, drei passende Klemmkupplungen, drei gerade T8 × 600 mit identischem Vorschub und drei passende Flanschmuttern. Den größten Motor weglassen. Annahmen im Modell sind Ø 5 × 15 mm freie Welle ab Motorfront, Kupplung Ø 19 × 25 mit 5/8-Bohrung, 1,5 mm Abstand zwischen den Wellenenden. Die Kupplung ist als Freiraum modelliert. Klemmzonen, Stirnabstand und Eingriff nach echter Kupplung festlegen. Wellen mit festen Ritzeln zuerst aussortieren.
2. **Motorfüße** mit zusammen 12 × M3 durch den 6-mm-Flansch. M3 × 10 ergibt nominell 4 mm Eingriff, nur bei ausreichender Gewindetiefe. Je vier Ø 5,6 Durchgänge für insgesamt 12 × M5 in einem tragenden, ausgesteiften Unterbau mit Gegenplatten oder passenden Nutensteinen. Klemmlänge je Fuß 41 mm zuzüglich Scheibe und nutzbarem Gewinde. Ein dünner Deckel allein trägt diese Kräfte nicht. Die Seitenfüße liegen außen bündig. Ihre Anbindung an den Unterbau ist noch offen.
3. **Vordere Konsole zuerst** am separat gesicherten Wagen anlegen. Insgesamt 12 × M4 für drei Wagen. Durch 8 mm bleiben bei M4 × 12 nominell 4 mm. Gewindetiefe und Schraubenkopf prüfen. Die Köpfe dürfen höchstens Ø 8 mm haben. Seitenkonsolen danach spiegelbildlich montieren. Die T8-Achse auf Flucht zum Motormittelpunkt prüfen, bevor die Kupplung angezogen wird.
4. **T8-Mutter unter die Konsole**, schmaler Hals nach unten. Musterflansch Ø 22 × 4, Hals Ø 10 × 11, Spindeldurchlass Ø 10,4. Je 4 × M3 durch 16 mm Material, Köpfe unten bis Ø 5,6, normale Muttern oben. 12 × M3 × 20 und 12 Muttern sind mögliche Probeteile. Bei zusätzlichen Scheiben oder Sicherungsmuttern neu ablängen. [Flanschbeispiel](https://www.hta3d.com/en/t8-8-brass-flange-nut-for-8-mm-trapezoidal-lead-screw) und [Lochkreisbeispiel](https://stelltron.co.za/product/t8-anti-backlash-spring-loaded-nut/) zeigen Varianten im Handel. Die eigene Mutter muss alle Maße zugleich erfüllen.
5. **Tragrahmen unabhängig abstützen.** Vier 2020 × 400 mit passenden Winkeln und Nutensteinen zu einem Rechteck von 400 × 440 verbinden. Die beiden Querprofile schließen die Längsprofile außen ab. Die drei Ø 20 × 15 Ringe sind Lehren zwischen den Konsolen und der Profilunterseite. Durch Platte und Ring ergeben sich schon 27 mm bis zum Profil. 3 × M5 plus Scheibe und passender Nutenstein nur für den Maßvergleich auswählen. M5 × 20 ist zu kurz. Vor einer belastbaren Montage sind metallische, gegen Abheben gesicherte Auflagen mit Kipp- und Längenausgleich auszulegen. Drei starre Verschraubungen können beim Ausrichten klemmen. Die GE5C allein gleichen die Wärmeausdehnung in der Ebene nicht aus.

**Höhenkontrolle.** Im Hauptmodell steht die Spindel von Z = 51,5 bis 651,5 mm. Seitlich bleiben bis zur Profilunterkante 657 nur 5,5 mm. Mit dem separaten [42-40-Fuß](Z/Motor_42x40.stl) und gleicher Einstecktiefe ergäbe sich seitlich eine Überschneidung von 0,5 mm. Diese Alternative höchstens vorne am Tisch prüfen. Die höchste Bettlage setzt bei 58 mm Wagenhöhe einen um 48 mm angehobenen Schienenanfang voraus. Beginnt die 600er Schiene ganz unten am Deckel, endet sie 39 mm vor der oberen Wagenkante. Die tatsächlichen Anschläge und Reserven bestimmen den Hub.

## 3 · Selbstbaukopf mit Wechselträger

Erhalten bleiben der Originalförderer mit rundem Motor, die rote ELEGOO-Platine und der breite Flachbandstecker. Die neue Konstruktion ersetzt die Haube durch einen offenen Träger mit getrennten Luftwegen. Die originale Näherungssonde und die Hauben-LED sind ausgebaut gedacht. Die Eddy bleibt beim Wechsel am X-Wagen. Der Kopf hat elf gedruckte Teile einschließlich der beiden Stege. Die Explosionsansicht und die Ansichten von vorn und hinten liegen im lokalen CAD-Paket.

### Teile und Befestigung

| Baugruppe | Bereitlegen | Vor dem Einbau prüfen |
|---|---|---|
| Förderer und Hotend | 1 Originalförderer mit Motor, Platine und Kabel. 1 **vollständiges** passendes Micro-Swiss-Kit mit Kühlkörper, Heatbreak, Düse, Heizsystem, Temperaturfühler, Socke, Filamentführung und den zugehörigen Befestigungen | Typ am Karton oder Bauteil lesen. [FlowTech M3108 für Neptune 4 Plus/Max](https://store.micro-swiss.com/products/flowtech-hotend-for-elegoo-neptune-4-plus-4-max-1) ist eine mögliche Ausführung. Bei M3108 die [Anleitung von Micro Swiss](https://3d.nice-cdn.com/upload/file/M3108_Installation_Instructions.pdf) für die zwei Hotendschrauben und den mitgelieferten PTFE-Abschnitt verwenden. Bei anderem Typ die Befestigung und Düsenlage neu bestimmen |
| Wagenplatte | 4 × M4 mit niedrigem Kopf und passenden Scheiben | 7 mm Plattendicke. M4 × 12 mit 1-mm-Scheibe ergibt 4 mm Eingriff. Gesamtaufbau Kopf plus Scheibe höchstens Ø 8 × 3,4. Reale Gewindetiefe vorab messen |
| Förderer am Wechselträger | 3 × M3, 3 maßhaltige Metallhülsen. Hülsenlänge im Modell 8,5 mm. Oben Ø 5,6 außen und 3,5 innen. Unten bei C25,5 ebenso, bei C26 beispielhaft Ø 4,8 außen und 3,3 innen | Nur die drei hinteren Messingbuchsen verwenden. Zuerst jede Metallauflage und ihren Rücksprung einzeln messen. Der Modellaufbau verbraucht 6 + 8,5 = 14,5 mm vor dem Gewinde. Bei 3,5 mm erlaubtem Eingriff wäre M3 × 18 möglich. Die oberen Platinenöffnungen dürfen keine Kraft aufnehmen |
| Seitenhalter, Träger, Stege und Wagenplatte | 4 × M3 × 35 mit flachem Kopf und 4 normale M3-Muttern | 5 + 6 + 13 + 7 = 31 mm Klemmstrecke. Bei Scheiben oder längeren Muttern neu rechnen. Schrauben von vorn, Muttern hinten. Zugang bei Brückenmitte prüfen |
| Frontkühlung | 1 Axiallüfter 30 × 30 × 10, Raster 24. 4 × M2,5 × 16 und 4 kurze M2,5-Einsätze in Pilot Ø 3,55. Für den Frontkanal 4 × M3 × 6 mit niedrigem Kopf und 4 M3-Einsätze für Pilot Ø 4,1 in den seitlichen Ohren | Axiallüfter und Gitter ergeben 12,4 mm. Verfügbar sind ca. 3,6 mm Eingriff. Frontkanalschrauben sitzen in Taschen Ø 6,7 × 2,35 mit 1,65 mm Restwand. Schraubenköpfe müssen unter den Seitengebläsen ganz verschwinden |
| Bauteilkühlung | 2 seitlich ansaugende 40er Radialgebläse mit passendem Auslass, 2 Seitenhalter und 2 Kanäle. Je Seite bis 4 Lüfterschrauben und 2 Kanalschrauben. Zusammen bis 12 kurze M3-Einsätze in Ø 4,1 und 12 niedrige M3-Schrauben | 4-mm-Wand, Einsatz höchstens ca. 3,5 mm lang. Ziel ca. 3 mm Eingriff, wirksame Schraubenlänge bei T10 rund 13 und bei T15 rund 18 mm. Bei anderen Längen mit gemessener Scheibe ausgleichen. [Ersatzteilbeispiel für 4015 und 3010](https://www.smith3d.com/shop/parts-and-accessories/more-parts/hotend/elegoo-neptune-4-plus-neptune-4-max-spare-parts-replacement-neptune-4-max-full-extruder-hotend-kit-3d-printer-parts-2/). Typ, Lochzahl und Austrittslage am eigenen Lüfter prüfen |
| Eddy-Aufnahme | 1 Ausi Eddy Coil V1.0, Unterlage passend zum Wagen, 2 × M3 und 2 Einsätze für Ø 4,1, maximal 4 mm lang in 5-mm-Sacklöchern | Nur [BTT-Maßreferenz](https://github.com/bigtreetech/Eddy/blob/master/Images/dimensions.jpg). Lochmitten 10,5 und Achse 10,9 unter Oberkante. Beispiel 15,3 mm Gehäuse plus 4 mm Unterlage plus 3,7 mm Eingriff ergibt 23 mm wirksame Schraubenlänge. Die Ausi-Ausführung separat prüfen |
| Leitungen | Temperaturgeeignete Anschlussleitungen, passende Gegenstecker, Scheuerschutz, separate mechanische Zugentlastung und ein gleitfähiger Kabelbogen | Spannung, Pinbelegung, Polarität, Ströme und Sensorart anhand der konkreten Revisionen prüfen. Keine 70-W-Reservepatrone ungeprüft verwenden. Für die Ausi am BTT Pi V1.2 fehlen belastbare Angaben zu Pegeln, Leitungslänge und Bus. Keine Verdrahtung nach Farben |

### Montage am kalten Tisch

1. **Maßkette vor dem Pressen prüfen.** Bei B = 15 liegen die oberen Achsen im Modell 74 mm über der Düse. Die einzelne untere sitzt bei 48,5 oder 48,0 mm. Die Wagenanlage befindet sich 42 mm hinter der Düse, die Vorderseite des Wechselträgers 16 mm dahinter. Bei abweichender Düsenlage, asymmetrischen Buchsen oder fehlender Metallauflage zuerst anpassen. Die 26-mm-Höhenvariante ändert nur die untere Achse und die Aussparung. Sie hat besonders wenig Platz am Kühlkörper.
2. **Einsätze** nur nach bestandener Probe in ausgebauten Kunststoffteilen setzen. Die kleinen Gewindeeinsätze bündig einsetzen, auf Aufwölbung und Risse prüfen. Die drei Fördererbohrungen und die vier durchgehenden Verbindungen bleiben Durchgangslöcher.
3. **Wagen und Eddy.** Zuerst die Platte mit den vier M4, danach die Ausi mit ihrer Distanzplatte von vorn anpassen. Kein Kontakt am linken unteren M4-Kopf. Den Stecker nach oben freihalten. Vor jeder Änderung an der Sonde das Kopfmodul abnehmen.
4. **Förderer.** Passendes Hotend nach Herstelleranleitung am Förderer befestigen. Die beiden Hotendschrauben, die früheren zwei Haubenschrauben und die drei Befestigungen von hinten getrennt halten. Träger mit Hülsen von hinten an die drei Buchsen anlegen. Platine, Kontakte und Kabel bleiben frei. Die drei Hülsenlängen sind bis zur Messung offen.
5. **Kühlung.** Zuerst Frontkanal und Seitenhalter verbinden, Gitter und Axiallüfter am Kanal befestigen. Luft muss in Richtung Kühlrippen strömen. Seitliche Gebläse außen mit freiem Ansaugbereich und Auslass unten anlegen. Die Mitte des vorgesehenen 16-mm-Einlasses liegt 10 mm hinter der Gebläsemitte in Richtung LED. Kanäle anschrauben, auf vollständig offenen Übergang und frei drehende Räder prüfen. Bei anderer Drehrichtung, nicht passendem Auslass oder fehlenden Löchern keine Schrauben durch das Lüftergehäuse treiben.
6. **Modul verbinden.** Vier lange Schrauben durch Seitenohren, Wechselträger, beide Stege und Wagenplatte führen. Mit den Muttern von hinten halten. Kabel und Filament dürfen weder am Riemen noch am Lüfterrad scheuern. Vor der ersten Bewegung braucht das Flachband eine breite, zugentlastete Führung mit freiem Biegeradius. Der endgültige Kabelhalter hängt vom echten Kabel ab. Düsenlage nach jedem Wechsel neu prüfen.

## 4 · Was die Prüfung belegt

- Hauptmodell mit 26er Wagen, 15 × 25,5 am Förderer, R32 T15 und 42-34. FreeCAD und STEP enthalten 38 Festkörper am Kopf und 137 im Rahmen. Drei kleine Überdeckungen zwischen Förderer, Flachbandstecker und Platine stammen aus der Referenz. Keine zusätzlichen Überschneidungen bei den geprüften Stellungen.
- Je 443 und 444 mm obere Öffnung. Vier Ecken, vier Kantenmitten und Feldmitte bei X = −210 / 0 / 210 und Y = 75 / 285 / 495 mm. Die Düse erreicht im Modell 420 × 420 auf 430 × 430. Voraussetzung ist die erhöhte Brücke mit Düsenhöhe 700 mm. Hintere Y-Wagenkappe und altes Spindellager liegen im Modell eng beieinander. Vor realer Fahrt feste Anschläge und Kabelreserve klären.
- Die Kanäle enden 1,8 mm und das Sondengehäuse 2,5 mm über der Modellspitze. Diese Abstände am echten montierten Hotend messen. Der Heizblock ist ein Platzhalter. Durchgang der drei Kanäle mit Ø 2 längs der Mittellinien geprüft. Luftdurchsatz, Wärmeeintrag, Kriechen von ASA und Abkühlleistung sind offen.
- Modellversatz der Spulenmitte −25 / +19,67 mm. Vom linken vorderen Druckfeldrand aus ergibt das für die Spule theoretisch X 0 bis 395 und Y 19,67 bis 420 mm innerhalb des Felds. Das ist keine Klipper-Konfiguration. Maß, nutzbarer Metallrand, Reichweite, Temperaturdrift und Zuverlässigkeit der realen Sonde separat prüfen.
- Vier kombinierte Kopfvarianten mit idealisierten Schrauben und Muttern geprüft. Keine Simulation der Gewinde, Toleranzen, Einsatzfestigkeit oder Vorspannung. Die drei Frontpositionen wurden in der Montagestellung verglichen. Der vollständige Fahrwegtest bezieht sich auf die mittlere Position. Im Rechenbeispiel trägt links 48,1 %, rechts 21,7 % und vorn 30,2 % einer **mittigen** Last auf ideal gelenkigen Stützen. Das ergibt keine zulässige Last.
- Für den Betrieb fehlen der belastbare Motorunterbau, gesicherte und wärmebewegliche Bettlager, die reale Bettbefestigung und Lastprüfung, endgültige XY-Sättel, Riemenführung, Zugentlastung und Elektrik. Die vorhandenen 6-mm-Rollen nicht mit dem 9-mm-Riemen kombinieren. Die drei Spindeln müssen gegen unkontrolliertes Absinken gesichert werden. Die Außenstreben benötigen noch den echten Abstand von Lochmitte zu Lochmitte.

**Für das Gehäuse** die reale Außenkontur einschließlich Kabelbogen, hervorstehender Köpfe, Lüfteransaugung, Streben und Serviceweg abnehmen. Der lange Frontarm an X = 250 reicht rechnerisch 9,5 mm rechts über den 520-mm-Rahmen. Selbst die Seitenmotorfüße schließen außen bündig ab. Die Schrankwand braucht zusätzlichen Abstand. Einen Ausbau des Kopfmoduls nach vorn und Zugang zu den Muttern von hinten einplanen.

## 5 · Quellen, Prüfprotokoll und Nachbau

[Ergebnisse der Druckplatten](Druckzeiten.md) · [Draufsicht](Messpunkte.svg). Die Prüfhüllen stammen aus dem Projekt und sind keine Herstellerzeichnungen. Die Dateien unter Z, Kopf und 0_Abgleich sind eigenständige Konstruktionen. Die ursprünglichen Wagenlehren und die Sichtprobe aus dem Projekt sind auf Platte 00 enthalten.

Die **lokale** CAD-Baugruppe und ihre Bilder enthalten eine bearbeitete Auswahl aus [N4 Max and Plus PrintHead v1 von Shadow-_-Dancer nach OrzOrzOrz](https://www.printables.com/model/783265-elegoo-neptune-4-maxplus-extruder-and-hotend-assem/files), Version 13.03.2024, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Ausgewählt wurden die Körper 0, 1 und 4 bis 13. Sie wurden eingefärbt und in der Baugruppe positioniert. Die anderen Referenzkörper wurden ausgelassen. Bei Weitergabe der abgeleiteten Dateien Quelle, Namensnennung, Änderung und Lizenz beibehalten, nur nichtkommerziell verwenden. Die Fotos bleiben privat.

Für den Nachbau aus dem Repository die 04b-Referenz wie in docs/flaeche.md einrichten. Die Generatoren laufen vom Projektstamm aus. Für STL, 3MF und Einzel-STEP ist das fremde Modell entbehrlich. Danach benötigen Gesamtmodell und Montageprüfung den lokalen Referenzkopf und den korrigierten 04b-Rahmen.

~~~bash
export PYTHONPATH=/usr/lib/freecad/lib
python3 -m werkzeuge.teile06
python3 -m werkzeuge.platten06
bash werkzeuge/flaeche_bauen.sh
bash werkzeuge/bau06.sh
python3 -m werkzeuge.pruefe06
python3 -m werkzeuge.montage06
blender -b --factory-startup --threads 8 -P werkzeuge/ansicht06.py
~~~

Die Einzel-STEP sind wie die STL in Drucklage. In der Gesamtdatei sind die Teile in Montagelage. Die Tabellenwerte Schlitten, Bruecke und BettZ bewegen die Gruppen. Bei geänderten Abständen oder Anschlussmaßen müssen die festen Geometrien in den Generatoren angepasst und neu geprüft werden.
