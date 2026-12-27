# Teile aus den zwei Bestellungen

Die Mengen stammen aus den Artikelbezeichnungen. Lieferung, genaue Ausführung und Restbestand sind noch zu prüfen. Die Tabelle enthält ausschließlich technische Angaben.

| Pos. | Bestellte Teile | Einsatz oder offener Punkt |
| --- | --- | --- |
| A01 | 5 × Schmierfett für Drucker | Erst nach Abgleich mit der Schmierstoffvorgabe für Wagen und Spindeln verwenden |
| A02 | TUZUK GT2, 5 m × 9 mm, Teilung 2 mm, 8 × 20-Zahn-Scheibe für 5-mm-Welle | Kandidat für A/B. 40 mm Riemenweg pro Umdrehung. Vor Zuschnitt beide Wege auslegen |
| A03 | 25 × M5-Sicherungsmutter DIN 985 A2 | Mutterhöhe, überstehendes Gewinde und Freigang prüfen |
| A04 | HOLMOL 360 Gewindeeinsätze M2 bis M6 | Einsatzlängen und reale Außendurchmesser für die Bohrungen messen |
| A05 | 5 × Heizpatrone, laut Angebot 24 V und 70 W | Reserve. Keine Freigabe für den Originalkopf. Maße, Heizblock, Leitungen und Schaltausgang offen |
| A06 | 50 × M3 × 12, Linsenkopf TX | Kleinteile |
| A07 | Saipor 5 × glatte Umlenkrolle, Bohrung 3 mm, für **6-mm-Riemen** | Für den 9-mm-Trieb zunächst aussortieren. Tatsächliche Lauffläche zwischen den Borden messen |
| A08 | 50 × M3 × 6, Linsenkopf TX | Kleinteile |
| A09 | 22 × 90°-Winkel für 2020, Nut 6 laut Angebot | Nut und Nutensteine mit den vorhandenen V-Slot-Profilen vergleichen |
| A10 | 50 × M4 × 12, Linsenkopf Innensechskant | Wagenbefestigung nur nach Prüfung von Plattendicke, Gewindetiefe und Eingriff |
| A11 | 4 × QUARKZMAN GE5C, angegeben 5 × 14 × 4 mm | Drei Gelenke und ein Ersatz. Innen- und Außenringbreite getrennt messen |
| A12 | 1 × CNCMANS MGN12H, 350 mm mit Wagen | Zusatzteil. Funktion offen. Eine 350-mm-Schiene allein erlaubt keine 420 mm Wagenweg |
| A13 | 50 × M3 × 20, Linsenkopf TX | Kandidat für den Musterdeckel, passende M3-Muttern separat prüfen |
| A14 | 10 × PATIKIL Aluhülse für M5, innen 5,2 / außen 8 / Länge 5 mm | Nur am Innenring auflegen, Winkelbewegung und Schraubenlänge prüfen |
| A15 | 4 × JiGiU V-Slot 2020, 400 mm | Dieselben vier Profile aus der Beschreibung, nur einmal gezählt |
| A16 | 20 × M5 × 20, Linsenkopf Innensechskant | Klemmlänge vor Einbau berechnen |
| B01 | 1 × Ausi Eddy Coil V1.0, I²C laut Angebot | Originalkopf, Stecker, Versorgung und geeigneter Controller noch zu identifizieren |

## Was vor der Konstruktion auffällt

**Der Riemen und die glatten Rollen haben unterschiedliche Nennbreiten.** Für beide Riemenebenen ein gemeinsames Breitenmaß festlegen. Die 20-Zahn-Räder mit 5-mm-Bohrung sind Antriebsscheiben. Um sie als frei laufende Umlenkung zu verwenden, wäre eine passende Lagerung erforderlich. In den Bestellungen ist kein kompletter 9-mm-Umlenksatz erkennbar. Jeden Zahn- und Rückenkontakt, Achsdurchmesser und Flanschabstand im Laufplan zuordnen. Die fünf Meter bis dahin ungeteilt lassen.

**Den Eddy als separates Sensormodul planen.** Die Bestellseite nennt die Coil-Variante. Vor der Verdrahtung den tatsächlichen Aufdruck und die Schnittstelle am Kopf prüfen. Das große BTT-Board und ein BTT Pi V1.2 sind vorhanden. Die vorgesehene kurze I²C-Verbindung am Kopf ist daher noch offen. Für die spätere Kalibrierung sind die [Klipper-Hinweise zum Wirbelstromsensor](https://www.klipper3d.org/Eddy_Probe.html) und die [BTT-Unterlagen zur Eddy-Familie](https://github.com/bigtreetech/Eddy) relevant. Die Unterlagen belegen die Kompatibilität des gelieferten Moduls noch nicht.

**Das M5-Paket ist knapp.** Zwei 5-mm-Hülsen und ein 6-mm-Innenring benötigen zusammen 16 mm. Eine M5 × 20 lässt dann nur 4 mm für sämtliche Halterwangen, Scheiben, Mutter und Gewindeüberstand. Für diesen Aufbau ist sie zu kurz. Die endgültige Schraubenlänge ergibt sich aus dem realen Aufbau.
