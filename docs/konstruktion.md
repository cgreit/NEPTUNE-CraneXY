# Einbaustudie 02 – Befestigungen, Fahrwege und Antrieb

**Frühere Studie 02 mit korrigierter Schienenrichtung.** Die druckbaren Konsolen und die aktuellen Auflageorte stehen in [Montage 06](../druck/06/README.md). Die Draufsicht in der Messskizze zeigt bereits die Auflageorte aus 06.

[Messstand und Bezugskanten](aufnahme.md) · [FreeCAD](../cad/02_Strebenstudie.FCStd) · [STEP](../cad/02_Strebenstudie.step)

## 1. Außenstreben und alte Spindellager

![Blick auf die rechte LED-Ecke, schwarze alte Lagerlasche und blaue separate Wange](bilder/06_LED_Ecke.png)

Das schwarze Winkelblech ist das ehemalige Spindelgegenlager. Der weiße Ring zeigt die alte Lagerbohrung. Die blaue Fläche davor markiert den Platz für einen neuen oberen Halter am tragenden Y-Profil. Der Stab bleibt auf beiden Seiten außerhalb des Rahmens. Das hintere Blech, die LED-Leiste und der dünne Gehäusedeckel werden als alleinige Krafteinleitungen ausgeschlossen.

**Warum ein tieferer Anschluss hilft.** Die gemessenen 677 mm enden an der Profiloberkante. Bei angenommenen 20 mm Profilhöhe und bündigen Unterkanten läge das alte Lagerzentrum bei 677 − 20 + 40 = 697 mm. Bis zum beispielhaften unteren Punkt 20 mm unter Deckelhöhe wären es schon 717 mm senkrecht. Das ist länger als die grob geschätzten 707 mm über die äußeren Enden der Strebe. Selbst ein Ansatz direkt auf Höhe der Profiloberkante hätte zur unteren Nut noch 697 mm Höhendifferenz.

In der Studie sitzt die neue Aufnahme bei Y = 580 und Z = 627. Der Fuß liegt bei Z = −20. Beides sind Entwurfswerte. Die Gelenkachsen sind beispielhaft je 34 mm vor der äußeren Profilfläche angeordnet. Davon gehen der tatsächliche Rohrradius, Schraubenüberstände und gegebenenfalls Wandstärke der Einhausung ab. Das Modell nimmt Ø 16 für die Rohre an. Breite und Schwenkbereich der Endstücke prüfen.

~~~text
Vorlauf = √(L² − ΔZ² − ΔX²)
Y unten = Y oben − Vorlauf
~~~

L ist der Abstand der **Lochmitten am selben Rohr**. Gleiche seitliche Ausladung ergibt ΔX = 0. Für die Studie ist ΔZ = 647 mm. Bei negativer oder verschwindender Differenz unter der Wurzel ist keine Schräge möglich.

| Lochmitte zu Lochmitte | Vorlauf | Untere Position ab Front | Winkel zur Senkrechten |
| ---: | ---: | ---: | ---: |
| 687 mm | 231,0 mm | 349,0 mm | 19,6° |
| **697 mm im Modell** | **259,2 mm** | **320,8 mm** | **21,8°** |
| 707 mm als grober äußerer Vergleich | 285,0 mm | 295,0 mm | 23,8° |

Die 697 mm ergeben sich beispielhaft aus 657 + 2 × 20. Die geschätzten 25 mm je Seite reichen bis zum äußeren Ende. Für die vorderste Gehäusekante wären bei dieser Lage rund 869 mm zwischen den Bohrungen nötig. Mehr Vorlauf ist durch tiefere obere oder höhere untere Aufnahme möglich. Dabei wachsen je nach Halter die Hebelarme. Die obere Wange im Modell ist eine feste Beispielkontur. Sie muss bei Änderungen erneut auf Überdeckung mit dem tragenden Profil geprüft werden.

**Montagekonzept.** Am oberen Knoten eine steife Metallwange, unten einen längs verschiebbaren Fuß mit zwei auseinanderliegenden Befestigungen in der tragenden Profilnut vorsehen. Bolzen beidseitig abstützen, Abstand mit einer Metallhülse überbrücken und die Gewindeeinschraublänge prüfen. Geeignete ASA-Teile sind zunächst Distanzlehren und Abdeckungen. Für belastete Kunststoffteile fehlen Temperatur-, Kriech- und Dauerlastnachweise. Den Rahmen vor Montage ausrichten und die Streben spannungsfrei einpassen. Das CAD zeigt Bezugsachsen, keine vollständigen Schraubverbindungen.

## 2. Bett, Träger und drei Z-Antriebe

![Bettträger aus vier gleich langen Profilen, ohne aufliegendes Heizbett](bilder/07_Traeger.png)

Die vier vorhandenen 2020-Profile bleiben 400 mm lang. Die beiden Querprofile liegen vor und hinter den Längsprofilen. Der Träger wird **400 mm breit und 440 mm tief**. Die Platte ragt seitlich je 15 mm über, die Querprofile in der Tiefe je 5 mm. Ob die Heizbettbohrungen passen, ist offen. Die vier Abstandsstücke markieren lediglich den Aufbau. Kabelabgang, Isolierung, Druckauflage, Bettausdehnung und vorhandene Schrauben müssen vor der Detailkonstruktion berücksichtigt werden. Den Originalträger aus den Fotos 4 und 8 bis zum Vergleich behalten.

Die Platte reicht von Y = 70 bis 500 und von X = −215 bis +215. Der Wechsel der Bettmitte von Y = 270 auf 285 schafft 15 mm zusätzliche Luft zur vorderen Spindel. Die beiden seitlichen Spindeln liegen in Y vor den Wagen. Der 7-mm-Spalt zwischen der Platte und den Wagen reicht für Ø 8 auf gleicher Höhe und Tiefe nicht aus.

| Station | T8-Achse X / Y | Auflage X / Y | Freiraum Platte zur Spindel / Mutter |
| --- | ---: | ---: | ---: |
| Links | −238 / 315 | −190 / 345 | 19 / 12 mm |
| Rechts | +238 / 315 | +190 / 345 | 19 / 12 mm |
| Vorn rechts | +178 / 30 | +166 / 75 | 36 / 29 mm |

Alle drei Stationen sind Vorschläge. Der Flansch ist mit Ø 22 angesetzt. Zu den seitlichen Wagen bleiben je 7 mm, zur angenommenen 40 mm breiten Originalsäule an der engsten Stelle **nur 4 mm**. Die Seitenmotoren haben außen gerade 1 mm nominellen Rand auf dem Deckel. Für Halter, Kabelführung und Befestigung in tragenden Profilen ist dort noch kein Freiraum belegt. Ein Ausweichen nach innen, eine andere Unterkonstruktion oder ein versetzter Antrieb kann erforderlich sein.

Die Motorhüllen stehen auf Z = 0 und enden bei 34. Die schematische Kupplung reicht von 34 bis 59. Die T8-Spindeln reichen von 49 bis 649. Bei angenommener Profilunterkante 657 bleiben **8 mm über den seitlichen Spindeln**. Diese Rechnung setzt eine Überlappung von Spindel und Kupplung von 10 mm voraus. Wellenlänge, Lagerung, Befestigungsdicke und reale Kupplung fehlen. Für ein oberes Festlager ist kein Bauraum nachgewiesen. Die axiale Last, Knicken, kritische Drehzahl und stromloses Absinken vor dem Betrieb prüfen.

### Wie sich die Last verteilt

Die drei gelben Auflageorte auf den blauen Konsolen sind getrennt von den Spindelachsen und Wagen. Sie stehen für spätere Gelenke. In der abgebildeten Lage ergeben drei ideal gelenkige, momentfreie Stützen bei mittigem Schwerpunkt **48,6 % links, 29,2 % rechts und 22,2 % vorn rechts**. Wandert der gemeinsame Schwerpunkt über Y = 345 nach hinten, müsste der vordere Anschluss Zug aufnehmen. Eine reale Verbindung braucht eine Rückhaltung. Eine steife Dreifachverschraubung kann beim Ausrichten klemmen. Die Gelenke müssen Neigung und Längenausgleich ermöglichen, etwa mit Festpunkt, einachsig nachgiebiger und zweiachsig nachgiebiger Auflage. GE5C allein löst die Wärmedehnung in der Ebene nicht. Die [ASA-Muster](../druck/README.md) dienen der Passprobe.

**400 g sind als bewegte Gesamtmasse sehr unwahrscheinlich.** Ein [Ersatzbett für den Neptune 4 Max](https://botland.store/hot-beds/26907-heating-bed-for-elegoo-neptune-4-max-3d-printers-6932704906897.html) ist mit 430 × 430 × 3 mm angegeben. Eine massive Aluplatte dieser Größe hätte bei einer [Vergleichsdichte von 2,7 g/cm³](https://www.hydro.com/globalassets/08-about-hydro/hydro-worldwide/germany/extrusion-germany/alloy-data-sheets/hydro-en-aw-6082.pdf#page=2) schon rund 1,50 kg. Die tatsächliche Dicke und Materialverteilung am eigenen Bett sind unbekannt. Für die Auslegung das bewegte System wiegen und die höchste vorgesehene Druckteilmasse ergänzen.

## 3. Motoren und Spindeln

Zwei **gleiche 42-40** sind Kandidaten für A und B, drei **gleiche 42-34** für Z. Der größte Motor aus Foto 10 bleibt unberücksichtigt. Für die Wellen sind die aufgesteckten Räder und die freie Länge entscheidend. Drei T8 × 600 werden benötigt, die vierte bleibt Reserve. T8 legt den Vorschub pro Umdrehung nicht fest.

[Rechner](../werkzeuge/z_last.py) und [Eingaben](../daten/rechenbeispiel.toml) vergleichen mehrere Geometrien. Für die neue Variante sind 7 kg Träger samt Bett und 1 kg Druckteil an fünf Positionen absichtlich frei gewählte Beispielwerte. Die größte errechnete positive Stützkraft beträgt 43,24 N. Bei angenommenem Wirkungsgrad 0,30, 5 mm/s und reinem Vergleichsfaktor 2 ergeben sich folgende Werte.

| Vorschub | Drehzahl | Statisches Moment | Vergleichswert mit Faktor 2 |
| --- | ---: | ---: | ---: |
| 2 mm/U | 150 U/min | 0,046 Nm | 0,092 Nm |
| 4 mm/U | 75 U/min | 0,092 Nm | 0,184 Nm |
| 8 mm/U | 37,5 U/min | 0,184 Nm | 0,367 Nm |

Für direkte Kupplung gilt näherungsweise M = F × p / (2π × η), mit F in N und p in m/U. Bei p in mm/U und Geschwindigkeit v in mm/s gilt n = 60 × v / p. Hinzu kommen Wagen, Mutter, Reibung, Beschleunigung, Trägheit, Hebelarme und Vorspannung. Die Gehäuselänge des Motors gibt keine Drehmomentfreigabe. Mit der Drehmomentkurve bei realer Drehzahl, Spannung und Treiberstrom vergleichen. Siehe [Thomson](https://www.thomsonlinear.com/downloads/screws/Lead_Screws_cten.pdf#page=49) und [Oriental Motor](https://www.orientalmotor.com/stepper-motors/technology/speed-torque-curves-for-stepping-motors.html).

## 4. Serienkopf und ausschließlich Eddy Coil

![Studie von hinten unten. Rosa kennzeichnet die einzige geplante Sonde an der Wechselplatte](bilder/05_Kopfstudie.png)

[Unser Ausgangspunkt ist der ELEGOO-Serienkopf für Plus und Max](https://us.elegoo.com/products/assembled-extruder-kit-for-neptune-4-plus-4-max). ELEGOO unterscheidet Flachband- und Typ-C-Varianten. Die [Montageanleitung](https://elegoo-downloads.oss-us-west-1.aliyuncs.com/download.elegoo.com/06%20FDM%20Printer/02%20ELEGOO%20Neptune%20Series%20Files/Neptune%204%20Max/3.%20User%27s%20Guide/1.User%20Manual/NEPTUNE%204%20MAX%20User%20Manual%20English-B-V2.2.pdf#page=9) zeigt die Montage mit PM3×14 und PM3×8 an der Originalplatte. Daraus lässt sich kein verifiziertes vollständiges Lochbild für den HGH-Wagen ableiten. Das CAD verwendet eine frei gewählte Hülle von 80 × 57 × 90 mm und 89 mm von der X-Wagenmitte senkrecht zur Düse. Die feste Grundplatte ist für die beiden Riemenklemmen vorgesehen. Eine zweite, wechselbare Platte soll den Serienkopf und die Sonde tragen. Der Kopfwechsel soll die Riemenspannung erhalten.

Der X-Wagen auf Foto 6 trägt die Markierung HGH15CA. Das [Referenzlochbild 26 × 26 mm](https://hiwin.com/wp-content/uploads/2026/08/HIWIN-Linear-Guideway-Catalog-1.pdf#page=41) bleibt für die Passprobe erhalten. Die gemessenen 58 mm Wagenhöhe werden nur für die Z-Hüllen angesetzt. Beim X- und Y-Wagen sind 61,4 mm Referenzlänge angenommen.

**Die Eddy sitzt hinter der Düse auf der Mittellinie.** Dadurch braucht sie in X keinen weiteren seitlichen Ausleger. Das Sondengehäuse ist nach der [BTT-Zeichnung](https://github.com/bigtreetech/Eddy/blob/master/Images/dimensions.jpg) vereinfacht, die Abmessungen des bestellten Ausi-Moduls sind zu kontrollieren. Die nominellen 2,5 mm über der Düsenspitze liegen im [BTT-Richtbereich von 2 bis 3 mm](https://github.com/bigtreetech/Eddy#btt-eddy-dimensions-and-probe-location). Gehäusemitte und Spulenmitte können abweichen. Die gezeigten 41,15 mm zwischen Düse und Gehäusemitte in Y sind kein Wert für die Firmware. Mit dem echten Kopf zuerst Luftkanal, Kabel, Befestigungsschrauben, Wärme und die Erreichbarkeit der vorderen Messreihe prüfen.

**Elektrischer Anschluss.** Bestellt ist eine Ausi Eddy Coil V1.0. [BTT nennt für seine Coil-Variante](https://neo.bttwiki.com/en/docs/accessories-docs/sensor/eddy/) eine 15 cm lange I²C-Verbindung zum Toolboard und keine integrierte Temperaturkompensation. Neben dem großen BTT-Board ist der BTT Pi V1.2 vorhanden. Einen kompatiblen I²C-Anschluss nahe am Kopf vorsehen. Ob eine vorhandene Kopfplatine geeignet ist oder eine zusätzliche Platine benötigt wird, hängt von den tatsächlichen Revisionen ab. Die Coil nicht auf Verdacht mit dem bisherigen Sensorstecker verbinden. Ein langes I²C-Kabel durch die Schleppkette ist hier nicht eingeplant. Den BTT-Schaltplan erst nach Abgleich mit dem gelieferten Modul verwenden.

[Klipper unterstützt die Z-Referenzfahrt per Wirbelstromsensor](https://www.klipper3d.org/Eddy_Probe.html). Bei bestätigter Elektronik und passender Firmware zuerst die Spule kalibrieren. Für Z-Referenzfahrt, [Z_TILT_ADJUST](https://www.klipper3d.org/Config_Reference.html#z_tilt) und Höhenkarte ist nur die Eddy vorgesehen. Positionen der realen Auflagen und erreichbare Messpunkte separat ins Düsenkoordinatensystem übertragen. Sichere Ausgangshöhe, metallische Druckauflage und Wiederholbarkeit kalt und warm prüfen. Die offene Elektronik und der bewegliche schwere Tisch schließen einen ungesicherten ersten Homing-Versuch aus.

## 5. Prüfprotokoll der Geometrie

Der [Bauraumtest](../werkzeuge/bauraum.py) prüft in Ausgangslage alle Körper paarweise und liest die STEP-Datei erneut ein. Für den Fahrweg werden ausgewählte Positionen und Hüllquader geprüft. Die Ergebnisse beziehen sich auf die gespeicherten Modellparameter.

| Test | Ergebnis |
| --- | --- |
| Bestand und Einbau | 43 bzw. 93 Körper, keine Volumenüberschneidung in der gezeigten Lage. 93 gültige Körper nach dem STEP-Import |
| X = ±170 bei Y = 75, 285, 495 | An diesen sechs Punkten keine Überschneidung des Modellkopfs mit den untersuchten festen Profilen, Säulen, Schienen und Spindeln |
| X = ±210 an denselben Y-Positionen | An allen sechs Punkten Kontakt mit Seitenprofilen und Y-Schienen, mittig zusätzlich mit einer T8-Spindel |
| Hüllquader für Y = 75 bis 495 | Rechnerische erste Grenze bei etwa ±178 durch die Beispiel-Wechselplatte und die angenommenen Säulen. Kein Fahrgrenzwert für Klipper |
| Bettoberseite bei Z = 146 und 626 mit Kopf in der gezeigten Lage | An beiden Beispielhöhen keine Volumenüberschneidung. Bei 626 berührt die Düsenspitze die Oberfläche. Reale Reserven an Mutter, Anschlägen und Kabel fehlen |

Der [Serienbauraum von 420 × 420 × 480 mm](https://wiki.elegoo.com/en/faq/neptune-4-max-faq) ist ein Vergleichswert. Die Tests belegen keinen vollständigen oder betriebssicheren Fahrbereich. Für mehr X-Weg zuerst die echten Konturen von Kopf und Seitenrahmen auf gleicher Höhe messen. Danach die Wechselplatte in der kritischen Zone verschmälern oder die Höhenlage der Brücke prüfen. Vor endgültigem Zuschnitt für beide CoreXY-Riemen alle geraden Strecken, Umschlingungen, Klemmenden und Spannreserven einzeln auslegen. Die [bestellten Umlenkrollen](bestellungen.md) sind für 6 mm bezeichnet, der Riemen ist 9 mm breit.
