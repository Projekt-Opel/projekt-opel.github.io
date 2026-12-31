"""Alle Fahrzeug-, Motoren- und Teiledaten der Website. Keine Preise: ueberall "Preis auf Anfrage"."""

EL = "Elektronik-Neuprogrammierung"
EK = "Elektronik, K&N-Sportluftfilter"
LD = "Leistungs- und Drehmomentoptimierung"
LLK_PDF = ("Ladeluftkühler ansehen", "pics/omegadtiladeluft.pdf")

def st(text, kw=None, ps=None, nm=None, stufe="", doks=(), offen=False):
    """Eine Ausbaustufe. kw/ps/nm: Zahl oder Text wie '+16'. offen=True: Leistungsdaten noch auf Anfrage."""
    return dict(text=text, kw=kw, ps=ps, nm=nm, stufe=stufe, doks=list(doks), offen=offen)

def mo(motor, serie, *stufen, kw=None):
    """Ein Motor: Bezeichnung, Serienleistung in PS, Ausbaustufen."""
    return dict(motor=motor, serie=serie, serie_kw=kw, stufen=list(stufen))

AN = "Ausführung und Leistungsdaten auf Anfrage"

DIESEL = [
 ("Insignia", "", [
   mo("2.0 CDTI", 110, st("Direkte Steuergeräteprogrammierung", 107, 145, 360, "I"), st("Direkte Steuergeräteprogrammierung", 131, 178, 385, "II")),
   mo("2.0 CDTI", 130, st("Direkte Steuergeräteprogrammierung", 131, 178, 385)),
   mo("2.0 CDTI", 160, st("Direkte Steuergeräteprogrammierung", 143, 194, 418)),
 ]),
 ("Astra G / H", "inkl. Eco4", [
   mo("1.7 DI", 68, st(EK, 69, 94, 214)),
   mo("1.7 DTI", 75, st(EL, 76, 103, 225)),
   mo("1.7 CDTI", 80, st(EL, 77, 105, 225)),
   mo("1.7 CDTI", 100, st(EL, 96, 130, 290, doks=[("Datenblatt", "leistungskurven/astra.pdf")])),
   mo("1.7 CDTI", 110, st(AN, offen=True)),
   mo("1.7 CDTI", 125, st(AN, offen=True)),
 ]),
 ("Astra G / Zafira A", "", [
   mo("2.0 DI", 82, st(EK, 78, 106, 252)),
   mo("2.0 DTI", 100, st(EK, 96, 131, 271)),
   mo("2.2 DTI", 125, st("Digitale Kennfeldprogrammierung extern, inkl. Einbau", 114, 155, 330)),
 ]),
 ("Astra H", "Modelljahr 2005, 16V", [
   mo("1.9 CDTI", 120, st(EL, 130, 177, 360)),
 ]),
 ("Astra H / Zafira B", "", [
   mo("1.9 CDTI", 150, st(EL, 132, 180, 357), st(EL + " mit Aufhebung der Geschwindigkeitsbegrenzung", 132, 180, 357)),
 ]),
 ("Alle Modelle mit 1.9 CDTI", "", [
   mo("1.9 CDTI", 100, st(EL, 99, 135, 305)),
   mo("1.9 CDTI", 120, st(EL, 110, 150, 320)),
 ]),
 ("Vectra C / Signum", "", [
   mo("1.9 CDTI", 150, st(EL, 134, 182, 365, doks=[("Datenblatt", "leistungskurven/19dthvec.pdf")])),
   mo("2.2 DTI", 125, st("Digitale Kennfeldprogrammierung extern, inkl. Einbau", 114, 155, 330)),
   mo("3.0 CDTI", 177,
      st("Elektronik-Änderung, Schaltgetriebe", 156, 212, 430, "I"),
      st("Elektronik-Änderung, Automatik", 153, 208, 390, "I"),
      st("Elektronik für großen Ladeluftkühler, nur Schaltgetriebe", 173, 235, 455, "II")),
   mo("3.0 CDTI ab Modelljahr 2006", 184, st(AN, stufe="I", offen=True)),
 ]),
 ("Vectra B", "", [
   mo("2.0 DI", 82, st(EK, 80, 108, 255)),
   mo("2.0 DTI", 100, st(EK, 98, 133, 276)),
   mo("2.2 DTI", 125, st(EK, 114, 155, 345)),
 ]),
 ("Astra F / Vectra A / B", "", [
   mo("1.7 TD", 68, st(LD, 63, 86, 162)),
   mo("1.7 TDS", 82, st(LD, 74, 100, 190)),
 ]),
 ("Omega B", "", [
   mo("2.0 DTI", 100, st(EK, 98, 133, 266)),
   mo("2.2 DTI", 120, st(EK, 112, 152, 320)),
   mo("2.5 TD", 130, st("Elektronik mit TÜV", 118, 160, 320, "I"),
      st("Elektronik, großer Ladeluftkühler, K&N-Sportluftfilter, inkl. Einbau und TÜV-Eintrag", 132, 180, 345, "II", [LLK_PDF])),
   mo("2.5 DTI Commonrail", 150, st("Elektronik-Änderung", 135, 184, 392, "I", [("Leistungskurve", "leistungskurven/omega25dti-stufe1.jpg")]),
      st("Elektronik, großer Ladeluftkühler, K&N-Sportluftfilter, inkl. Einbau und TÜV-Eintrag", 149, 203, 435, "II", [("Datenblatt", "leistungskurven/datenblattomegadti.pdf"), LLK_PDF])),
 ]),
 ("Agila", "", [mo("1.3 CDTI", 70, st(EL, 70, 95, 225))]),
 ("Corsa B", "", [
   mo("1.5 TD", 67, st(LD, 62, 84, 166, "I"), st("Wie Stufe I, zusätzlich Ladeluftkühler und Ladedruckanpassung, inkl. Einbau", 70, 95, 174, "II")),
 ]),
 ("Corsa C / D, Meriva", "", [
   mo("1.3 CDTI", 75, st(EL, 76, 103, 225)),
   mo("1.3 CDTI", 90, st(AN, offen=True)),
   mo("1.7 DTI", 75, st(EL, 76, 103, 235)),
   mo("1.7 CDTI", 100, st(AN, offen=True)),
   mo("1.7 CDTI", 125, st(AN, offen=True)),
 ]),
 ("Tigra", "", [mo("1.3 CDTI", 70, st(EL, 70, 95, 225))]),
 ("Antara / Chevrolet Captiva", "", [
   mo("2.0 CDTI", 150, st(EL, 136, 185, 382, doks=[("Datenblatt", "leistungskurven/Antara20.pdf")])),
 ]),
 ("Frontera", "", [
   mo("2.5 TD", 115, st("Elektronik", 105, 143, 315)),
   mo("2.8 TD", 113, st(LD, 99, 135)),
   mo("2.2 DTI", 115, st(EK, 112, 152, 325)),
 ]),
 ("Monterey / Isuzu Trooper", "", [mo("3.0 DTI", 159, st("Elektronik", 134, 182, 375))]),
 ("Sintra", "", [mo("2.2 DTI", 115, st(EK, 112, 152, 325))]),
]

NW = "Nockenwellen, Elektronik, inkl. Einbau"
KO = "Kompressor mit Ladeluftkühler, Elektronik, Auspuff"
BENZIN = [
 ("Speedster Turbo", "", [
   mo("2.0 Turbo", 200, st("Elektronik", 172, 234, 365, "I"), st("Ladeluftkühler-Bausatz, Endtopfänderung, Motronic, Montage", 190, 258, 395, "II", [("Alle Speedster-Teile", "speedster.html")])),
 ]),
 ("Astra / Zafira OPC", "", [
   mo("2.0 Turbo", "191 / 200", st("Elektronik", 172, 234, 365, "I"),
      st("Elektronik, großer Ladeluftkühler, K&N-Sportluftfilter, Endtopfänderung, Montage, TÜV", 190, 258, 395, "II", [("Alle OPC-Teile", "astra-zafira-opc.html")])),
 ]),
 ("GT", "", [mo("2.0 Turbo", 265, st("Elektronik", 224, 304, 417, "I", [("Datenblatt", "leistungskurven/gtstufe1.pdf")]))]),
 ("Astra H / Zafira B", "Fahrzeug muss zu uns gebracht werden", [
   mo("2.0 Turbo (Z20LEL)", 170, st("Elektronik", 162, 220, 330)),
   mo("2.0 Turbo (Z20LER)", 200, st("Elektronik", 172, 234, 365)),
   mo("2.0 Turbo OPC", 240, st("Elektronik", 208, 283, 380)),
 ]),
 ("Vectra C / Signum", "", [
   mo("2.0 16V Turbo", 175, st("Elektronik", "ca. 154", "210", 340, "I"), st(AN, stufe="II", offen=True)),
   mo("2.8 V6 Turbo (Z28NEL)", 230, st("Elektronik", 192, 261, 420)),
   mo("2.8 V6 Turbo OPC (Z28NET)", 255, st("Elektronik", 210, 286, 445, "I")),
   mo("2.8 V6 Turbo OPC (Z28NET)", 280, st(AN, stufe="I", offen=True)),
 ]),
 ("Calibra / Vectra A", "", [
   mo("2.0 Turbo (C20LET)", 204, st("Elektronik", 184, 250, 365, "I"),
      st("Elektronik, großer Ladeluftkühler, Endtopfänderung, inkl. Montage und TÜV", 200, 272, 393, "II"),
      st("Wie Stufe II, Spezial-Elektronik (bis 7.200/min)", 214, 291, 453, "III"),
      st("Großer Turbolader und weitere Maßnahmen", "bis 250", "340", 480, "IV", [("Alle Calibra-Teile", "calibra-turbo.html")])),
   mo("2.5 V6", 170, st("Kompressor, Ladeluftkühler, Elektronik und weitere Teile, inkl. Montage", 190, 258, 325, doks=[("Motorraum ansehen", "pics/calibrakompressor.jpg")])),
 ]),
 ("Vectra B i500", "", [
   mo("2.5 V6", 190, st("Kompressor mit Ladeluftkühler, Elektronik, Montage", 195, 265, 320, "I", [("Prüfstandsprotokoll", "leistungskurven/i500.pdf")]),
      st("Wie Stufe I, zusätzliche Modifikationen", 213, 290, 352, "II")),
 ]),
 ("Omega B", "", [
   mo("2.2 16V", 144, st("Nockenwellen, Einbau, diverse Einstellungen", 120, 163, 210), st("Wie zuvor, mit Elektronik-Änderung", 125, 170, 218)),
   mo("2.5 V6", 170, st(KO, 185, 252, 320, doks=[("Alle Omega-Teile", "omega-b.html")])),
   mo("2.6 V6", 180, st(KO, 190, 258, 330)),
   mo("MV6 (3.0)", 211, st("Elektronik, Auspuff-Endtopf, Sportfilter", 166, 226, 282),
      st("4 Nockenwellen, Elektronik *", 176, 240, 290), st(KO, 218, 296, 370, doks=[("Motorraum ansehen", "pics/omegav6kompressor98.jpg")]), st("Wie zuvor, mit Spezial-Kompressor", 240, 326, 405)),
   mo("3.2 V6", 218, st(KO, 216, 294, 385)),
 ]),
 ("Alle Modelle mit V6", "", [
   mo("2.5 V6", 170, st("4 Nockenwellen, Elektronik *", 148, 201, 245)),
   mo("2.6 V6", 180, st("4 Nockenwellen *", 150, 204, 248)),
   mo("3.2 V6", 218, st("4 Nockenwellen *", 171, 232, 302)),
 ]),
 ("Omega A / Senator B", "", [
   mo("3.0i 12V", 177, st("Turbo mit Ladeluftkühlung, Elektronik, Auspuff, Metallkatalysator, inkl. Einbau und TÜV", 208, 283, 404)),
   mo("3.0i 24V", "204 / 200", st("Turbo mit Ladeluftkühlung, zweiflutiger Krümmer, Auspuff, inkl. Einbau und TÜV", 216, 294, 445),
      st("Wie zuvor, zusätzlich Spezialkolben, elektronische Zusatzeinspritzung und Düsen", 250, 340, 470)),
 ]),
 ("Vectra B / Astra G", "", [
   mo("1.8 16V", 115, st(NW, "+18", "+24", "+18")),
   mo("1.8 16V (18XE1)", 125, st("Nockenwellen, inkl. Einbau", "+13", "+18", "+15")),
 ]),
 ("Fast alle Modelle mit 2.0i", "", [
   mo("2.0i 8V", 115, st("Nockenwelle, Elektronik, inkl. Einbau", 101, 138, "+22")),
   mo("2.0i 16V", 136, st(NW, 114, 155, "+16")),
 ]),
 ("Kadett E", "", [
   mo("2.0 16V", 150, st("Elektronik, weiteres auf Anfrage", "+8", "+11"), st("Hubraumerweiterung auf 2,3 Liter und weitere Maßnahmen", 150, 204, 251)),
 ]),
 ("Corsa B / Tigra", "", [
   mo("1.4 16V", 90, st(NW, "+16", "+22", 125)),
   mo("1.6 8V", 75, st("Nockenwelle, Elektronik, inkl. Einbau", "+12", "+16", "+16")),
   mo("1.6 16V", 106, st(NW, "+16", "+22", 150)),
 ]),
 ("Corsa C", "", [mo("1.8 16V", None, st("Nockenwellen, inkl. Einbau", "+13", "+18", "+15"))]),
]

NFZ = [
 ("Combo", "", [mo("1.7 DI", 65, st(EL, 67, 91, 190), kw=48), mo("1.7 DTI", 75, st(EL, 76, 103, 230), kw=55)]),
 ("Vivaro", "", [
   mo("1.9 DI", 82, st(EL, 78, 106, 235), kw=60),
   mo("1.9 DTI", 100, st(EL, 100, 136, 290), kw=74),
   mo("2.5 DTI", 135, st(EL, 125, 170, 370, doks=[("Prüfstandsprotokoll", "leistungskurven/viv25dti.pdf")]), kw=99),
 ]),
 ("Movano", "", [
   mo("1.9 DTI", 82, st(EL, 80, 109, 245), kw=60),
   mo("2.2 DTI", 90, st(EL, 88, 120, 315), kw=66),
   mo("2.5 DTI", 100, st(EL, 96, 130, 325), kw=74),
   mo("2.5 DTI", 114, st(EL, 109, 148, 346), kw=84),
   mo("2.8 TD", None, st("Mechanische Einstellungen für Leistung und Drehmoment", "+ ca. 20 %", None, "+ ca. 20 %")),
   mo("3.0 CDTI", 136, st(EL, 125, 170, 385), kw=100),
 ]),
]

EDS = "Geänderte Motorelektronik"
EDA = "Wie Stufe I, zusätzlich Edelstahlauspuff, K&N-Sportluftfilter"
VAG = [
 ("Audi / Seat / Skoda / VW", "", [
   mo("1.8 Turbo", 150, st("„Soft“-Version: Motorelektronik auf Originalstand 132 kW / 180 PS", 132, 180, 235), st(EDS, 142, 193, 332, "I"), st(EDA + " *", 155, 211, 345, "II")),
   mo("1.8 Turbo", 180, st(EDS, 150, 204, 360, "I"), st(EDA + ", für A3 *", 157, 214, 372, "II"), st(EDA + ", für TT Frontantrieb *", 157, 214, 372, "II")),
 ]),
 ("Audi S3", "", [mo("1.8 5V Turbo", 210, st(EDS, 185, 252, 390, "I"), st(EDA + " *", 195, 265, 405, "II"))]),
 ("Audi TT / S3 (225 PS)", "", [mo("1.8 5V Turbo", 225, st(EDS, 185, 252, 390, "I"), st(EDA + ", für S3 *", 195, 265, 405, "II"), st(EDA + ", für TT Quattro *", 195, 265, 405, "II"))]),
 ("Audi S4", "", [mo("2.7 5V Biturbo", 265, st(EDS, 228, 310, 540, "I"), st("Zweiflutige Edelstahl-Auspuffanlage ab Katalysator, 60 mm, Doppelendrohr 85 mm, K&N-Sportluftfilter, Spezial-Elektronik, V-max-Aufhebung", 238, 324, 563, "II"))]),
 ("Audi RS4", "", [mo("2.7 Biturbo", 380, st(EDS + ", V-max-Aufhebung", 310, 422, 550, "I"), st("Wie Stufe I, zusätzlich zweiflutige Edelstahl-Auspuffanlage ab Katalysator, 60 mm, K&N-Sportluftfilter", 316, 430, 552, "II"))]),
 ("Audi RS6", "", [mo("4.2 V8 Biturbo", 450, st(EDS + ", V-max-Aufhebung (Höchstgeschwindigkeit ca. 300 km/h)", 372, 506, 660))]),
]

def t(name, note="", doks=(), marke=""):
    """Ein Teil oder eine Leistung ohne Leistungsdaten."""
    return dict(name=name, note=note, doks=list(doks), marke=marke)

NICHT = "Ohne Straßenzulassung"
GEBER = "Montage des Gebers in Spezialausführung (keine Aufsetzgefahr) gegen Aufpreis"

SPEEDSTER = [
 ("Leistungsoptimierung", "Mit TÜV, Einstufung Euro 4", [
   t("Stufe I: ca. 172 kW / 234 PS und 365 Nm", "Neuprogrammierung der Motronic", [("Datenblatt", "leistungskurven/datenblattspeedster.pdf")]),
   t("Stufe II: ca. 190 kW / 258 PS und 395 Nm", "Motronic, Ladeluftkühler, Endtopfänderung, Montagen (ohne Hutze)", [("Datenblatt", "leistungskurven/datenblattspeedster.pdf")]),
   t("Ladeluftkühler-Bausatz", "Komplett mit Zusatz-Lufthutze", [("Bild", "pics/speedsterllkbausatz.jpg")]),
   t("Montage des Ladeluftkühler-Bausatzes", "Ohne Hutze"),
   t("Montage und Lackierung der Zusatz-Lufthutze"),
   t("Ladeluftkühler-Bausatz mit Endtopfänderung", "Inkl. Montage"),
   t("Umbau des Original-Endtopfes", "Inkl. Material, eventuell im Tausch"),
   t("Aus- und Einbau des Endtopfes am Fahrzeug"),
   t("Update-Programmierung der Motronic für Stufe II"),
   t("K&N-Sportluftfiltereinsatz"),
   t("Filter-Montage mit Strömungsoptimierung"),
 ]),
 ("Kupplung", "", [
   t("Verstärkte Druckplatte", "Keine Änderung erforderlich"),
   t("Verstärkte Mitnehmerscheibe", "Für die Straße"),
 ]),
 ("Fahrwerk", "", [
   t("Federnsatz, ca. 20 mm tiefer", "Für originale Dämpfer, inkl. Montage (nicht Turbo)"),
   t("Sport-Gewindefahrwerk „doublesixx“, 35–60 mm"),
   t("Sport-Gewindefahrwerk „doublesixx“, Zug- und Druckstufe verstellbar", "35–60 mm"),
   t("Montage Sport-Gewindefahrwerk", "Komplett, inkl. individueller Höheneinstellung"),
   t("Rennsport-Fahrwerk mit 3-fach-Verstellung", "Mit Ausgleichsbehälter", [("Bild", "pics/speedsterfahrwerk.jpg")]),
   t("Montage Rennsport-Fahrwerk", "Komplett, inkl. individueller Höheneinstellung"),
   t("Spurverbreiterung Alu, Vorder-/Hinterachse 10/30 mm", "Für Originalräder, Satz mit langen Radschrauben, inkl. Montage, wahlweise Versand"),
 ]),
 ("Räder und Reifen", "", [
   t("ATS DTC-Racing 7,5 / 9 x 17 Zoll, ET 25", "Exklusiv Projekt Opel, mit TÜV. Lochkreis 5x110, sehr leicht (6 / 9,2 kg), für 215er und 245er (vorn/hinten), Satz mit Kappen", [("Bild", "pics/speedsterbremse.jpg")]),
   t("Conti Sport Contact 2, 215/40 und 245/35 R 17", "Je 2 Stück"),
   t("Andere Marken und Größen"),
 ]),
 ("Bremsanlage", "Exklusiv Projekt Opel, mit TÜV (Eintrag bei uns)", [
   t("Bremsscheiben 308 x 25 mm, gelocht, Vorderachse", "Mit Adapter-Kit für Bremssattel, POS-Rennbremsbelag, Montage", [("Bild", "pics/speedsterbremse.jpg")]),
   t("Belagsatz PAGID „Langstrecke“", "Komplett Vorder-/Hinterachse"),
   t("Belagsatz Greenstuff", "Komplett Vorder-/Hinterachse"),
   t("Stahlflex-Bremsleitungen", "Satz komplett vorn und hinten"),
 ]),
 ("Aerodynamik", "", [
   t("Heckspoiler Projekt Opel", "Über die ganze Fahrzeugbreite, mit TÜV", [("Bild", "pics/speedsterheckspoiler.jpg")]),
   t("Kühlergrill-Einsatz Steinmetz", "Lieferbarkeit bitte anfragen"),
 ]),
 ("Zusatzinstrumente", "", [
   t("Cockpit-Blende für 3 Instrumente", "Kunststoff, mattschwarz"),
   t("Ladedruckanzeige mit Einbausatz"),
   t("Öltemperaturanzeige mit Geber (Schraube)", GEBER),
   t("Öldruckanzeige mit Geber"),
   t("Einbau mit Verkabelung", "Pro Instrument"),
 ]),
]
SPEEDSTER_MS = [
 ("Umbau auf Schmiedekolben", "", [
   t("Motor komplett mit Getriebe aus- und einbauen", "Inkl. Hinterbau ab- und anbauen"),
   t("Motor zerlegen und zusammensetzen", "Aggregate, Kupplung und Schwungscheibe ab- und anbauen, Dichtsätze oben/unten, Simmeringe, Kopfschrauben usw."),
   t("Motorblock zerlegen und zusammenbauen", "Block bohren und honen, 4 Turbo-Schmiedekolben, Haupt- und Pleuellager inkl. Schrauben"),
   t("Einbau von H-Schaft-Pleueln", "Aufpreis"),
   t("Kolbenboden-Spritzölkühlung", "Einbau von kalibrierten Düsen und Spezial-Hauptlagern, Aufpreis"),
   t("Ausbau der Ausgleichswellen (−5,5 kg)", "Aufpreis"),
   t("Bausatz Zusatz-Ölkühler", "Komplett mit Leitungen, Lieferbarkeit bitte anfragen"),
 ]),
 ("Leistungssteigerung ab Stufe III", "", [
   t("Stufe III: ca. 210 kW / 286 PS und 410 Nm", "Als Update, wenn Stufe II vorhanden: Motronic-Änderung"),
   t("Stufe III+: Kopfbearbeitung 16V"),
   t("Ventile reinigen, schleifen, Sitze drehen", "Für bearbeiteten Kopf"),
   t("Spezial-Nockenwellen Turbo", "Satz"),
   t("Stufe IV: großer Turbolader", "Mit geänderter Turbinen-/Verdichtergeometrie und separatem Abgaskrümmer, Lieferbarkeit bitte anfragen"),
 ]),
 ("Getriebe", "Getriebe angeliefert", [
   t("Umbau Achsübersetzung 3,95 : 1", "Inkl. Zahnrädersatz und Kleinmaterial"),
   t("Umbau Achsübersetzung 4,17 : 1", "Inkl. Zahnrädersatz und Kleinmaterial"),
   t("Differentialsperre bis 75 %", "Inkl. Einbau"),
 ]),
 ("Getriebe mit Aus- und Einbau am Fahrzeug", "", [
   t("Differentialsperre bis 75 %", "Inkl. Einbau"),
   t("Differentialsperre bis 75 % mit Achsübersetzung 3,95 : 1", "Inkl. Einbau"),
   t("Differentialsperre bis 75 % mit Achsübersetzung 4,17 : 1", "Inkl. Einbau"),
 ]),
 ("Sportreifen", "Eingeschränkte Alltagstauglichkeit", [t("Michelin oder Bridgestone, 215/45 und 235/40 R 17", "Je 2 Stück")]),
 ("Kupplung und Schwungscheibe", "", [
   t("Verstärkte Druckplatte", "Keine Änderung erforderlich"),
   t("Verstärkte Mitnehmerscheibe", "Für die Straße"),
   t("Torsionsgefederte Sinterscheibe", "Etwas rauer"),
   t("Schwungscheibe erleichtern (−40 %) und wuchten"),
   t("Verstärkte Kupplung", "Komplett mit Montage"),
 ]),
 ("TÜV", "", [t("Vorfahren beim TÜV auf Wunsch", "Zuzüglich Gebühren")]),
]

OPC = [
 ("Leistungsoptimierung", "Mit TÜV", [
   t("Stufe I: ca. 172 kW / 234 PS und 365 Nm", "Neuprogrammierung der Motronic, Aus- und Einbau, wahlweise Rückporto", [("Datenblatt", "leistungskurven/astrazafiraturboopc.pdf")]),
   t("Stufe II: ca. 190 kW / 258 PS und 395 Nm", "Motronic, Ladeluftkühler, Endtopfänderung, K&N-Filter, Montage", [("Datenblatt", "leistungskurven/astrazafiraturboopc.pdf")]),
   t("Ladeluftkühler-Bausatz", "Komplett", [("Bild", "pics/astraturbollk.jpg")]),
   t("Montage des Bausatzes", "Bei originaler Frontschürze"),
   t("Umbau des Original-Endtopfes", "Eventuell im Tausch"),
   t("Ladeluftkühler-Bausatz mit Endtopfänderung", "Inkl. Montage"),
   t("Update-Programmierung der Motronic für Stufe II"),
   t("K&N-Sportluftfiltereinsatz"),
 ]),
 ("Kupplung", "", [t("Verstärkte Druckplatte", "Keine Änderung erforderlich"), t("Verstärkte Mitnehmerscheibe", "Für die Straße")]),
 ("Fahrwerk", "", [
   t("Federnsatz H&R, ca. 35 mm tiefer, leichte Keilform", "Inkl. Montage und elektronischer Achsvermessung"),
   t("Federnsatz mit Koni-Dämpfern für die Vorderachse", "Einstellbar"),
   t("Komplettfahrwerk H&R mit Koni vorn und hinten", "Vorderachse einstellbar"),
   t("Montage Fahrwerk", "Inkl. elektronischer Achsvermessung"),
   t("KW-Gewindefahrwerk, 35–65 mm"),
   t("Montage Gewindefahrwerk", "Höheneinstellung, elektronische Achsvermessung"),
   t("Spurverbreiterung +30 mm, Hinterachse", "Für Originalräder, Satz mit langen Radschrauben, inkl. Montage, wahlweise Versand"),
 ]),
 ("Räder und Reifen", "", [t("Rad-/Reifenkombinationen")]),
 ("Bremsanlage", "Vorderachse mit Porsche-Sätteln, exklusiv Projekt Opel, mit TÜV (Eintrag bei uns)", [
   t("4-Kolben-Sattel, Bremsscheibe 2-teilig 322 x 32 mm, gelocht", "Sportbeläge, Bremsflüssigkeit DOT 5, mit Montage"),
   t("4-Kolben-Sattel als Bausatz", "Wie zuvor, ohne Bremsflüssigkeit"),
 ]),
 ("Aerodynamik", "", [t("Kühlergrill-Einsatz Steinmetz für Astra", "Inkl. Montage"), t("Kühlergrill-Einsatz Steinmetz für Zafira", "Inkl. Montage")]),
 ("Zusatzinstrumente", "", [
   t("Cockpit-Blende für 3 Instrumente", "Kunststoff, mattschwarz"), t("Ladedruckanzeige mit Einbausatz"), t("Öltemperaturanzeige mit Geber (Schraube)"),
   t("Öldruckanzeige mit Geber"), t("Einbau mit Verkabelung", "Pro Instrument"),
 ]),
 ("TÜV", "", [t("Vorfahren beim TÜV auf Wunsch", "Zuzüglich Gebühren")]),
]

OMEGA_MOTOREN = [
 ("Dieselmotoren", "", [
   mo("2.0 DTI", 100, st("Änderung der Motorelektronik, K&N-Filter", 98, 133, 266)),
   mo("2.2 DTI", 120, st("Änderung der Motorelektronik, K&N-Filter", 112, 152, 320)),
   mo("2.5 TD", 130, st("Änderung der Motorelektronik, inkl. Einbau", 118, 160, 320, "I"),
      st("Wie Stufe I, zusätzlich großer Ladeluftkühler mit Rohr- und Schlauchverbindungen, K&N-Filter, inkl. Montage und TÜV", 132, 180, 345, "II", [LLK_PDF])),
   mo("2.5 DTI Commonrail", 150, st("Änderung der Motorelektronik", 135, 184, 392, "I", [("Leistungskurve", "leistungskurven/omega25dti-stufe1.jpg")]),
      st("Wie Stufe I, zusätzlich großer Ladeluftkühler, K&N-Filter, Rohr- und Schlauchverbindungen, inkl. Montage und TÜV", 149, 203, 435, "II", [("Datenblatt", "leistungskurven/datenblattomegadti.pdf"), LLK_PDF])),
 ]),
 ("Benzinmotoren", "", [
   mo("2.2 16V", 144, st("Nockenwellen, inkl. Montage", 120, 163, 210), st("Wie zuvor, mit Elektronik-Änderung", 125, 170, 218)),
   mo("V6 2.5", 170, st("4 Nockenwellen, Elektronik *", "+23", None, 245), st("Kompressor mit Ladeluftkühler, Elektronik, Auspuff, Montage", 185, 252, 320)),
   mo("V6 2.6", 180, st("4 Nockenwellen *", "+18", None, 248), st("Kompressor mit Ladeluftkühler, Elektronik, Auspuff, Montage", 190, 258, 330)),
   mo("V6 3.0 (MV6)", 211, st("4 Nockenwellen, Elektronik *", "+21", None, 290),
      st("Kompressor-Bausatz (ca. 240 Teile), Montage aller Teile, Fahrzeugabstimmung, TÜV", 218, 296, 370, doks=[("Motorraum ansehen", "pics/omegav6kompressor98.jpg")]),
      st("Wie zuvor, mit größerem Kompressor, inkl. Montage", 235, 320, 405)),
   mo("V6 3.2", 218, st("4 Nockenwellen *", "+18", None, 302), st("Kompressor mit Ladeluftkühler, Elektronik, Auspuff, Montage", 216, 294, 385, doks=[("Motorraum ansehen", "pics/omegav6kompressor.jpg")])),
 ]),
]
OMEGA_TEILE = [
 ("Bausätze und Montage", "", [
   t("Ladeluftkühler-Bausatz 2.5 TD", "Mit Rohr- und Schlauchverbindungen, K&N-Filter", [LLK_PDF]),
   t("Kompressor-Bausatz MV6", "Ca. 240 Teile, zur Selbstmontage", [("Bild", "pics/omegav6kompressor98.jpg")]),
   t("Montage der V6-Nockenwellen"),
 ]),
 ("Räder und Reifen", "Omega B / A, Tagespreise", [
   t("18 Zoll: 8,5 x 18 ET 35/25 vorn und hinten", "Mit 235/40 ZR 18 Goodyear oder Conti, Satz"),
   t("18 Zoll: Hinterachse 10 x 18", "Mit 265/35 ZR 18, Satz"),
 ]),
 ("Zubehör", "", [
   t("Sportluftfilter K&N", "Mit Einbau"), t("Frontgrill", "3-teilig, ab Modelljahr 2000 einteilig"), t("Dachspoiler für Caravan", "Mit integrierter Bremsleuchte"),
   t("Distanzscheiben für die Hinterachse", "2 Stück à 15 mm, mit langen Radschrauben, inkl. Montage, wahlweise Versand"),
 ]),
 ("Fahrwerk", "", [t("Tieferlegungssatz H&R, ca. 30/25 mm", "Inkl. Montage und elektronischer Achsvermessung"), t("Federnsatz mit Bilstein-Dämpfern", "Für die Vorderachse")]),
]

CALIBRA = [
 ("Leistungsoptimierung", "Stufe I und II mit TÜV", [
   t("Stufe I", "Motronic-Änderung, inkl. TÜV-Eintrag"),
   t("Stufe II", "Motronic, Ladeluftkühler, Endtopfänderung, Montage, TÜV"),
   t("Stufe II für Fahrzeuge mit Klimaanlage", "Motronic, Ladeluftkühler, Endtopfänderung, Montage, TÜV"),
   t("Ladeluftkühler-Bausatz", "Komplett mit Rohr- und Schlauchverbindungen"),
   t("Ladeluftkühler-Bausatz für Fahrzeuge mit Klimaanlage", "Komplett mit Rohr- und Schlauchverbindungen"),
   t("Ladeluftkühler-Bausatz inkl. Montage und TÜV-Eintragung", "Auch für Fahrzeuge mit Klimaanlage"),
   t("Ladeluftkühler-Bausatz mit Endtopfänderung, inkl. Montage und TÜV", "Auch für Fahrzeuge mit Klimaanlage"),
   t("K&N-Sportluftfiltereinsatz"),
 ]),
 ("Leistungsoptimierung ab Stufe III", "", [
   t("Stufe III als Update", "Wenn Stufe II vorhanden: Motronic-Änderung"),
   t("Stufe III komplett", "Motronic, Ladeluftkühler, Endtopfänderung, K&N-Filter, Zündkerzen, Thermostat, inkl. Montage und TÜV-Eintrag"),
   t("Stufe III komplett für Fahrzeuge mit Klimaanlage", "Umfang wie zuvor"),
   t("Stufe III+: Kopfbearbeitung 16V"),
   t("Ventile reinigen, schleifen, Sitze drehen"),
   t("Spezial-Nockenwellen Turbo", "Satz"),
   t("Prüfstand-Einzelabstimmung"),
   t("Stufe IV: großer Turbolader, bis 250 kW", "Zusätzlich, im Tausch"),
 ]),
 ("Fahrwerk", "", [
   t("Federnsatz H&R, ca. 35 mm tiefer", "Montage, elektronische Achsvermessung"),
   t("Federnsatz mit Koni-Patrone für die Vorderachse", "Einstellbar"),
   t("Komplettfahrwerk H&R mit Koni vorn und hinten", "Einstellbar"),
   t("KW-Gewindefahrwerk"),
   t("KW-Gewindefahrwerk, spezielle Abstimmung", "Von außen einstellbar"),
   t("Montage Fahrwerk", "Elektronische Achsvermessung"),
 ]),
 ("Räder und Reifen", "", [
   t("7,5 x 16 Zoll, ET 35, 5-Stern", "Satz"), t("7,5 / 8 x 17 Zoll, ET 35, 6-Stern", "Satz"), t("8 x 17 Zoll, ET 38, 3-teilig, V2A poliert", "Satz"),
   t("Karosseriearbeiten Kotflügel/Radhaus, 16 oder 17 Zoll", "In Verbindung mit Felgen"),
   t("Goodyear F1, 215/45 und 235/40 ZR 17", "Satz"),
   t("Spurverbreiterung +30 mm für Originalräder", "Je Achse, inkl. Montage, wahlweise Versand"),
 ]),
 ("Aerodynamik", "", [
   t("Frontspoiler-Stoßstange"), t("Lackierung und Montage Frontspoiler-Stoßstange"), t("Heckschürze „Groundeffekt“"), t("Lackierung und Montage Heckschürze"),
   t("Heckschürze „Groundeffekt“ mit integriertem Flügel"), t("Dachspoiler mit integrierter Bremsleuchte"),
 ]),
 ("Zusatzinstrumente", "", [
   t("Cockpit-Blende für 3 Instrumente", "Metall, mattschwarz"), t("Ladedruckanzeige mit Einbausatz"), t("Öltemperaturanzeige mit Geber (Schraube)"),
   t("Öldruckanzeige mit Geber"), t("Einbau mit Verkabelung", "Pro Instrument"),
 ]),
 ("Auspuff und Katalysator", "", [
   t("Vorrohr Ø 70 mm, Turbolader bis Katalysator", "Auch für Originalanlage"), t("Dichtsatz", "Ring, Flansch"),
   t("Sportkatalysator, Metall, 100 cpi", "Eingang für Ø 70 mm"),
   t("Edelstahl-Endtopf Ø 63 mm, verschiedene Endrohre", "Mit TÜV"), t("Adapter für originalen Mitteltopf"), t("Edelstahl-Mitteltopf Ø 63 mm", "An Original-Katalysator, mit TÜV"),
   t("Katalysator-Ersatzrohr", "Nur für Fahrzeuge, die nicht im öffentlichen Straßenverkehr bewegt werden", marke=NICHT),
   t("Edelstahl-Auspuff Ø 70 mm ab Vorrohr", "Mittel- und Endtopf, Endrohr Ø 90 mm, mit Adapter an Original-Katalysator, Katalysator nicht enthalten", marke="Ohne TÜV"),
   t("Edelstahl-Auspuff Ø 70 mm mit 2 Endrohren Ø 70 mm", "Umfang wie zuvor", marke="Ohne TÜV"),
 ]),
 ("Kupplung", "", [
   t("Verstärkte Druckplatte", "Keine Änderung erforderlich"), t("Verstärkte Mitnehmerscheibe", "Für die Straße"), t("Satz verstärkte Druckplatte und Mitnehmerscheibe"),
   t("Torsionsgefederte Sinterscheibe", "Bedingt straßentauglich"),
 ]),
 ("Bremsanlage AP für die Vorderachse", "Exklusiv Projekt Opel, mit TÜV", [
   t("4-Kolben-Sattel, Bremsscheibe 2-teilig 304 x 28 mm, genutet", "Sportbeläge, Bremsflüssigkeit DOT 5, mit Montage"),
   t("AP-Bremsanlage als Bausatz", "Wie zuvor, ohne Bremsflüssigkeit"),
   t("Scheiben 330 x 28 mm, genutet", "Aufpreis, nur mit 17 Zoll möglich"),
   t("Sportbremsbeläge standard, µ 0,45", "Satz, im Kit enthalten"), t("Pagid blau / rot, Tourenwagen, µ 0,45", "Satz"), t("Carbon-metallic, sehr bissig, µ 0,50", "Satz"),
 ]),
 ("Bremsanlage Porsche für die Vorderachse", "Exklusiv Projekt Opel, mit TÜV", [
   t("4-Kolben-Sattel, Bremsscheibe 2-teilig 322 x 32 mm, gelocht", "Sportbeläge, Bremsflüssigkeit DOT 5, mit Montage"),
   t("Porsche-Bremsanlage als Bausatz", "Wie zuvor, ohne Bremsflüssigkeit"),
   t("Flexible Metall-Bremsleitungen", "Vorn und hinten"),
 ]),
 ("TÜV", "", [t("Vorfahren beim TÜV auf Wunsch", "Zuzüglich Gebühren")]),
]
