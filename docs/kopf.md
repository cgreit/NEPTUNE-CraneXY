# Originalkopf des Neptune 4 Max

Die sechs Aufnahmen der zweiten Serie zeigen den Flachbandkopf ohne vollständige Haube. Auf der Rückseite sieht man zwei Messingbuchsen an der roten Platine und eine einzelne darunter. **Drei hintere M3 befestigen den Kopf, zwei vordere M3 die Haube.** Die beiden Schrauben zur Befestigung des Hotends sitzen separat. Siehe die [Micro-Swiss-Anleitung, Schritte 2, 3 und 5](https://3d.nice-cdn.com/upload/file/M3108_Installation_Instructions.pdf). Der [neue Träger 05](kopf05.md) verwendet die drei hinteren Achsen als Ausgangspunkt.

## Welche Maße jetzt zählen

![Messskizze mit Rückansicht der Trägerplatte und Seitenansicht des Kopfs](Kopfmass.svg)

1. **B und C** am kalten Kopf prüfen. B ist der Mittenabstand der oberen beiden Buchsen. C ist die senkrechte Höhe der oberen Reihe über der einzelnen unteren Buchse. Den möglichen seitlichen Versatz der unteren Buchse gesondert messen. Die [Sichtprobe](../druck/vergleich/04_Kopf_Sichtprobe.stl) prüft 15 und 25,5 mm grob. Ein Foto senkrecht zur Rückseite mit Lineal auf Höhe der Buchsen hilft.
2. **E und F** an der tatsächlich vorgesehenen Kombination mit Micro Swiss kontrollieren. E geht von der Anlagefläche des Kopfs zur Düsenachse, F von der unteren Buchsenmitte senkrecht zur Spitze. Auflagehöhen aller drei Metallbuchsen und Überstand der Stecker messen. Die Platine darf keine Klemmkraft tragen.
3. **A und D** betreffen die alte Haubenbefestigung. Sie sind nur beim Vergleich mit der Serienhaube nötig. Für eine eigene Luftführung zählen Gebläsebreite, Dicke, Auslass, Lochbild und Kabelabgang beider Seiten.

Die Skizze ist schematisch. Es gibt keine maßstäbliche Fotovorlage. Gewinde, Einschraubtiefe, Schraubenköpfe und Zugang für Werkzeug vor jeder Fertigung bestätigen.

## Welche Teile belegt sind

- [ELEGOO zeigt die fünf Schrauben](https://wiki.elegoo.com/en/neptune/neptune-4-plus-max-fan-not-spinning) in den Bildern 11 bis 14. Zwei greifen von hinten an der Zugentlastung, eine weitere von hinten darunter. Die beiden äußeren Schrauben kommen von vorn. Die [vier seitlichen Schrauben des Lüfterträgers](https://wiki.elegoo.com/en/machines/neptune/maintenance/neptune-4-plus-4-max/extruder-gear-replacement) gehören zu einer anderen Verbindung. Die Frontabdeckung lässt sich separat abziehen. [Steckervarianten bei ELEGOO](https://us.elegoo.com/products/assembled-extruder-kit-for-neptune-4-plus-4-max).
- Der [STEP-Kopf von Shadow-_-Dancer](https://www.printables.com/model/783265-elegoo-neptune-4-maxplus-extruder-and-hotend-assem/files) enthält 16 gültige Festkörper. Für 04b werden 15 davon verwendet, für 05 noch zwölf. Der Seriensensor entfällt. Komplette Haube, Lüfterträger mit Luftkanälen und Kabelbogen fehlen.
- Für die vollständige Originalhaube wurde kein verifiziertes CAD-Modell gefunden. Die [Ersatzhaube von edward-sb](https://makerworld.com/de/models/1188925-elegoo-neptune-4-max-enhanced-extruder-housing) hat eine um 6 mm angehobene Unterkante und eine zusätzliche Lüftungsöffnung. Gerade am unteren Rand würde sie den Freiraum gegenüber dem Original überschätzen.

## Zwei STEP-Adapter im Vergleich

Die Modelle sind für den Neptune 4 Max vorgesehen. [Greenboy3D](https://wiki.greenboy3d.de/docs/Adapters%20and%203D%20Files/Elegoo/Elegoo%20Neptune%204%20Max/) beschreibt die Montage direkt auf der originalen Kopfplatte. Die Messwerte stammen aus den jeweiligen CAD-Körpern. Sie geben keine Fertigungstoleranzen an.

| Referenz | Äußere Bohrungen, Achsabstand | Innere Konturen, Achsabstand |
| --- | ---: | ---: |
| [Greenboy3D STEP](https://wiki.greenboy3d.de/3d-files/Adapter/Elegoo-Neptune-4-Max.step) | 60,000 mm bei Ø 3,4 mm | 15,000 mm bei Ø 6 mm |
| [Co Print STEP](https://github.com/coprint/AssemblingParts/blob/main/Elegoo/Neptune%204%20Max/Neptune%204%20Max%20Head%20Connection.STEP) | 59,613 mm bei ca. Ø 3,2 mm | 15,300 mm bei Ø 9,5 mm |

Die Abweichung von rund 0,39 mm beim äußeren Paar verlangt eine Kontrolle von **A** vor einer Übernahme der Serienhaube. Die inneren Konturen sind Stufen oder Freistellungen. Daraus lässt sich B nicht zuverlässig ableiten. Die Originalplatte bleibt die Referenz.

Für den [FreeCAD-Vergleich](../werkzeuge/kopfvergleich.py) beide STEP-Dateien unverändert unter den folgenden lokalen Namen ablegen. Das Skript prüft den Dateistand und misst die Zylinderachsen beider Adapter.

~~~bash
PYTHONPATH=/usr/lib/freecad/lib python3 werkzeuge/kopfvergleich.py \
  lokal/referenz/kopf/Greenboy-Neptune4Max.step \
  lokal/referenz/kopf/CoPrint_orig.step
~~~
