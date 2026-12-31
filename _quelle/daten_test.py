"""Werte aus dem Test des Speedster Turbo, sport auto 12/2004, Seite 36 bis 39, und die Liste aller Testberichte."""
BESCHLEUNIGUNG = [(40, 1.4), (60, 2.3), (80, 3.4), (100, 4.9), (120, 6.3), (140, 8.5), (160, 10.7), (180, 13.1), (200, 17.1)]
ELASTIZITAET = [(100, "1,6", "2,3"), (120, "3,4", "4,8"), (140, "5,1", "7,2"), (160, "7,5", "9,7"), (180, "10,1", "12,6")]
PUNKTE = [("Kleiner Kurs Hockenheim", "1.11,7 min", 10), ("Slalom, 18 Meter", "74,0 km/h", 10), ("Bremsen aus 100 km/h, warm", "33,8 m", 10), ("Leistungsgewicht", "3,5 kg/PS", 9), ("0 auf 100 km/h", "4,9 s", 8), ("Preis-Leistungs-Verhältnis", "", 8)]
BESTENLISTE = [("Projekt Opel Speedster", 55), ("Cargraphic 911 GT3 RSC", 51), ("Donkervoort D8 Widetrack", 48), ("Ferrari Challenge Stradale", 43), ("Smart Roadster-Coupé", 21)]
RUNDE = [("Zielgerade, vor dem Bremspunkt", 182, ""), ("Nordkurve", 135, "1,3 g"), ("Querspange", 167, "1,0 g"), ("Ausgang Querspange", 88, "1,3 g"), ("Eingang Motodrom", 125, "1,2 g"), ("Sachskurve", 88, "1,35 g"), ("Senke", 105, "1,4 g"), ("Südkurve", 108, "1,35 g")]
BREMSEN = [("aus 100 km/h, kalt", "36,7 m", "10,5 m/s²"), ("aus 100 km/h, warm", "33,8 m", "11,4 m/s²"), ("aus 200 km/h, warm", "132,7 m", "11,6 m/s²")]
UMBAU = ["Schmiedekolben statt der gegossenen Serienkolben", "Nockenwellen mit längeren Einlasszeiten", "Größerer Ladeluftkühler mit zusätzlichem Lufteinlass unter der Hutze", "Angepasste Motorelektronik", "Sportendschalldämpfer",
         "Doublesixx-Gewindefahrwerk, High- und Low-Speed-Druckstufe getrennt einstellbar, abgestimmt mit Bauer Fahrwerkstechnik", "Gelochte Bremsscheiben vorn mit Sportbelägen", "17-Zoll-Radsatz mit Bridgestone Potenza RE 540 S", "Kürzere Achsübersetzung für mehr Zug aus engen Kehren"]
TECHNIK = [("Motor", "Reihenvierzylinder mit Turbolader und Ladeluftkühler, 1.998 cm³, 16 Ventile, zwei obenliegende Nockenwellen"), ("Bohrung x Hub", "86 x 86 mm"), ("Verdichtung", "8,8 : 1"), ("Ladedruck", "maximal 1,2 bar"),
           ("Leistung", "195 kW / 265 PS bei 5.650/min"), ("Drehmoment", "395 Nm bei 3.400/min"), ("Literleistung", "132,6 PS je Liter"), ("Antrieb", "Hinterradantrieb, Fünfganggetriebe"), ("Übersetzungen", "3,58 / 2,02 / 1,35 / 0,97 / 0,79, Achse 3,92"),
           ("Fahrwerk", "Vorn Doppelquerlenker, hinten Quer- und Schräglenker, Stabilisatoren vorn und hinten"), ("Bremsen", "Innenbelüftete Scheiben, 308 mm vorn, 288 mm hinten, ABS"), ("Reifen", "215/45 ZR 17 auf 7,5 Zoll vorn, 235/40 ZR 17 auf 9 Zoll hinten"),
           ("Länge x Breite x Höhe", "3.786 x 1.708 x 1.027 mm"), ("Radstand", "2.330 mm"), ("Spur", "1.450 mm vorn, 1.490 mm hinten"), ("Gewicht, vollgetankt", "915 kg, Verteilung 38 : 62"), ("Höchstgeschwindigkeit", "250 km/h"),
           ("Testverbrauch", "12,2 l/100 km Super Plus, minimal 9,8, maximal 16,2"), ("SPAX-Index von sport auto", "4,2"), ("Messbedingungen", "Luft 21 °C, Asphalt 26 °C, 1.023 mbar")]
# Titel, Quelle, Text, Werte, Datei, Vorschaubild, weitere Links
BERICHTE = [
 ("Opel Speedster Turbo", "sport auto, Heft 12/2004, Seite 36 bis 39: „Flunder-Heiler“",
  "„Der Projekt Opel-Speedster Turbo ist eine Bombe“, schrieb Tester Jens Dralle. Mit 55 von 60 Punkten stand der Wagen damals auf Platz 1 der sport auto-Bestenliste. Bis 200 km/h brauchte das Serienmodell fast sechs Sekunden länger.",
  [("Kleiner Kurs Hockenheim", "1.11,7 min"), ("18-Meter-Slalom", "74,0 km/h"), ("0 auf 100 km/h", "4,9 s"), ("0 auf 200 km/h", "17,1 s"), ("Bremsweg aus 100 km/h, warm", "33,8 m"), ("Höchstgeschwindigkeit", "250 km/h")],
  "speedsterturbo.pdf", "speedsterturbo-1.jpg", [("test-speedster.html", "Alle Messwerte und Technik"), ("speedster.html", "Zum Speedster")]),
 ("Opel Speedster Turbo mit 258 PS", "Autotuning Sonderheft 2005, Seite 59: „Leistung in allen Lagen“",
  "Firmenporträt mit dem Tuning-Programm für Speedster, Astra, Signum und Vectra und der Rundenzeit auf dem kleinen Kurs. Der 2.0 Turbo leistet in zwei Stufen bis 190 kW / 258 PS, die Dieselmotoren reichen vom 1.3 CDTI bis zum 3.0 V6 CDTI mit 156 kW / 212 PS.",
  [("Kleiner Kurs Hockenheim", "1.11,62 min")], "autotuningspezial05.pdf", "autotuningspezial05-1.jpg", [("speedster.html#motorsport", "Zu den Motorsport-Umbauten")]),
 ("Opel Signum 3.0 V6 CDTI", "sport auto: „Kombi ohne Kasten“",
  "Fahrbericht zur Leistungsstufe I durch Programmierung des Seriensteuergeräts, ohne Zusatzsteuergerät. Auf 100 km/h war das Serienmodell eine Sekunde langsamer. Das maximale Drehmoment liegt bei 2.200/min an. Von außen verraten nur Tieferlegungsfedern und 18-Zoll-Räder den Umbau.",
  [("Leistung", "156 kW / 212 PS"), ("Drehmoment", "435 Nm"), ("0 auf 100 km/h", "8,5 s"), ("Höchstgeschwindigkeit", "230 km/h"), ("Leergewicht", "1.670 kg"), ("SPAX-Index", "8,2")],
  "signum30cdti.pdf", "signum30cdti-1.jpg", [("opel-diesel.html#vectra-c-signum", "Zu den Dieselmotoren")]),
 ("Opel Astra Turbo Coupé", "sport auto, Heft 3/2003, Seite 49: „Out of Rosenheim“",
  "Fahrbericht zur Leistungsstufe II mit großem Ladeluftkühler und geändertem Endtopf. Der Motor zieht laut sport auto schon ab Leerlaufdrehzahl ohne spürbares Turboloch. Von 80 auf 120 km/h war der Wagen gut drei Sekunden schneller als die Serie. Sprint auf 100 km/h und Höchstgeschwindigkeit sind Herstellerangaben.",
  [("Leistung bei 5.800/min", "190 kW / 258 PS"), ("Drehmoment bei 2.900/min", "395 Nm"), ("80 auf 120 km/h, 5. Gang", "6,4 s"), ("0 auf 100 km/h", "ca. 6,2 s"), ("Höchstgeschwindigkeit", "260 km/h"), ("Literleistung", "129,1 PS/l")],
  "astraturbocoupe.pdf", "astraturbocoupe-1.jpg", [("astra-zafira-opc.html", "Zum Astra / Zafira OPC")]),
 ("Opel Omega Caravan Turbo", "Extra Tuning, Heft 25/1992, Seite 122 bis 124: „Werner – Beinhart“",
  "Vergleich dreier Omega-Umbauten auf dem kleinen Kurs in Hockenheim, gefahren vom damaligen Formel-3-Vizemeister Marco Werner. Der Dreiliter-24V mit Turbolader und Ladeluftkühler von Projekt Opel war mit 350 PS der stärkste der drei und auf 100 km/h der schnellste.",
  [("Leistung bei 5.300/min", "257 kW / 350 PS"), ("Drehmoment bei 3.600/min", "490 Nm"), ("0 auf 100 km/h", "6,1 s"), ("0 auf 200 km/h", "23,6 s"), ("80 auf 120 km/h, 5. Gang", "9,5 s"), ("Höchstgeschwindigkeit", "260 km/h")],
  "omegacaravanturbo.pdf", "omegacaravanturbo-2.jpg", [("opel-benzin.html#omega-a-senator-b", "Zum Omega A / Senator B")])]
STIMMEN = [("Da kannst Du Dich 100% drauf verlassen.", "Fahrer von zwei Omega B und einem Vectra B", "Motor-Talk, 2006", "https://www.motor-talk.de/forum/erfahrung-mit-tuning-von-projekt-opel-t1152232.html"),
           ("… mit dem Service und der Technik was dort verbaut wird sehr zufrieden", "Fahrer mit Phase 3+", "Vectra-Portal, Januar 2007", "https://vectra-online.de/index.php?thread/25790-projekt-opel/"),
           ("… war mehr als zufrieden damit", "Früherer Fahrer eines 3.0 24V Turbo von Projekt Opel", "Opel-Turbo.de, 2012", "https://www.opel-turbo.de/threads/opel-c30se-auf-turbo-umbauen.112041/"),
           ("… läuft ohne probleme und das schon seit etlichen TKM", "Über den Omega B 2.5 DTI eines Freundes", "Motor-Talk, 2007", "https://www.motor-talk.de/forum/erfahrungen-mit-der-firma-projekt-opel-t1350703.html")]
