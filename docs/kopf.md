# Originalkopf des Neptune 4 Max

Für den Kopf mit breitem Flachbandkabel sind fünf Befestigungspunkte an der X-Trägerplatte belegt. Ihre genaue Lage und die Kontur der Haube müssen noch am vorhandenen Kopf geprüft werden. Der [Fahrweg von 420 × 420 mm](flaeche.md) ist bisher mit einer vereinfachten Außenkontur berechnet.

## Was zum Bau der ersten Passprobe fehlt

![Messskizze mit Rückansicht der Trägerplatte und Seitenansicht des Kopfs](Kopfmass.svg)

1. **Originalplatte und Düse.** A bis F in mm messen. A und B sind horizontale Lochabstände, C und D reine Höhenunterschiede. E beginnt dort, wo der Kopf an der Platte anliegt. F endet an der Düsenspitze. Ein senkrechtes Foto der Plattenrückseite mit Lineal auf Höhe der Bohrungen zeigt, ob die Reihen mittig sitzen. Wenn die Platte lose ist, eignet sich auch ein Scan mit Lineal.
2. **Haube und Luftführung.** Den kalten Kopf mit kompletter Haube, Lüftern und eingestecktem, stromlosem Flachbandkabel von der Seite und von unten aufnehmen. Gesamtbreite und waagerechten Abstand von der Düsenachse bis zur vordersten Kante messen. Die tiefsten Luftauslässe und den Kabelbogen im Bild lassen.
3. **X-Wagen und Eddy.** An der Montagefläche des X-Wagens die Gewindemitten waagerecht und senkrecht messen. Das angenommene Raster von 26 × 26 mm ist zu prüfen. Von der Ausi Eddy Coil V1.0 beide Seiten mit Lineal, lesbarem Aufdruck und sichtbarem Stecker fotografieren.

Die Skizze zeigt die Bezüge schematisch. Bei seitlich versetzten Reihen auch den Versatz zur unteren Einzelschraube aufnehmen. Vor dem Bohren müssen Gewinde, Durchmesser, Plattendicke, Einschraubtiefe und Platz für Schraubenköpfe und Werkzeug feststehen. Zuerst eine dünne Schablone auf die Originalplatte legen und alle fünf Punkte vergleichen.

## Welche Teile belegt sind

- [ELEGOO zeigt die fünf Schrauben](https://wiki.elegoo.com/en/neptune/neptune-4-plus-max-fan-not-spinning) in den Bildern 11 bis 14. Zwei greifen von hinten an der Zugentlastung, eine weitere von hinten darunter. Die beiden äußeren Schrauben kommen von vorn. Die [vier seitlichen Schrauben des Lüfterträgers](https://wiki.elegoo.com/en/machines/neptune/maintenance/neptune-4-plus-4-max/extruder-gear-replacement) gehören zu einer anderen Verbindung. Die Frontabdeckung lässt sich separat abziehen. [Steckervarianten bei ELEGOO](https://us.elegoo.com/products/assembled-extruder-kit-for-neptune-4-plus-4-max).
- Der [STEP-Kopf von Shadow-_-Dancer](https://www.printables.com/model/783265-elegoo-neptune-4-maxplus-extruder-and-hotend-assem/files) enthält 16 gültige Festkörper. Für die Einbaustudie werden 15 davon verwendet. Der Seriensensor entfällt. Komplette Haube, Lüfterträger mit Luftkanälen und Kabelbogen fehlen.
- Für die vollständige Originalhaube wurde kein verifiziertes CAD-Modell gefunden. Die [Ersatzhaube von edward-sb](https://makerworld.com/de/models/1188925-elegoo-neptune-4-max-enhanced-extruder-housing) hat eine um 6 mm angehobene Unterkante und eine zusätzliche Lüftungsöffnung. Gerade am unteren Rand würde sie den Freiraum gegenüber dem Original überschätzen.

## Zwei STEP-Adapter im Vergleich

Die Modelle sind für den Neptune 4 Max vorgesehen. [Greenboy3D](https://wiki.greenboy3d.de/docs/Adapters%20and%203D%20Files/Elegoo/Elegoo%20Neptune%204%20Max/) beschreibt die Montage direkt auf der originalen Kopfplatte. Die Messwerte stammen aus den jeweiligen CAD-Körpern. Sie geben keine Fertigungstoleranzen an.

| Referenz | Äußere Bohrungen, Achsabstand | Innere Konturen, Achsabstand |
| --- | ---: | ---: |
| [Greenboy3D STEP](https://wiki.greenboy3d.de/3d-files/Adapter/Elegoo-Neptune-4-Max.step) | 60,000 mm bei Ø 3,4 mm | 15,000 mm bei Ø 6 mm |
| [Co Print STEP](https://github.com/coprint/AssemblingParts/blob/main/Elegoo/Neptune%204%20Max/Neptune%204%20Max%20Head%20Connection.STEP) | 59,613 mm bei ca. Ø 3,2 mm | 15,300 mm bei Ø 9,5 mm |

Die Abweichung von rund 0,39 mm beim äußeren Paar macht **A** zum ersten Kontrollmaß. Die inneren Konturen sind Stufen oder Freistellungen. Daraus lässt sich B nicht zuverlässig ableiten. Die Originalplatte bleibt die Referenz.

Für den [FreeCAD-Vergleich](../werkzeuge/kopfvergleich.py) beide STEP-Dateien unverändert unter den folgenden lokalen Namen ablegen. Das Skript prüft den Dateistand und misst die Zylinderachsen beider Adapter.

~~~bash
PYTHONPATH=/usr/lib/freecad/lib python3 werkzeuge/kopfvergleich.py \
  lokal/referenz/kopf/Greenboy-Neptune4Max.step \
  lokal/referenz/kopf/CoPrint_orig.step
~~~
