# Messstand am Neptune 4 Max

**Frühere Studie 02 mit korrigierter Schienenrichtung.** Die druckbaren Konsolen und die aktuellen Auflageorte stehen in [Montage 06](../druck/06/README.md). Die Draufsicht in der Messskizze zeigt bereits die Auflageorte aus 06.

![Seitenansicht und Draufsicht mit bestätigten Abständen und vorläufigen Befestigungspunkten](bilder/Messpunkte.svg)

Alle Längen in mm. Blick vom hohen Bügel zur LED. Die Mitte der vorderen Gehäusekante liegt bei X = 0, Y = 0 und die Oberseite des Gehäuses bei Z = 0. X wächst nach rechts, Y nach hinten, Z nach oben. Diese Maschinenkoordinaten dienen der Konstruktion.

| Teil | Angabe des Erbauers | Verwendung |
| --- | --- | --- |
| Gehäuse | B 520 × T 635 | Entwurf 02 setzt oben die Gehäusebreite an. In 04b wird die obere Breite separat berechnet |
| Innenkanten der oberen Y-Profile | 443 bis 444 | In 04b beide Werte geprüft. Der Abstand der Z-Wagen ist ein eigenes Maß |
| Hoher Bügel vorn | P 812 | Oberkante über dem Deckel |
| Y-Profile | H 677 | **Oberkante des Profils**, die Schiene liegt darüber |
| Altes Spindelgegenlager an der LED-Seite | Höhe 62, Breite 40, Rückkantung 20 nach vorn, Lochmitte 40 ab Unterkante | Für das Bestandsmodell. Blechstärke, genaue Kontur, Unterkante und Lagerdurchmesser offen |
| Außenstreben | 657 Rohr, je ca. 25 sichtbarer Überstand mit Schraubauge | Außenlänge grob 707. Die Mitte jeder Bohrung liegt innerhalb des Endstücks |
| Z-Führungen | Zwei Originalsäulen, dritte vorne rechts. A 444 und Y 297 | Beides freie Abstände zwischen Wagenkanten |
| Ein gemessener Wagen | 34 breit × 58 hoch | Als Hülle für die drei Z-Wagen übernommen. Gleichheit aller drei prüfen |
| Schrauben über die seitlichen Wagen | innen 455, außen 505 | Messkanten unklar. Keine Bohrschablone daraus abgeleitet |
| Bett und Spindeln | Platte 430 × 430, vier T8 mit 600 Länge | Drei Einzelantriebe und eine Reservespindel. Gewicht und Vorschub offen |
| Motoren | 42-34 und 42-40 | Der größte Motor ganz hinten rechts auf Foto 10 bleibt außen vor |
| Druckkopf und Elektronik | Serienkopf Neptune 4 Max, ausschließlich Ausi Eddy Coil V1.0, großes BTT-Board, separates 24-V-Netzteil | Flachbandkopf und BTT Pi V1.2 bestätigt. Separates Toolboard fehlt |

## Weshalb das Lochbild noch offen ist

Aus 444 freier Weite und 34 Wagenbreite folgen bei zwei gleichen Wagen **478 Achsabstand**. Falls die 455 und 505 jeweils von Schraubenmitte zu Schraubenmitte gemessen wurden, ergeben sich (455 + 505) / 2 = 480 Achsabstand und (505 − 455) / 2 = 25 Querabstand je Wagen. Eine Messung über Schraubenkanten ergibt andere Werte. Die 2 mm Differenz beim Achsabstand sind für fest verschraubte Halter relevant. Die vorhandene [26-mm-Schablone](../druck/README.md) prüft lediglich ein mögliches Lochbild.

Die absoluten Positionen der Pfosten lassen sich aus den beiden freien Abständen alleine nicht bestimmen. Die vordere rechte Schiene sitzt auf der Rückseite des Pfostens. Der Wagen zeigt zur LED und reicht im Modell bis Y = 20 + 28 = 48. Der freie Abstand von 297 ergibt für die vordere Kante der seitlichen Wagen Y = 345. Mit dem angenommenen Aufbau von 38 bis zur Säulenmitte folgt Y = 383. Diese drei Y-Koordinaten sind abgeleitete Modellwerte.

## Was als Nächstes viel klärt

1. **Streben** an beiden ausgebauten Rohren direkt zwischen den Mittelpunkten der zwei kleinen Durchgangslöcher messen. Bei gleich großen Löchern geht auch die gleiche Lochkante an beiden Enden. Dazu Rohrdurchmesser, Bohrungsdurchmesser, Dicke des Auges und ein Foto mit Maßstab. Die Lager an der LED-Seite bleiben bei dieser Messung außen vor.
2. **Kopf** mit Düse und Original-Montageplatte von hinten, seitlich und unten mit Maßstab aufnehmen. Wichtig sind die Breite im Bereich der Y-Profile, Abstand der Düse von der Anlagefläche nach vorn und nach unten, Schraubenraster, Kabelstecker und freier Platz hinter der Düse. Oberseite Y-Schiene, Oberseite Y-Wagen und Mitte des X-Wagens relativ zur Oberkante des Y-Profils messen.
3. **Z-Wagen** Lochabstand an nur einem Wagen quer und längs mit dem Messschieber prüfen. Bei gleich großen Bohrungen den Abstand über die Außenkanten messen und einen Bohrungsdurchmesser abziehen. Auf die beiden anderen Wagen übertragen. Abstand von Gehäusefront bis zur vorderen Kante des rechten Seitenwagens und bis zur hinteren Kante des vorderen Wagens messen. Außerdem die lichte Weite der nackten Säulen und die Breite außen über beide Y-Profile aufnehmen.
4. **Z-Last** das kalte ausgebaute Bett mit Magnetauflage, Druckplatte, Isolierung und Anschlusskabel wiegen. Träger und weitere bewegte Teile getrennt notieren. Bei einer losen T8-Mutter die Mutter gegen Verdrehen halten, Spindel fünfmal drehen, axialen Weg durch fünf teilen. Mutter, Lager, Kupplung und Motorwelle samt Abmessungen festhalten.
5. **Elektronik** Fotos von Beschriftung und Steckern der Eddy Coil sowie Modell und Revision des BTT-Boards, Treibertypen und Motoretiketten. Für das Netzteil genügt das äußere Typenschild. Nur am kalten, vom Netz getrennten und gegen Absinken gesicherten Aufbau arbeiten. Offene Leitungen vor Inbetriebnahme fachgerecht zuordnen und sichern.
