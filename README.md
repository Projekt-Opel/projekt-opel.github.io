# projektopel.de

Website der Projekt Opel GmbH, ausgeliefert über GitHub Pages: https://projektopel.de (www.projektopel.de und projekt-opel.de leiten dorthin um).

**Live ist immer der Zweig `main`.** Die Seiten im Hauptverzeichnis werden aus `_quelle/` erzeugt und nicht von Hand geändert.

## Ändern

1. Inhalt in `_quelle/` ändern:
   - `daten.py`: Opel-Motoren, Audi/VW-Turbomotoren und alle Teile
   - `daten_andere.py`: Dieselmotoren von Audi, VW, BMW, Mercedes und Peugeot
   - `meldungen.json`: Archiv
   - `daten_test.py`: Testberichte, Messwerte des Speedster-Tests und Forenstimmen
   - `texte/`: Impressum, Datenschutz, AGB, Widerruf
   - `formular/senden.php`: Empfänger für die Formulare (läuft auf einem Webserver mit PHP, nicht auf GitHub)
   - `kurven.json`: Messwerte der Leistungskurven, übernommen aus den Datenblättern in `leistungskurven/`
   - `bauen.py`: Aufbau der Seiten, Menü, Startseite, Kontakt
2. `python3 _quelle/bauen.py` ausführen (braucht Python 3 und Pillow).
3. Änderungen in einem eigenen Zweig prüfen, dann nach `main` übernehmen. GitHub Pages veröffentlicht nach ein bis zwei Minuten.

Aussehen: `assets/stil.css`. Funktionen: `assets/seite.js`. Schrift: Archivo (SIL Open Font License), liegt in `assets/fonts/`.

## Regeln

- Keine Telefonnummer und keine Anschrift auf der Website und in den Datenblättern. Einzige Ausnahme ist das Impressum, dort ist die Anschrift Pflicht (§ 5 DDG). Kontakt nur über die Formulare und info@projektopel.de.
- Die Artikel-Scans in `testberichte/` zeigen wir mit schriftlicher Erlaubnis (Auskunft Martin Gossner, 31.12.2026). Telefonnummer und Straße sind darin entfernt. Weitere Scans nur mit Erlaubnis des Verlags.
- Keine Garantie auf Arbeiten und Teile versprechen. Der Satz zu den gesetzlichen Rechten bei Mängeln muss dabeistehen, sie lassen sich gegenüber Verbrauchern nicht ausschließen (§ 476, § 309 Nr. 8 BGB).
- Die Formulare öffnen das E-Mail-Programm, solange `FORMULAR_ZIEL` in `bauen.py` leer ist. Mit einer Adresse senden sie direkt, und die Datenschutzerklärung passt sich an. Dann auch `FORMULAR_BETREIBER` ausfüllen.
- Zitate aus Foren nur kurz, wörtlich und mit Link zur Quelle. Der Hinweis, dass die Beiträge ausgewählt und nicht überprüft sind, muss stehen bleiben (§ 5b Abs. 3 UWG).
- Keine Preise auf der Website und in den Datenblättern. Überall steht „Preis auf Anfrage“.
- Keine Dienste, Schriften, Karten oder Statistiken von anderen Anbietern einbinden. Sonst stimmt die Datenschutzerklärung nicht mehr und ein Cookie-Banner kann nötig werden.
- Über die Website werden keine Verträge geschlossen. Ein Bestell- oder Kaufknopf würde weitere Pflichten auslösen, zum Beispiel den Widerrufsbutton nach § 356a BGB.
- Die alten Adressen (`section=….html`, `pics/*.html`, `kontakt/kontakt.htm`) leiten auf die neuen Seiten um und sollen bleiben.

## DNS

| Name | Typ | Wert |
|---|---|---|
| projektopel.de | A | 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 |
| projektopel.de | AAAA | 2606:50c0:8000::153, 2606:50c0:8001::153, 2606:50c0:8002::153, 2606:50c0:8003::153 |
| www | CNAME | projekt-opel.github.io. |

Die Mail-Einträge (MX, SPF, DMARC) sind davon getrennt.
