# ASA-Passproben für den K2 Plus

**Nur für Maß- und Bewegungsproben am Tisch.** Die Teile dürfen weder das Bett tragen noch als endgültige Halter am Drucker laufen. Alle STL liegen bereits flach mit den Bohrungen nach oben. In Millimetern importieren, ohne automatische Neuausrichtung und ohne Skalierung.

## 1. Platte A einmal drucken

[3MF mit vier getrennten Objekten](A_Druckplatte.3mf) · [Startanleitung](Start.txt)

Die Platte enthält 01, 01b, 02 und 04. Alternativ die benötigten STL einzeln wählen. Die 3MF enthält nur Geometrie in Millimetern. Eigenes Drucker- und Materialprofil auswählen. Bei schon gedruckten 01 und 02 nur die folgenden beiden Teile ergänzen.

- [01b · Wagenlehre 27 × 27](vergleich/01b_Wagen_27x27_zwei_Kerben.stl) mit zwei Kerben an einer Kante. Das 26er Gegenstück ist glatt. Beide Lehren auflegen und alle vier Gewinde gleichzeitig vergleichen. Bei zwei gleich großen runden Bohrungen den Abstand über die Außenkanten und die lichte Weite an den Innenkanten addieren und halbieren. Waagerecht und senkrecht getrennt messen. Die Lehren mit Spiel ersetzen diese Messung nicht.
- [04 · Sichtprobe Druckkopf](vergleich/04_Kopf_Sichtprobe.stl) mit einer Kerbe oben. 52 × 33,5 × 2 mm, drei Öffnungen Ø 3,6. Vor den kalten, stromlosen Kopf halten. Zwei Öffnungen oben mit 15 mm Abstand und eine mittig 25,5 mm tiefer. Frontal auf alle drei Buchsen schauen. Kontakt zu Platine, Steckern und Leitungen vermeiden. Nicht verschrauben, nicht als Bohrschablone verwenden. [Maßbezüge](../docs/kopf.md)

### Die beiden ursprünglichen Proben

![Wagenschablone links und Lochstreifen rechts](../docs/bilder/03_Passproben.png)

- [Wagenschablone](passproben/01_Wagen_26x26.stl) – 38 × 38 × 4 mm, vier Durchgänge Ø 4,6 mm im Raster 26 × 26 mm. Auf jeden Wagen auflegen und alle vier Bohrungen gleichzeitig vergleichen. Abstände vorzugsweise mit dem Messschieber kontrollieren. Die Schablone ist nur eine grobe Passprobe. **Keine M4 × 12 durch die 4-mm-Schablone einschrauben.** Es blieben 8 mm Überstand, die [HGH15CA-Referenz](https://hiwin.com/wp-content/uploads/2026/08/HIWIN-Linear-Guideway-Catalog-1.pdf#page=41) nennt M4 × 5.
- [GE5C-Lochstreifen](passproben/02_GE5C_14-0_bis_14-4.stl) – 114 × 26 × 4 mm. Die Kerbe markiert die Seite mit dem kleinsten Loch. Nach dem Abkühlen von der Punktseite prüfen. Mit dem größten Loch beginnen und den Außenring immer nur von Hand ansetzen. Bei Widerstand nicht weiterdrücken.

| Punkte | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| CAD-Ø in mm | 14,0 | 14,1 | 14,2 | 14,3 | 14,4 |

Gesucht ist das kleinste Loch, in das sich der Außenring ohne Kraft und ohne fühlbares Kippeln einsetzen lässt. Das Ergebnis gilt für genau dieses Filament, Profil und diese Drucklage. Bei starkem Elefantenfuß den unteren Rand getrennt prüfen.

## 2. Tischmuster mit Lagerdeckel

![Platte, schematisches GE5C-Lager und abnehmbarer Deckel](../docs/bilder/04_Tischmuster.png)

[Grundplatte](tischmuster/03a_GE5C_Tischmuster_Platte.stl) · [Deckel](tischmuster/03b_GE5C_Tischmuster_Deckel.stl) · [Beide Teile in Montageposition als STEP](../cad/03_GE5C_Tischmuster.step)

Die Grundplatte ist 74 × 40 × 8 mm groß. Der Deckel misst 24 × 40 × 3,2 mm. Der Lagerabstand von 40 mm zur Wagenmitte dient dem Tischversuch. Der Entwurf enthält weder Spindelmutter noch Bettgabel. Eine [GE5C-Referenztabelle](https://www.ibtinc.com/wp-content/uploads/2018/04/Bearings-Limited-Spherical-Plain-Bearing.pdf#page=7) nennt 5 mm Bohrung, 14 mm außen, 6 mm Innenringbreite und 4 mm Außenringbreite. Am gelieferten Lager alle vier Maße kontrollieren.

1. Erst wenn Loch 3 passt, die vorliegenden Dateien mit **14,2 mm Sitzdurchmesser** verwenden. Bei einer anderen Passung zuerst den Durchmesser in [tischmuster.toml](../daten/tischmuster.toml) anpassen und die Teile neu erzeugen. Das ganze Bauteil zu skalieren würde auch das Wagenlochbild verändern.
2. Außenring in die 4,2 mm tiefe Stufe einlegen. Die 0,2 mm nominelle Luft in der Tiefe dienen der Montageprobe. Der Deckel muss plan aufliegen. Kein Lager einpressen oder einkleben.
3. Deckel von Hand anlegen. Optional mit zwei M3-Durchgangsschrauben, passenden Muttern und Scheiben leicht fixieren. Die Klemmdicke beträgt 11,2 mm ohne Scheiben und Muttern. Eine M3 × 12 ist dafür zu kurz.
4. Eine passende glatte 5-mm-Achse von Hand durch den Innenring führen. Der Innenring muss kippen können, ohne an Deckel, Hülsen oder Grundplatte zu klemmen. Die Achse bleibt im späteren Entwurf horizontal, damit die Z-Kraft vorwiegend radial wirkt. Prüfen, ob der Außenring gehalten wird und ob die Hülsen ausschließlich am Innenring anliegen.
5. Rückmeldung mit der passenden Punktzahl, den Ringbreiten, dem Lochbild aller Wagen und einem Foto der Probe. Die endgültige Befestigung erfordert zusätzlich Last-, Wärme- und Dauertests.

## Slicerprüfung

Die beiden ursprünglichen Platten und die neue Platte A wurden getrennt in OrcaSlicer 2.5.3 mit dem lokalen K2-Plus-Profil, 0,4-mm-Düse, Generic ASA, 0,20-mm-Schichten, vier Wänden, 15 % Füllung, ohne Brim und mit ausgeschalteten Stützen berechnet. Das sind Testeinstellungen für kleine Muster.

| Druckplatte | Schichten | ASA laut Slicer | Stützen | Dauer inkl. Vorbereitung |
| --- | ---: | ---: | ---: | ---: |
| **A · alle vier Maßproben** | **20** | **15,6 g** | **0 g** | **ca. 49 min** |
| Nur 01 und 02 | 20 | 10,2 g | 0 g | ca. 36 min |
| Grundplatte und Deckel | 40 | 13,3 g | 0 g | ca. 41 min |

Alle sechs STL-Netze sind geschlossen. Für die genannten Platten meldete der Slicer keine Warnungen. Das ersetzt keine reale Passungs- oder Belastungsprüfung. Ein kalibriertes ASA-Profil für das verwendete Material wählen, den Bauraum geschlossen halten und Abluft bzw. Raumlüftung sicherstellen. Hinweise zur [Verarbeitung von ASA](https://help.prusa3d.com/article/asa_1809).
