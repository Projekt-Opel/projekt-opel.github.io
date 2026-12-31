#!/usr/bin/env python3
"""Baut alle Seiten von projektopel.de aus den Daten in _quelle/. Aufruf: python3 _quelle/bauen.py"""
import json, os, re, sys
from html import escape as h
Q = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(Q); sys.path.insert(0, Q)
import daten as D, daten_andere as A, daten_test as T

URL = "https://projektopel.de/"
# Adresse des Formularempfängers (_quelle/formular/senden.php auf einem Webserver) und dessen Betreiber für die Datenschutzerklärung.
# Leer: Die Formulare öffnen das E-Mail-Programm des Besuchers mit der fertigen Nachricht.
FORMULAR_ZIEL = ""
FORMULAR_BETREIBER = ""
KURVEN = json.load(open(os.path.join(Q, "kurven.json")))
NAV_OPEL = [("opel-diesel.html", "Dieselmotoren"), ("opel-benzin.html", "Benzinmotoren"), ("speedster.html", "Speedster"), ("astra-zafira-opc.html", "Astra / Zafira OPC"),
            ("omega-b.html", "Omega B"), ("calibra-turbo.html", "Calibra Turbo"), ("vectra-raeder.html", "Vectra C / Signum Räder"), ("nutzfahrzeuge.html", "Nutzfahrzeuge")]
NAV_ANDERE = [("audi-vw-seat-skoda.html", "Audi / VW / Seat / Skoda"), ("bmw.html", "BMW"), ("mercedes.html", "Mercedes"), ("peugeot.html", "Peugeot")]
seiten = []

def anker(s):
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss"), ("Ä", "ae"), ("Ö", "oe"), ("Ü", "ue")): s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def seite(datei, titel, beschreibung, inhalt, index=True):
    def a(u, t, k=""): return f'<a href="{u}"{" aria-current=page" if u == datei else ""}{k}>{t}</a>'
    def gruppe(name, L):
        return f'<details{" class=aktiv" if any(u == datei for u, _ in L) else ""}><summary>{name}</summary><div>{"".join(a(u, t) for u, t in L)}</div></details>'
    voll = titel if datei == "index.html" else f"{titel} | Projekt Opel"
    canon = URL + ("" if datei == "index.html" else datei)
    kopf = "" if index else '<meta name="robots" content="noindex">\n'
    ld = ""
    if datei in ("index.html", "kontakt.html"):
        ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "AutomotiveBusiness", "name": "Projekt Opel GmbH", "url": URL,
             "email": "info@projektopel.de", "image": URL + "pics/speedster-vorne.jpg"}, ensure_ascii=False) + "</script>\n"
    html = f'''<!DOCTYPE html>
<html lang="de"{f' data-formular="{h(FORMULAR_ZIEL)}"' if FORMULAR_ZIEL else ""}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(voll)}</title>
<meta name="description" content="{h(beschreibung)}">
{kopf}<link rel="canonical" href="{canon}">
<meta property="og:title" content="{h(voll)}">
<meta property="og:description" content="{h(beschreibung)}">
<meta property="og:image" content="{URL}pics/speedster-vorne.jpg">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta name="theme-color" content="#57687c">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="preload" href="assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/stil.css">
{ld}</head>
<body>
<a class="sprung" href="#inhalt">Zum Inhalt springen</a>
<header class="kopf"><div class="breit">
<a class="logo" href="index.html"><img src="assets/logo.svg" alt="Projekt Opel GmbH, zur Startseite" width="232" height="48"></a>
<button class="menue-knopf" type="button" aria-expanded="false" aria-controls="nav">Menü</button>
<nav class="nav" id="nav" aria-label="Hauptmenü">{gruppe("Opel", NAV_OPEL)}{gruppe("Andere Marken", NAV_ANDERE)}{a("testberichte.html", "Testberichte")}{a("archiv.html", "Archiv")}{a("kontakt.html", "Kontakt")}{a("anfrage.html", "Preis anfragen", ' class="knopf"')}</nav>
</div></header>
<main id="inhalt">
{inhalt}
</main>
<footer class="fuss-seite"><div class="breit">
<div><h2>Projekt Opel GmbH</h2><p>Anfragen bitte per E-Mail oder Formular:<br><a href="mailto:info@projektopel.de">info@projektopel.de</a></p><p><a href="kontakt.html">Nachricht schreiben</a><br><a href="anfrage.html">Preis anfragen</a></p></div>
<div><h2>Opel</h2><ul>{"".join(f'<li><a href="{u}">{t}</a></li>' for u, t in NAV_OPEL)}</ul></div>
<div><h2>Andere Marken</h2><ul>{"".join(f'<li><a href="{u}">{t}</a></li>' for u, t in NAV_ANDERE)}</ul></div>
<div><h2>Rechtliches</h2><ul><li><a href="impressum.html">Impressum</a></li><li><a href="datenschutz.html">Datenschutz</a></li><li><a href="agb.html">AGB</a></li><li><a href="widerruf.html">Widerruf</a></li></ul>
<p style="margin-top:12px">In Zusammenarbeit mit <a href="https://loteclegacy.com/">LOTEC</a></p></div>
<div class="klein"><p>Eigenständiges Unternehmen, nicht mit der Opel Automobile GmbH oder anderen genannten Herstellern verbunden. Marken- und Modellnamen dienen nur der Beschreibung der Fahrzeuge.</p><p>© Projekt Opel GmbH</p></div>
</div></footer>
<script src="assets/seite.js" defer></script>
</body>
</html>
'''
    open(os.path.join(W, datei), "w", encoding="utf-8").write(html)
    if index: seiten.append(datei)

def kopf(titel, text=""):
    return f'<div class="seitenkopf"><div class="breit"><h1>{h(titel)}</h1>{f"<p>{text}</p>" if text else ""}</div></div>'

def zahl(x):
    m = re.search(r"\d+", str(x)) if x is not None else None
    return int(m.group()) if m else None

def ziel(serie, ps):
    n, s = zahl(ps), zahl(serie)
    if n is None: return None
    return (s + n if s else None) if str(ps).startswith("+") else n

def leistung(z):
    if z["offen"]: return "Auf Anfrage"
    kw, ps = z["kw"], z["ps"]
    if kw is None: return ""
    if "%" in str(kw): return str(kw)
    return f"{kw} kW" + (f" / {ps} PS" if ps is not None else "")

def nm(z):
    if z["nm"] is None: return ""
    return str(z["nm"]) + ("" if "%" in str(z["nm"]) else " Nm")

def position(modell, m, z):
    if "Wie zuvor" in z["text"]:
        i = m["stufen"].index(z); z = dict(z, text=z["text"].replace("Wie zuvor", m["stufen"][i - 1]["text"]))
    p = f"{modell}, {m['motor']}" + (f" ({m['serie']} PS)" if m["serie"] else "") + ": " + (f"Stufe {z['stufe']}, " if z["stufe"] else "") + z["text"].replace(" *", "")
    l = leistung(z)
    return p + (f" ({l})" if l and not z["offen"] else "")

def preis(pos): return f'<a class="preis" href="anfrage.html" data-pos="{h(pos)}">Preis auf Anfrage</a>'
def doks(L): return f'<span class="doks">{"".join(f"""<a href="{u}">{h(t)}</a>""" for t, u in L)}</span>' if L else ""

def motorgruppen(gruppen, marke="", nmserie=False):
    mx = max([ziel(m["serie"], z["ps"]) or 0 for g in gruppen for m in g[2] for z in m["stufen"]] + [zahl(m["serie"]) or 0 for g in gruppen for m in g[2]]) * 1.02
    o = []
    for name, zusatz, motoren in gruppen:
        r = []
        for m in motoren:
            for i, z in enumerate(m["stufen"]):
                s, t = zahl(m["serie"]), ziel(m["serie"], z["ps"])
                strich = ""
                if s and t and t > s: strich = f'<span class="strich" aria-hidden="true"><i style="width:{s/mx*100:.1f}%"></i><em style="left:{s/mx*100:.1f}%;width:{(t-s)/mx*100:.1f}%"></em></span>'
                serie = f"{m['serie']} PS" if m["serie"] else ""
                if m.get("serie_nm"): serie += f"<br>{m['serie_nm']} Nm"
                art = (f'<span class="stufe">Stufe {z["stufe"]}</span>' if z["stufe"] else "") + h(z["text"])
                suche = f"{marke} {m['motor']} {m['serie'] or ''} ps {z['text']}".lower()
                l = leistung(z)
                r.append(f'<tr{" class=folge" if i else ""} data-suche="{h(suche)}"><td class="c-motor">{h(m["motor"])}</td><td class="c-serie zahl">{serie}</td><td class="c-art">{art}{doks(z["doks"])}</td>'
                         f'<td class="c-leistung zahl">{f"<b>{l}</b>" if l and not z["offen"] else l}{strich}</td><td class="c-nm zahl">{nm(z)}</td><td class="c-preis">{preis(position((marke + " " if marke and not name.startswith(marke) else "") + name, m, z))}</td></tr>')
        o.append(f'<section class="gruppe" id="{anker(name)}"><h2 class="balken">{h(name)}{f" <small>{h(zusatz)}</small>" if zusatz else ""}</h2><table class="motoren"><thead><tr><th scope="col" class="c-motor">Motor</th><th scope="col" class="c-serie">Serie</th><th scope="col">Umbau</th><th scope="col" class="c-leistung">Leistung danach</th><th scope="col" class="c-nm">Drehmoment</th><th scope="col" class="c-preis">Preis</th></tr></thead><tbody>{"".join(r)}</tbody></table></section>')
    return "".join(o)

def werkzeug(gruppen):
    return f'''<div class="werkzeug"><label for="suche">Modell oder Motor suchen<input id="suche" type="search" autocomplete="off" placeholder="z. B. {h(gruppen[0][0].split(" / ")[0])} {h(gruppen[0][2][0]["motor"].split(" (")[0])}"></label>
<ul class="sprungliste" aria-label="Zum Modell springen">{"".join(f'<li><a href="#{anker(g[0])}">{h(g[0])}</a></li>' for g in gruppen)}</ul></div>
<p class="legende"><span>Leistung Serie</span><span>Mehrleistung nach dem Umbau</span></p>'''
LEER = f'<p class="leer" id="leer" hidden>Kein Eintrag passt zu Ihrer Suche. <a href="anfrage.html">Fragen Sie uns trotzdem</a>.</p>'

def teile(gruppen, modell):
    o = []
    for name, zusatz, L in gruppen:
        li = "".join(f'<li><div><b>{h(x["name"])}</b>{f"<span>{h(x["note"])}</span>" if x["note"] else ""}{f"""<em class="marke" style="font-style:normal">{x["marke"]}</em>""" if x["marke"] else ""}{"".join(f"""<a href="{u}">{h(t)}</a> """ for t, u in x["doks"])}</div>{preis(modell + ": " + x["name"] + (" [" + x["marke"] + "]" if x["marke"] else ""))}</li>' for x in L)
        o.append(f'<section class="gruppe" id="{anker(name)}"><h2 class="balken">{h(name)}{f" <small>{h(zusatz)}</small>" if zusatz else ""}</h2><ul class="teile">{li}</ul></section>')
    return "".join(o)

def kurve(key, titel, text, namen):
    k = KURVEN[key]
    d = dict(k); d["text"] = namen
    nam = {"serie": "Serie", "st1": "Stufe I", "st2": "Stufe II"}
    ks = [x for x in ("serie", "st1", "st2") if x in k["kw"]]
    rpm = sorted({p[0] for a in ("kw", "nm") for x in ks for p in k[a][x]})
    w = {(a, x): dict(map(tuple, k[a][x])) for a in ("kw", "nm") for x in ks}
    zeilen = "".join(f'<tr><th scope="row">{r}</th>' + "".join(f"<td>{w[a, x].get(r, '')}</td>" for a in ("kw", "nm") for x in ks) + "</tr>" for r in rpm)
    return f'''<figure class="kurve"><figcaption><div><strong>{h(titel)}</strong><span>{h(text)}</span></div><div class="schalter" role="group" aria-label="Messgröße"><button type="button" data-art="kw" aria-pressed="true">Leistung</button><button type="button" data-art="nm" aria-pressed="false">Drehmoment</button></div></figcaption>
<svg tabindex="0" role="img" aria-label="Messkurven {h(titel)}. Mit den Pfeiltasten links und rechts lassen sich Werte ablesen."></svg>
<p class="werte still" aria-live="polite"></p>
<p class="tipp still">Kurve berühren oder mit der Maus darüberfahren, um einzelne Werte abzulesen.</p>
<details><summary>Messwerte als Tabelle</summary><div class="rollen"><table><thead><tr><th scope="col">1/min</th>{"".join(f'<th scope="col">{nam[x]} {e}</th>' for e in ("kW", "Nm") for x in ks)}</tr></thead><tbody>{zeilen}</tbody></table></div></details>
<script type="application/json">{json.dumps(d, ensure_ascii=False, separators=(",", ":"))}</script></figure>'''

K_SPEED = {"kw": {"serie": "192 PS", "st1": "234 PS", "st2": "258 PS"}, "nm": {"serie": "250 Nm", "st1": "365 Nm", "st2": "395 Nm"}}
K_OMEGA = {"kw": {"serie": "150 PS", "st1": "184 PS", "st2": "203 PS"}, "nm": {"serie": "300 Nm", "st1": "392 Nm", "st2": "435 Nm"}}
MAHA = "Gemessen auf Prüfstand MAHA LPS 2000"

ZULASSUNG = '''<aside class="hinweis"><h2>Zulassung und Versicherung</h2><p>Eine Leistungssteigerung verändert das Fahrzeug. Ohne Abnahme und Eintragung kann die Betriebserlaubnis erlöschen (§ 19 StVZO) und der Versicherungsschutz gefährdet sein. Melden Sie den Umbau Ihrer Kfz-Versicherung. Eine Garantie des Fahrzeugherstellers kann entfallen.</p>
<p>Für alle Motoren mit Motronic ist die TÜV-Eintragung möglich. Prüf- und Gutachtenkosten berechnen wir im Einzelfall auf Anfrage.</p></aside>'''
ZULASSUNG_TEILE = '''<aside class="hinweis"><h2>Zulassung und Versicherung</h2><p>Umbauten, die abgenommen oder eingetragen werden müssen, dürfen erst danach im öffentlichen Straßenverkehr bewegt werden. Sonst kann die Betriebserlaubnis erlöschen (§ 19 StVZO) und der Versicherungsschutz gefährdet sein. Melden Sie den Umbau Ihrer Kfz-Versicherung. Auf Wunsch führen wir das Fahrzeug beim TÜV vor.</p></aside>'''
KEINE = 'Auf unsere Arbeiten, Leistungssteigerungen und Teile geben wir keine Garantie. Ihre gesetzlichen Rechte bei Mängeln bleiben davon unberührt.'
GARANTIE = f'<aside class="hinweis"><h2>Keine Garantie</h2><p>{KEINE}</p></aside>'

def bild(src, alt, unter=""):
    from PIL import Image
    b, hh = Image.open(os.path.join(W, src)).size
    return f'<figure><img src="{src}" alt="{h(alt)}" width="{b}" height="{hh}" loading="lazy">{f"<figcaption>{unter}</figcaption>" if unter else ""}</figure>'

# ---------- Motorenseiten ----------
seite("opel-diesel.html", "Opel Dieselmotoren: Leistungssteigerung", "Leistungssteigerungen für Opel Dieselmotoren von Agila bis Vectra, Astra, Insignia, Omega und Zafira mit Leistungs- und Drehmomentwerten. Preis auf Anfrage.",
  kopf("Opel Dieselmotoren", "Mehr Leistung und Drehmoment durch geänderte Motorelektronik, auf Wunsch mit großem Ladeluftkühler. Wählen Sie Ihren Motor aus und fragen Sie den Preis an.") +
  f'<div class="breit inhalt">{werkzeug(D.DIESEL)}{LEER}{motorgruppen(D.DIESEL)}'
  f'<h2 style="margin:44px 0 18px">Messkurven</h2><div class="zweispaltig"><div class="karte">{kurve("vectra19", "Vectra C / Signum 1.9 CDTI", MAHA, {"kw": {"serie": "150 PS", "st1": "182 PS"}, "nm": {"serie": "320 Nm", "st1": "365 Nm"}})}</div>'
  f'<div class="karte">{kurve("astra17", "Astra H 1.7 CDTI", MAHA, {"kw": {"serie": "100 PS", "st1": "130 PS"}, "nm": {"serie": "240 Nm", "st1": "290 Nm"}})}</div>'
  f'<div class="karte">{kurve("antara20", "Antara / Captiva 2.0 CDTI", MAHA, {"kw": {"serie": "150 PS", "st1": "185 PS"}, "nm": {"serie": "320 Nm", "st1": "382 Nm"}})}</div>'
  f'<div class="karte">{kurve("omega25dti", "Omega B 2.5 DTI", MAHA, K_OMEGA)}</div></div>'
  f'<p>Combo, Vivaro und Movano finden Sie unter <a href="nutzfahrzeuge.html">Nutzfahrzeuge</a>.</p>{ZULASSUNG}{GARANTIE}</div>')

seite("opel-benzin.html", "Opel Benzinmotoren: Leistungssteigerung", "Leistungssteigerungen für Opel Benzinmotoren: Elektronik, Nockenwellen, Turbo- und Kompressor-Umbauten für Astra, Calibra, Corsa, GT, Omega, Vectra und Zafira. Preis auf Anfrage.",
  kopf("Opel Benzinmotoren", "Elektronik, Nockenwellen, Ladeluftkühler sowie Turbo- und Kompressor-Umbauten. Werte mit Pluszeichen sind der Zuwachs gegenüber der Serie.") +
  f'<div class="breit inhalt">{werkzeug(D.BENZIN)}{LEER}{motorgruppen(D.BENZIN)}<p class="still">* V6-Motoren: Montage der Nockenwellen wird gesondert berechnet, Preis auf Anfrage. Beim Calibra-Umbau gilt für den Vectra Turbo mit Klimaanlage ein Aufpreis auf Anfrage.</p>'
  f'<h2 style="margin:44px 0 18px">Messkurve und Umbaubeispiel</h2><div class="zweispaltig"><div class="karte">{kurve("gt20", "Opel GT 2.0 Turbo", MAHA, {"kw": {"serie": "265 PS", "st1": "304 PS"}, "nm": {"serie": "350 Nm", "st1": "417 Nm"}})}</div>'
  f'{bild("bilder/vectra-i500-kompressor.jpg", "Motorraum eines Opel Vectra B i500 mit Kompressor-Umbau", "Vectra B i500 mit Kompressor-Umbau")}</div>'
  f'<aside class="hinweis"><h2>Kraftstoff und Luftfilter</h2><p>Elektronik und Nockenwellen der Umbausätze sind auf Super Plus (ROZ 98) ausgelegt. Für alle Modelle empfehlen wir einen K&amp;N-Sportluftfiltereinsatz.</p></aside>{ZULASSUNG}{GARANTIE}</div>')

seite("nutzfahrzeuge.html", "Opel Nutzfahrzeuge: Combo, Vivaro, Movano", "Leistungssteigerungen für Opel Combo, Vivaro und Movano mit Dieselmotor. Preis auf Anfrage.",
  kopf("Opel Nutzfahrzeuge", "Mehr Durchzug für Combo, Vivaro und Movano durch Neuprogrammierung der Motorelektronik.") +
  f'<div class="breit inhalt"><p class="legende"><span>Leistung Serie</span><span>Mehrleistung nach dem Umbau</span></p>{motorgruppen(D.NFZ, "Opel")}{ZULASSUNG}{GARANTIE}</div>')

def aus_liste(L): return [(g, "", [dict(motor=r[0], serie=r[2], serie_nm=r[3], stufen=[D.st("Leistungsoptimierung", r[4], r[5], r[6])]) for r in v]) for g, v in L]
AUDI, VW, BMW, MB, PG = (aus_liste(x) for x in (A.AUDI, A.VW, A.BMW, A.MERCEDES, A.PEUGEOT))
audi2 = [("Audi " + g, z, m) for g, z, m in AUDI]; vw2 = [("VW " + g, z, m) for g, z, m in VW]
VAGALL = D.VAG + audi2 + vw2
seite("audi-vw-seat-skoda.html", "Audi, VW, Seat und Skoda: Leistungssteigerung", "Leistungssteigerungen für Audi, VW, Seat und Skoda: 1.8 Turbo, S3, TT, S4, RS4, RS6 und TDI-Motoren. Preis auf Anfrage.",
  kopf("Audi / VW / Seat / Skoda", "1.8 Turbo, S- und RS-Modelle sowie TDI-Motoren von Audi und VW.") +
  f'<div class="breit inhalt">{werkzeug(VAGALL)}{LEER}{motorgruppen(VAGALL)}<p class="still">* Endtopf mit Adapter. Halbanlage ab Katalysator ebenfalls auf Anfrage. Sonderzubehör: AP-Rennbremsanlage für die Vorderachse, exklusiv mit TÜV, Preis auf Anfrage.</p>{ZULASSUNG}{GARANTIE}</div>')
for datei, marke, L, was in (("bmw.html", "BMW", BMW, "1er, 3er, 5er, 7er, X3 und X5 mit Dieselmotor"), ("mercedes.html", "Mercedes", MB, "A-, C-, E-, S-, M- und V-Klasse, Vito und Vaneo mit CDI-Motor"), ("peugeot.html", "Peugeot", PG, "206 bis 807, Partner, Expert und Boxer mit HDI- und TD-Motor")):
    seite(datei, f"{marke}: Leistungssteigerung", f"Leistungssteigerungen für {marke}: {was}. Leistungs- und Drehmomentwerte, Preis auf Anfrage.",
      kopf(marke, f"Leistungssteigerungen für {was}.") + f'<div class="breit inhalt">{werkzeug(L)}{LEER}{motorgruppen(L, marke)}{ZULASSUNG}{GARANTIE}</div>')

def stufenbild(titel, serie, stufen):
    mx = max(zahl(z["ps"]) for z in stufen) * 1.02
    r = f'<li><span>Serie</span><span class="strich"><i style="width:{serie/mx*100:.1f}%"></i></span><b class="zahl">{serie} PS</b></li>'
    for z in stufen:
        n = zahl(z["ps"])
        r += f'<li><span>Stufe {z["stufe"]}</span><span class="strich"><i style="width:{serie/mx*100:.1f}%"></i><em style="left:{serie/mx*100:.1f}%;width:{(n-serie)/mx*100:.1f}%"></em></span><b class="zahl">{leistung(z)}<small>{nm(z)}</small></b></li>'
    return f'<div class="karte stufenbild"><h2>{h(titel)}</h2><ul>{r}</ul></div>'

# ---------- Modellseiten ----------
def sprung(*listen): return f'<ul class="sprungliste" aria-label="Zum Abschnitt springen" style="margin-bottom:26px">{"".join(f"""<li><a href="#{a}">{h(t)}</a></li>""" for a, t in listen)}</ul>'
ab = lambda G: [(anker(g[0]), g[0]) for g in G]
ms = D.SPEEDSTER_MS
ms_html = teile([(("Kupplung und Schwungscheibe Motorsport" if g[0] == "Kupplung und Schwungscheibe" else g[0]), g[1], g[2]) for g in ms], "Speedster Turbo Motorsport")
seite("speedster.html", "Opel Speedster Turbo: Tuning und Motorsport", "Speedster Turbo mit bis zu 258 PS: Leistungsstufen, Ladeluftkühler, Fahrwerk, Bremsen, Räder und Motorsport-Umbauten. Preis auf Anfrage.",
  kopf("Opel Speedster Turbo", "Zwei eintragungsfähige Leistungsstufen, dazu Fahrwerk, Bremsen, Räder und Umbauten für den Motorsport. <a href=\"test-speedster.html\">Im Test von sport auto: 55 von 60 Punkten</a>.") +
  f'<div class="breit inhalt"><div class="zweispaltig">{bild("pics/speedster-vorne.jpg", "Blauer Opel Speedster Turbo von Projekt Opel, schräg von vorn")}<div class="karte">{kurve("speedster", "Speedster Turbo", MAHA, K_SPEED)}</div></div>'
  f'{sprung(*ab(D.SPEEDSTER), ("motorsport", "Motorsport"))}{teile(D.SPEEDSTER, "Speedster Turbo")}'
  f'<h2 style="margin:40px 0 16px">Bilder</h2><div class="bilder">{bild("pics/speedster-seite.jpg", "Opel Speedster Turbo von der Seite")}{bild("pics/speedster-hinten.jpg", "Opel Speedster Turbo von hinten")}{bild("pics/speedsterllkbausatz.jpg", "Teile des Ladeluftkühler-Bausatzes", "Ladeluftkühler-Bausatz: Das Volumen steigt von 3,5 auf 8,8 Liter, alle Rohrquerschnitte sind angepasst.")}{bild("pics/speedsterfahrwerk.jpg", "Rennsport-Fahrwerk mit Ausgleichsbehältern", "Rennsport-Fahrwerk mit 3-fach-Verstellung")}{bild("pics/speedsterbremse.jpg", "Rad und gelochte Bremsscheibe am Speedster", "ATS DTC-Racing und gelochte Bremsscheiben")}{bild("pics/speedsterheckspoiler.jpg", "Heckspoiler am Speedster", "Heckspoiler über die ganze Fahrzeugbreite")}</div>'
  f'<h2 id="motorsport" style="margin:44px 0 12px">Motorsport</h2><p>Leistungssteigerungen oberhalb von Stufe II halten bei diesem Motor nur mit Schmiedekolben. Dafür wird der Motor ausgebaut und komplett zerlegt. Weitere Umbauten lassen sich dabei ohne zusätzliche Montagekosten miterledigen.</p>'
  f'{ms_html}{ZULASSUNG_TEILE}{GARANTIE}</div>')

seite("astra-zafira-opc.html", "Opel Astra G Turbo / OPC und Zafira OPC", "Leistungssteigerung für Astra G Turbo, Astra OPC und Zafira OPC bis 258 PS, dazu Fahrwerk und Bremsanlage. Preis auf Anfrage.",
  kopf("Astra G Turbo / OPC und Zafira OPC", "Zwei Leistungsstufen mit TÜV, dazu Kupplung, Fahrwerk und Bremsanlage.") +
  f'<div class="breit inhalt"><div class="zweispaltig">{bild("pics/astraturbofront.jpg", "Astra Turbo mit großem Ladeluftkühler hinter der Frontschürze", "Der große Ladeluftkühler steht komplett im Fahrtwind. Beim Astra Coupé und Cabrio sind nur dezente Zusatzöffnungen unten an der Frontschürze nötig.")}<div class="karte">{kurve("astraopc", "Astra / Zafira Turbo / OPC", MAHA, K_SPEED)}</div></div>'
  f'{sprung(*ab(D.OPC))}{teile(D.OPC, "Astra G Turbo / OPC, Zafira OPC")}<div class="bilder">{bild("pics/astraturbollk.jpg", "Ladeluftkühler ohne Frontschürze am Astra OPC Turbo", "Ladeluftkühler-Bausatz ohne Frontschürze. Alle Teile sind strömungstechnisch optimiert: weniger Druckverlust, schnelleres Ansprechen.")}</div>'
  f'<p>Astra H und Zafira B mit 2.0 Turbo stehen bei den <a href="opel-benzin.html#astra-h-zafira-b">Benzinmotoren</a>.</p>{ZULASSUNG_TEILE}{GARANTIE}</div>')

seite("omega-b.html", "Opel Omega B: Motoren, Kompressor und Zubehör", "Opel Omega B: Leistungssteigerung für Diesel und Benziner, Kompressor-Umbauten für V6, Räder, Fahrwerk und Zubehör. Preis auf Anfrage.",
  kopf("Opel Omega B", "Vom Elektronik-Update für den Diesel bis zum Kompressor-Umbau für den V6.") +
  f'<div class="breit inhalt"><div class="zweispaltig">{bild("pics/omegav6kompressor.jpg", "Motorraum eines Omega B V6 mit Kompressor", "Omega B V6 mit Kompressor und Ladeluftkühler")}<div class="karte">{kurve("omega25dti", "Omega B 2.5 DTI", MAHA, K_OMEGA)}</div></div>'
  f'{sprung(*ab(D.OMEGA_MOTOREN), *ab(D.OMEGA_TEILE))}<p class="legende"><span>Leistung Serie</span><span>Mehrleistung nach dem Umbau</span></p>{motorgruppen(D.OMEGA_MOTOREN, "Omega B")}<p class="still">* Montage der Nockenwellen wird gesondert berechnet. Bei Nachrüstung auf Stufe II wird der Umbaupreis von Stufe I angerechnet.</p>{teile(D.OMEGA_TEILE, "Omega B")}'
  f'<p>Die Radhäuser hinten sind größer, deshalb passen an der Hinterachse breitere Felgen. Bei gleichen Felgen mit ET 35 vorn und hinten können wir eine Spurverbreiterung von 30 mm an der Hinterachse vom TÜV eintragen lassen. Für die genannten Räder sind größtenteils keine Arbeiten an den Radhäusern nötig.</p>{ZULASSUNG_TEILE}{GARANTIE}</div>')

seite("calibra-turbo.html", "Opel Calibra Turbo: Tuning und Teile", "Opel Calibra Turbo: Leistungsstufen I bis IV, Auspuff, Fahrwerk, AP- und Porsche-Bremsanlage. Preis auf Anfrage.",
  kopf("Opel Calibra Turbo", "Vier Leistungsstufen für den C20LET, dazu Auspuff, Kupplung, Fahrwerk und zwei Bremsanlagen.") +
  f'<div class="breit inhalt"><div class="zweispaltig">{bild("pics/calibrakompressor.jpg", "Motorraum eines Calibra 2.5 V6 mit Kompressor", "Calibra 2.5 V6 mit Kompressor-Umbau")}{stufenbild("Leistungsstufen für den 2.0 Turbo (C20LET)", 204, [m for g in D.BENZIN if g[0] == "Calibra / Vectra A" for m in g[2]][0]["stufen"])}</div>'
  f'{sprung(*ab(D.CALIBRA))}{teile(D.CALIBRA, "Calibra Turbo")}<p class="still">Für den Vectra Turbo mit Klimaanlage gilt ein Aufpreis auf Anfrage.</p>{ZULASSUNG_TEILE}{GARANTIE}</div>')

seite("vectra-raeder.html", "Vectra C / Signum: 18-Zoll-Radsätze", "Exklusive 18-Zoll-Rad-/Reifenkombinationen für Opel Vectra C, Vectra Caravan und Signum. Preis auf Anfrage.",
  kopf("18-Zoll-Räder für Vectra C und Signum", "Exklusive Rad-/Reifenkombinationen für Limousine, Caravan und Signum.") +
  '<div class="breit inhalt">' + teile([("Radsätze", "", [D.t("Radsatz PO-38", "225/40 R 18 auf 8 x 18 vorn und hinten"), D.t("Radsatz PO-GT, 2-teilig", "225/40 R 18 auf 8,5 x 18 vorn, 255/35 R 18 auf 9,5 x 18 hinten")])], "Vectra C / Signum") +
  f'<div class="bilder lang" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))">{bild("pics/vectra_PO38_seite.jpg", "Vectra Caravan mit Radsatz PO-38, Seitenansicht", "PO-38")}{bild("pics/vectra_POGT_seite.jpg", "Vectra Caravan mit Radsatz PO-GT, Seitenansicht", "PO-GT")}{bild("pics/vectra_PO38_vo.jpg", "Vectra Caravan mit Radsatz PO-38 von vorn", "PO-38")}{bild("pics/vectra_POGT_vo.jpg", "Vectra Caravan mit Radsatz PO-GT von vorn", "PO-GT")}</div>{ZULASSUNG_TEILE}</div>')

# ---------- Startseite ----------
def fin(marke, gruppen, datei):
    return [dict(name=g[0], seite=f"{datei}#{anker(g[0])}", motoren=[dict(seite=f"{datei}#{anker(g[0])}", name=m["motor"] + (f", {m['serie']} PS" if m["serie"] else ""), serie=zahl(m["serie"]), serientext=(f"{m['serie']} PS" if m["serie"] else ""),
            stufen=[dict(stufe=z["stufe"], text=z["text"].replace(" *", ""), leistung=leistung(z), nm=nm(z), ziel=ziel(m["serie"], z["ps"]), pos=position((marke + " " if marke and not g[0].startswith(marke) else "") + g[0], m, z)) for z in m["stufen"]]) for m in g[2]]) for g in gruppen]
def zusammen(*L):
    """Diesel und Benziner desselben Modells unter einem Namen, alphabetisch."""
    M = {}
    for x in (y for l in L for y in l):
        if x["name"] in M: M[x["name"]]["motoren"] += x["motoren"]
        else: M[x["name"]] = dict(x, motoren=list(x["motoren"]))
    return sorted(M.values(), key=lambda x: (x["name"].startswith(("Alle", "Fast")), x["name"]))
finder = [dict(marke="Opel", modelle=zusammen(fin("Opel", D.DIESEL, "opel-diesel.html"), fin("Opel", D.BENZIN, "opel-benzin.html"), fin("Opel", D.NFZ, "nutzfahrzeuge.html"))),
          dict(marke="Audi", modelle=fin("Audi", [g for g in D.VAG if g[0].startswith("Audi")] + audi2, "audi-vw-seat-skoda.html")),
          dict(marke="VW", modelle=fin("VW", [("VW / Seat / Skoda 1.8 Turbo", "", D.VAG[0][2])], "audi-vw-seat-skoda.html") + fin("VW", vw2, "audi-vw-seat-skoda.html")),
          dict(marke="Seat / Skoda", modelle=fin("", [("Modelle mit 1.8 Turbo", "", D.VAG[0][2])], "audi-vw-seat-skoda.html")),
          dict(marke="BMW", modelle=fin("BMW", BMW, "bmw.html")), dict(marke="Mercedes", modelle=fin("Mercedes", MB, "mercedes.html")), dict(marke="Peugeot", modelle=fin("Peugeot", PG, "peugeot.html"))]
for m in finder:
    for x in m["modelle"]:
        x.pop("seite")
        for y in x["motoren"]:
            if "1.8 Turbo" in x["name"]: y["seite"] = "audi-vw-seat-skoda.html#audi-seat-skoda-vw"
nmot = lambda G: sum(len(g[2]) for g in G)
kachel = lambda u, b, alt, t, s: f'<a href="{u}"><img src="{b}" alt="{h(alt)}" loading="lazy" width="600" height="450"><b>{t}</b><span>{s}</span></a>'
seite("index.html", "Projekt Opel GmbH: Der Spezialist für Turbo- und Kompressormotoren", "Leistungssteigerungen für Opel, Audi, VW, BMW, Mercedes und Peugeot: Motorelektronik, Ladeluftkühler, Kompressor-Umbauten, Fahrwerk und Bremsen aus Oberbayern.",
  f'''<section class="start"><div class="breit"><div class="text"><h1>Der Spezialist für Turbo- und Kompressormotoren</h1><p>Leistungssteigerungen für Opel und andere Marken: Motorelektronik, Ladeluftkühler, Kompressor-Umbauten, Fahrwerk und Bremsen. Aus Oberbayern.</p><a class="knopf" href="#finder">Mein Fahrzeug wählen</a></div>
<div class="karte">{kurve("speedster", "Speedster Turbo auf dem Prüfstand", MAHA, K_SPEED)}</div></div></section>
<section class="finder" id="finder"><div class="breit"><h2>Was ist bei Ihrem Fahrzeug möglich?</h2><div class="wahl"><label for="f-marke">Marke<select id="f-marke"><option value="">Marke wählen</option></select></label><label for="f-modell">Modell<select id="f-modell" disabled><option value="">Zuerst Marke wählen</option></select></label><label for="f-motor">Motor<select id="f-motor" disabled><option value="">Zuerst Modell wählen</option></select></label></div>
<div class="treffer" id="treffer" aria-live="polite"></div><p class="still" style="margin:14px 0 0">Motor nicht dabei? Einige Umbauten gelten für mehrere Modelle und stehen am Ende der Modellliste, zum Beispiel „Alle Modelle mit 1.9 CDTI“. Sonst <a href="anfrage.html">fragen Sie uns</a>.</p><noscript><p style="margin-top:16px">Alle Motoren finden Sie auch ohne JavaScript in den Listen unten.</p></noscript>
<script type="application/json" id="motordaten">{json.dumps(finder, ensure_ascii=False, separators=(",", ":"))}</script></div></section>
<section class="abschnitt kuehl"><div class="breit"><h2>Opel</h2><div class="baureihen">
{kachel("speedster.html", "pics/speedster-seite.jpg", "Blauer Opel Speedster Turbo", "Speedster", "Zwei Stufen bis 258 PS, Fahrwerk, Bremsen, Räder und Motorsport-Umbauten")}
{kachel("astra-zafira-opc.html", "pics/astraturbofront.jpg", "Front eines Astra Turbo mit großem Ladeluftkühler", "Astra / Zafira OPC", "Zwei Stufen bis 258 PS mit großem Ladeluftkühler")}
{kachel("omega-b.html", "pics/omegav6kompressor.jpg", "Omega V6 mit Kompressor", "Omega B", "Diesel, Nockenwellen und Kompressor-Umbauten für den V6")}
{kachel("calibra-turbo.html", "pics/calibrakompressor.jpg", "Motorraum eines Calibra V6 mit Kompressor", "Calibra Turbo", "Vier Stufen bis 340 PS, Auspuff und Bremsanlagen")}</div>
<ul class="liste-links"><li><a href="opel-diesel.html"><b>Dieselmotoren</b><span>{nmot(D.DIESEL)} Motoren, von Agila 1.3 CDTI bis Insignia 2.0 CDTI</span></a></li><li><a href="opel-benzin.html"><b>Benzinmotoren</b><span>{nmot(D.BENZIN)} Motoren, von Corsa 1.4 16V bis Vectra 2.8 V6 Turbo</span></a></li><li><a href="nutzfahrzeuge.html"><b>Nutzfahrzeuge</b><span>Combo, Vivaro und Movano</span></a></li><li><a href="vectra-raeder.html"><b>Vectra C / Signum Räder</b><span>Exklusive 18-Zoll-Radsätze</span></a></li></ul></div></section>
<section class="abschnitt"><div class="breit"><h2>Andere Marken</h2><ul class="liste-links" style="margin-top:0"><li><a href="audi-vw-seat-skoda.html"><b>Audi / VW / Seat / Skoda</b><span>1.8 Turbo, S3, TT, S4, RS4, RS6 und TDI-Motoren</span></a></li><li><a href="bmw.html"><b>BMW</b><span>1er bis 7er, X3 und X5 mit Dieselmotor</span></a></li><li><a href="mercedes.html"><b>Mercedes</b><span>A-Klasse bis S-Klasse, M-Klasse, Vito und Vaneo mit CDI</span></a></li><li><a href="peugeot.html"><b>Peugeot</b><span>206 bis 807, Partner, Expert und Boxer mit HDI</span></a></li></ul></div></section>
<section class="abschnitt kuehl"><div class="breit test">{bild("pics/speedster-vorne.jpg", "Opel Speedster Turbo von Projekt Opel")}<div><h2>55 von 60 Punkten im Test von sport auto</h2><p style="margin-top:12px">„Der Projekt Opel-Speedster Turbo ist eine Bombe“, schrieb sport auto 2004. Damals war das Platz 1 der Bestenliste, gefahren mit 265 PS, Gewindefahrwerk und Sportreifen. Bis 200 km/h war das Serienmodell fast sechs Sekunden langsamer.</p><dl><div><dt>Kleiner Kurs Hockenheim</dt><dd>1.11,7 min</dd></div><div><dt>0 auf 100 km/h</dt><dd>4,9 s</dd></div><div><dt>18-Meter-Slalom</dt><dd>74,0 km/h</dd></div><div><dt>Bremsweg aus 100 km/h, warm</dt><dd>33,8 m</dd></div></dl><p class="still">Quelle: sport auto, Heft 12/2004, Seite 36 bis 39</p><p style="margin:0"><a href="test-speedster.html">Alle Messwerte und der Artikel</a><br><a href="testberichte.html">Weitere Testberichte</a></p></div></div></section>
<section class="abschnitt"><div class="breit"><h2>Gut zu wissen</h2><div class="gut"><div><h3>Steuergerät einschicken</h3><p>Bei vielen Motoren reicht es, das Steuergerät zu versenden. Astra H und Zafira B mit 2.0 Turbo müssen zu uns kommen.</p></div><div><h3>TÜV-Eintragung</h3><p>Für alle Motoren mit Motronic möglich. Prüf- und Gutachtenkosten berechnen wir im Einzelfall.</p></div><div><h3>Keine Garantie</h3><p>{KEINE}</p></div><div><h3>Preise</h3><p>Preise nennen wir auf Anfrage, passend zu Ihrem Fahrzeug. Wählen Sie Umbauten und Teile aus und schicken Sie uns alles in einer Anfrage.</p></div></div></div></section>
<section class="stimmenband" aria-label="Fahrer in Opel-Foren"><div class="breit"><h2>Fahrer in Opel-Foren</h2><div class="folien">{"".join(f'''<figure{" class=aktiv" if i == 0 else ""}><blockquote>„{h(z)}“</blockquote><figcaption>{h(w)}, <a href="{h(u)}" rel="noopener noreferrer">{h(f)}</a></figcaption></figure>''' for i, (z, w, f, u) in enumerate(T.STIMMEN))}</div>
<div class="steuer" hidden><button type="button" class="zurueck" aria-label="Vorherige Stimme"></button><button type="button" class="weiter" aria-label="Nächste Stimme"></button><button type="button" class="halt">Anhalten</button><span class="stand"></span></div><p class="still">Ausgewählte Forenbeiträge. Ob die Verfasser Kunden waren, haben wir nicht überprüft.</p></div></section>
<section class="kontaktband"><div class="breit"><div><h2>Schreiben Sie uns</h2><p style="margin-top:8px">Nennen Sie uns Fahrzeug, Motor und Baujahr. Wir antworten mit Preis und Ablauf.</p></div><div><p><a class="tel" href="mailto:info@projektopel.de">info@projektopel.de</a></p><p class="knoepfe"><a class="knopf" href="anfrage.html">Preis anfragen</a><a class="knopf" href="kontakt.html">Nachricht schreiben</a></p></div></div></section>''')

# ---------- Testberichte ----------
def scan(datei, vorschau, titel):
    from PIL import Image
    b, hh = Image.open(os.path.join(W, "testberichte", vorschau)).size
    return f'<a class="scan" href="testberichte/{datei}"><img src="testberichte/{vorschau}" alt="Artikel „{h(titel)}“ als Scan" width="{b}" height="{hh}" loading="lazy"><span>Artikel lesen (PDF)</span></a>'
ALTPREIS = "Preise in den Artikeln stammen aus dem Erscheinungsjahr und gelten nicht mehr. Aktuelle Preise nennen wir auf Anfrage."
seite("testberichte.html", "Testberichte", "Projekt-Opel-Fahrzeuge im Test: Speedster Turbo, Signum 3.0 CDTI, Astra Turbo Coupé und Omega Caravan Turbo mit Messwerten und den Artikeln als Scan.",
  kopf("Testberichte", "Unsere Fahrzeuge in der Fachpresse, mit Messwerten und den Artikeln zum Nachlesen.") + '<div class="breit inhalt"><ul class="berichte">' +
  "".join(f'<li>{scan(d, v, q.split("„")[1].rstrip("“"))}<div><h2>{h(t)}</h2><p class="still">{h(q)}</p><p>{h(x)}</p><p>{"<br>".join(f"""<a href="{u}">{h(z)}</a>""" for u, z in l)}</p></div><dl>{"".join(f"<div><dt>{h(a)}</dt><dd>{h(b)}</dd></div>" for a, b in w)}</dl></li>' for t, q, x, w, d, v, l in T.BERICHTE) +
  f'</ul><p class="still" style="margin-top:20px">{ALTPREIS}</p></div>')

def balken(zeilen, mx, klasse=""):
    """Zeilen: Name, Zahl für den Balken, Text dahinter, wahlweise ein weiterer Wert."""
    return f'<table class="mess {klasse}"><tbody>' + "".join(f'<tr{" class=wir" if z[0].startswith("Projekt Opel") else ""}><th scope="row">{h(z[0])}</th><td class="strecke" aria-hidden="true"><i style="width:{z[1]/mx*100:.1f}%"></i></td><td class="zahl">{h(z[2])}</td>{f"<td class=zahl>{h(z[3])}</td>" if len(z) > 3 else ""}</tr>' for z in zeilen) + "</tbody></table>"
k1 = lambda v: f"{v:.1f}".replace(".", ",")
seite("test-speedster.html", "Speedster Turbo im Test von sport auto", "Der Speedster Turbo von Projekt Opel im Test von sport auto 12/2004: 55 von 60 Punkten, 1.11,7 Minuten in Hockenheim, alle Messwerte, Technik und der Artikel als Scan.",
  kopf("Speedster Turbo im Test von sport auto", "Heft 12/2004, Seite 36 bis 39. Alle Messwerte, die Technik des Testwagens und der Artikel zum Nachlesen.") + f'''<div class="breit inhalt testseite">
<div class="zweispaltig">{bild("pics/speedster-seite.jpg", "Blauer Opel Speedster Turbo von Projekt Opel, Seitenansicht")}<div><p class="gross">„Der Projekt Opel-Speedster Turbo ist eine Bombe.“</p><p>So fasste Tester Jens Dralle seine Fahrt zusammen. Mit 55 von 60 Punkten setzte sich der Wagen damals an die Spitze der sport auto-Bestenliste. Er war auf trockene Rennstrecken abgestimmt und trotzdem straßenzugelassen.</p>
<p>Im Vergleich zum Serien-Speedster Turbo:</p><ul><li>0 auf 100 km/h in 4,9 statt 5,1 Sekunden, obwohl die kurze Achse einen zweiten Schaltvorgang verlangt</li><li>0 auf 200 km/h fast sechs Sekunden schneller</li><li>10 km/h mehr auf der Zielgeraden in Hockenheim</li></ul><p style="margin:0"><a class="knopf" href="#artikel">Zum Artikel</a></p></div></div>
<div class="paar"><section><h2>Die Wertung</h2><p>Sechs Disziplinen mit je zehn Punkten.</p>{balken([(n, p, w or "", f"{p}") for n, w, p in T.PUNKTE], 10, "punkte")}<p class="summe"><b>55 von 60 Punkten</b></p></section>
<section><h2>Die Bestenliste</h2><p>Auszug aus der sport auto-Bestenliste, Stand Heft 12/2004.</p>{balken([(n, p, f"{p} Punkte") for n, p in T.BESTENLISTE], 60)}</section></div>
<div class="paar"><section><h2>Beschleunigung</h2><p>Aus dem Stand, in Sekunden.</p>{balken([(f"0 auf {v} km/h", t, k1(t) + " s") for v, t in T.BESCHLEUNIGUNG], 17.1)}</section>
<section><h2>Durchzug</h2><p>Aus 80 km/h, ohne zu schalten.</p><table class="mess"><thead><tr><th scope="col">Auf</th><th scope="col">4. Gang</th><th scope="col">5. Gang</th></tr></thead><tbody>{"".join(f'<tr><th scope="row">{v} km/h</th><td class="zahl">{a} s</td><td class="zahl">{b} s</td></tr>' for v, a, b in T.ELASTIZITAET)}</tbody></table>
<h2 style="margin-top:34px">Bremsen</h2><table class="mess"><thead><tr><th scope="col">Bremsung</th><th scope="col">Weg</th><th scope="col">Verzögerung</th></tr></thead><tbody>{"".join(f'<tr><th scope="row">{h(a)}</th><td class="zahl">{b}</td><td class="zahl">{c}</td></tr>' for a, b, c in T.BREMSEN)}</tbody></table></section></div>
<section><h2>Eine Runde auf dem Kleinen Kurs</h2><p>1.11,7 Minuten in Hockenheim, eine Zehntelsekunde schneller als ein Porsche 911 GT3 RS. In der Senke hielt der Speedster 1,4 g Querbeschleunigung, der Porsche 1,15 g. Vor der Ameisenkurve verzögerte er mit 12,3 m/s².</p>{balken([(n, v, f"{v} km/h", g) for n, v, g in T.RUNDE], 182)}</section>
<div class="paar"><section><h2>So war der Testwagen umgebaut</h2><ul>{"".join(f"<li>{h(x)}</li>" for x in T.UMBAU)}</ul><p>Fahrwerk, Bremsen, Räder und Motorsport-Umbauten finden Sie auf der <a href="speedster.html">Speedster-Seite</a>. Preise nennen wir auf Anfrage.</p><div class="bilder">{bild("pics/speedsterfahrwerk.jpg", "Rennsport-Fahrwerk mit Ausgleichsbehältern")}{bild("pics/speedsterbremse.jpg", "Rad und gelochte Bremsscheibe am Speedster")}</div></section>
<section><h2>Technische Daten</h2><dl class="technik">{"".join(f"<div><dt>{h(a)}</dt><dd>{h(b)}</dd></div>" for a, b in T.TECHNIK)}</dl></section></div>
<section id="artikel"><h2>Der Artikel</h2><p>sport auto, Heft 12/2004: „Flunder-Heiler“ von Jens Dralle. {ALTPREIS}</p><div class="scans">{"".join(f'''<a class="scan" href="testberichte/speedsterturbo.pdf#page={n}"><img src="testberichte/speedsterturbo-{n}.jpg" alt="Seite {35 + n} des Artikels als Scan" width="440" height="{567 if n == 1 else 605}" loading="lazy"><span>Seite {35 + n}</span></a>''' for n in (1, 2, 3, 4))}</div><p><a class="knopf" href="testberichte/speedsterturbo.pdf">Artikel öffnen (PDF, 2,6 MB)</a></p></section>
</div>''')

# ---------- Archiv ----------
N = json.load(open(os.path.join(Q, "meldungen.json"), encoding="utf-8"))
def datum(d):
    j, m, t = d.split("-"); return f"{int(t)}. {['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'][int(m)-1]} {j}"
seite("archiv.html", "Archiv", "Meldungen von Projekt Opel aus den Jahren 2003 bis 2012.",
  kopf("Archiv", "Meldungen aus den Jahren 2003 bis 2012. Was heute lieferbar ist, sagen wir Ihnen auf Anfrage.") + '<div class="breit inhalt"><ul class="meldungen">' +
  "".join(f'<li><div>{bild("pics/news/" + n["bild"], n["alt"]) if n.get("bild") else ""}</div><div><time datetime="{n["datum"]}">{datum(n["datum"])}</time><h2>{h(n["titel"])}</h2>{n["html"]}</div></li>'.replace("<figure>", "").replace("</figure>", "") for n in N) + '</ul></div>')

# ---------- Kontakt ----------
feld = lambda i, t, k="", x="", typ="text": f'<label for="{i}"{k}>{t}<input id="{i}" name="{i}" type="{typ}" {x}></label>'
FALLE = '<div class="nur-sr" aria-hidden="true"><label>Dieses Feld bitte frei lassen<input name="website" type="text" tabindex="-1" autocomplete="off"></label></div>'
DS = 'Wie wir mit Ihren Angaben umgehen, steht in der <a href="datenschutz.html">Datenschutzerklärung</a>.'
seite("kontakt.html", "Kontakt", "Schreiben Sie der Projekt Opel GmbH über das Kontaktformular oder per E-Mail an info@projektopel.de.",
  kopf("Kontakt", "Schreiben Sie uns über das Formular oder direkt per E-Mail.") + f'''<div class="breit inhalt anfrage"><form id="kontakt" autocomplete="on"><h2 style="font-size:1.3rem;margin-bottom:14px">Nachricht schreiben</h2><div class="felder">{feld("name", "Name", "", 'autocomplete="name" required maxlength="120"')}{feld("email", "Ihre E-Mail-Adresse", "", 'autocomplete="email" required maxlength="200"', "email")}{feld("fahrzeug", "Fahrzeug und Motor (freiwillig)", ' class="ganz"', 'placeholder="z. B. Opel Astra G Caravan 2.0 DTI, Baujahr 2002" maxlength="200"')}
<label for="nachricht" class="ganz">Nachricht<textarea id="nachricht" name="nachricht" required maxlength="6000" style="min-height:170px"></textarea></label></div>{FALLE}<div class="knoepfe" style="margin-top:18px"><button class="knopf" type="submit">Nachricht senden</button></div><p class="meldung" role="status"></p><p class="still" style="font-size:.95rem;margin:0">{DS}</p></form>
<div class="recht"><h2 style="margin-top:0">E-Mail</h2><p class="gross"><a href="mailto:info@projektopel.de">info@projektopel.de</a></p><p>Diese Adresse gilt für alle Anfragen, auch für Händler und Werkstatttermine. Händler schicken uns bei der ersten Anfrage bitte einen Scan des Gewerbescheins per E-Mail.</p>
<h2>Preis für einen Umbau?</h2><p>In der Preisanfrage wählen Sie Umbauten und Teile aus und geben die Fahrzeugdaten gleich mit an.</p><p><a class="knopf zweit" href="anfrage.html">Preis anfragen</a></p>{bild("pics/speedster-schraeg.jpg", "Blauer Opel Speedster Turbo von Projekt Opel")}</div></div>''')

# ---------- Anfrage ----------
seite("anfrage.html", "Preis anfragen", "Preisanfrage an Projekt Opel: Umbauten und Teile auswählen, Fahrzeugdaten ergänzen und absenden.",
  kopf("Preis anfragen", "Ergänzen Sie Ihr Fahrzeug und schicken Sie die Anfrage ab. Sie ist unverbindlich und keine Bestellung.") + f'''<div class="breit inhalt"><form id="anfrage" class="anfrage" autocomplete="on"><div>
<h2 style="font-size:1.3rem">Ausgewählte Umbauten und Teile</h2><p id="keine" class="still" style="margin-top:8px">Noch nichts ausgewählt. Klicken Sie auf den Fahrzeugseiten auf „Preis auf Anfrage“ oder beschreiben Sie Ihren Wunsch unten in der Nachricht.</p><ul class="positionen" id="positionen"></ul>
<h2 style="font-size:1.3rem;margin:30px 0 14px">Ihr Fahrzeug</h2><div class="felder">{feld("fahrzeug", "Fahrzeug", "", 'placeholder="z. B. Opel Astra G Caravan" required maxlength="200"')}{feld("motor", "Motor und Leistung", "", 'placeholder="z. B. 2.0 DTI, 100 PS" maxlength="120"')}{feld("baujahr", "Baujahr", "", 'inputmode="numeric" maxlength="20"')}{feld("km", "Kilometerstand", "", 'inputmode="numeric" maxlength="20"')}
<label for="getriebe">Getriebe<select id="getriebe" name="getriebe"><option value="">Bitte wählen</option><option>Schaltgetriebe</option><option>Automatik</option></select></label><label for="weg">Ausführung<select id="weg" name="weg"><option value="">Bitte wählen</option><option>Einbau in der Werkstatt</option><option>Versand (Teile oder Steuergerät)</option><option>Noch offen</option></select></label>
<label for="nachricht" class="ganz">Nachricht<textarea id="nachricht" name="nachricht" maxlength="6000"></textarea></label></div>
<h2 style="font-size:1.3rem;margin:30px 0 14px">Ihre Angaben</h2><div class="felder">{feld("name", "Name", "", 'autocomplete="name" required maxlength="120"')}{feld("email", "Ihre E-Mail-Adresse", "", 'autocomplete="email" required maxlength="200"', "email")}
<fieldset class="ganz"><legend>Sie fragen an als</legend><div class="radio"><label><input type="radio" name="kunde" value="Privat" checked>Privatkunde</label><label><input type="radio" name="kunde" value="Händler">Händler</label></div><p id="gewerbe" class="still" hidden>Bitte schicken Sie uns bei der ersten Anfrage einen Scan des Gewerbescheins per E-Mail.</p></fieldset></div>{FALLE}</div>
<div class="vorschau"><h2 style="font-size:1.15rem;font-style:normal;font-stretch:100%">Ihre Anfrage an info@projektopel.de</h2><pre id="vorschau">Guten Tag,</pre><div class="knoepfe"><button class="knopf" type="submit">Anfrage senden</button><button class="knopf zweit" id="kopie" type="button">Text kopieren</button></div><p class="meldung" role="status"></p>
<p class="still" style="margin:0;font-size:.95rem">{DS}</p></div></form></div>''')

# ---------- Recht ----------
if FORMULAR_ZIEL:
    F_KURZ = "Was Sie in ein Formular eintragen, senden wir erst ab, wenn Sie auf „Senden“ klicken."
    F_LANG = f"Wenn Sie ein Formular auf dieser Website absenden, überträgt Ihr Browser Ihre Eingaben und Ihre IP-Adresse verschlüsselt an den Webserver unseres Dienstleisters {h(FORMULAR_BETREIBER)}. Er leitet die Nachricht sofort als E-Mail an unser Postfach weiter und speichert den Inhalt nicht. Zum Schutz vor Missbrauch zählt er Nachrichten je Besucher und merkt sich dafür höchstens eine Stunde lang eine verschlüsselte Prüfsumme der IP-Adresse. Rechtsgrundlage dafür ist Art. 6 Abs. 1 Buchst. f DSGVO, unser berechtigtes Interesse ist der Schutz vor automatisierten Nachrichten."
else:
    F_KURZ = "Die Formulare senden selbst nichts ab. Sie bereiten eine E-Mail vor, die Sie selbst verschicken."
    F_LANG = "Was Sie in ein Formular eintragen, bleibt auf Ihrem Gerät. Erst wenn Sie die vorbereitete E-Mail aus Ihrem E-Mail-Programm abschicken, erhalten wir Ihre Angaben."
for datei, titel, besch in (("impressum.html", "Impressum", "Impressum der Projekt Opel GmbH."), ("datenschutz.html", "Datenschutzerklärung", "Datenschutzerklärung der Projekt Opel GmbH."),
                            ("agb.html", "Allgemeine Geschäftsbedingungen", "Allgemeine Geschäftsbedingungen der Projekt Opel GmbH."), ("widerruf.html", "Widerrufsrecht", "Widerrufsrecht für Verbraucher bei der Projekt Opel GmbH.")):
    seite(datei, titel, besch, kopf(titel) + '<div class="breit inhalt"><div class="text recht">' + open(os.path.join(Q, "texte", datei), encoding="utf-8").read().replace("{{FORMULAR_KURZ}}", F_KURZ).replace("{{FORMULAR}}", F_LANG) + "</div></div>")

# ---------- 404, alte Adressen, Sitemap ----------
seite("404.html", "Seite nicht gefunden", "Diese Seite gibt es nicht.", kopf("Diese Seite gibt es nicht") + f'<div class="breit inhalt"><p>Die Adresse ist falsch oder die Seite wurde verschoben. Wählen Sie oben im Menü Ihr Fahrzeug oder gehen Sie <a href="index.html">zur Startseite</a>.</p></div>', index=False)
p = os.path.join(W, "404.html"); s = open(p, encoding="utf-8").read()
s = re.sub(r'(href|src)="(?!https?:|mailto:|tel:|#|/)', r'\1="/', s); open(p, "w", encoding="utf-8").write(s)

ALT = {"news": "archiv.html", "kontakt_kontaktdaten": "kontakt.html", "kontakt_emailformular": "anfrage.html", "kontakt_anfahrt": "kontakt.html", "service_agb": "agb.html", "service_agb_garantie": "agb.html", "service_disclaimer": "impressum.html#haftung", "service_impressum": "impressum.html",
       "tuning_andere_audi_vw_seat_skoda": "audi-vw-seat-skoda.html", "tuning_andere_bmw": "bmw.html", "tuning_andere_mercedes": "mercedes.html", "tuning_andere_peugeot": "peugeot.html", "tuning_opel_astra_zafiraopc": "astra-zafira-opc.html", "tuning_opel_benzin": "opel-benzin.html",
       "tuning_opel_calibraturbo": "calibra-turbo.html", "tuning_opel_diesel": "opel-diesel.html", "tuning_opel_nutzfahrzeuge": "nutzfahrzeuge.html", "tuning_opel_omegab": "omega-b.html", "tuning_opel_speedster": "speedster.html"}
def weiter(datei, neu, vor=""):
    open(os.path.join(W, datei), "w", encoding="utf-8").write(f'<!DOCTYPE html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n<title>Weiterleitung | Projekt Opel</title>\n<link rel="canonical" href="{URL}{neu.split("#")[0]}">\n<meta http-equiv="refresh" content="0; url={vor}{neu}">\n</head>\n<body><p>Diese Seite ist umgezogen: <a href="{vor}{neu}">zur neuen Seite</a></p></body>\n</html>\n')
for k, v in ALT.items(): weiter(f"section={k}.html", v)
for k, v in {"astraturbollk": "astra-zafira-opc.html", "speedster_rad": "speedster.html#raeder-und-reifen", "speedsterllkbausatz": "speedster.html#leistungsoptimierung", "vectra_rad": "vectra-raeder.html"}.items(): weiter(f"pics/{k}.html", v, "../")
os.makedirs(os.path.join(W, "kontakt"), exist_ok=True); weiter("kontakt/kontakt.htm", "kontakt.html", "../")
open(os.path.join(W, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{URL}{'' if s == 'index.html' else s}</loc></url>\n" for s in seiten) + "</urlset>\n")
print(len(seiten), "Seiten gebaut")
