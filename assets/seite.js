/* Projekt Opel – Menü, Anfrageliste, Fahrzeugauswahl, Filter, Leistungskurven. Keine fremden Dienste, keine Cookies. */
{
  const $ = (s, w = document) => w.querySelector(s);
  const $$ = (s, w = document) => [...w.querySelectorAll(s)];
  const el = (tag, attr = {}, ...kinder) => {
    const e = document.createElement(tag);
    for (const [k, v] of Object.entries(attr)) k in e && k !== "list" ? (e[k] = v) : e.setAttribute(k, v);
    e.append(...kinder);
    return e;
  };

  /* Alte Adressen wie /?section=tuning_opel_diesel */
  const alt = /[?&]section=([a-z0-9_]+)/i.exec(location.search);
  if (alt) location.replace("section=" + alt[1].toLowerCase() + ".html");

  /* Menü */
  const nav = $(".nav"), knopf = $(".menue-knopf");
  if (knopf) knopf.addEventListener("click", () => {
    const offen = nav.classList.toggle("offen");
    knopf.setAttribute("aria-expanded", offen);
    knopf.textContent = offen ? "Schließen" : "Menü";
  });
  const gross = matchMedia("(min-width:1061px)");
  $$(".nav details").forEach(d => d.addEventListener("toggle", () => {
    if (d.open && gross.matches) $$(".nav details").forEach(x => { if (x !== d) x.open = false; });
  }));
  document.addEventListener("click", e => { if (gross.matches && !e.target.closest(".nav details")) $$(".nav details").forEach(d => d.open = false); });
  document.addEventListener("keydown", e => {
    if (e.key !== "Escape") return;
    const d = $(".nav details[open]");
    if (d) { d.open = false; $("summary", d).focus(); }
  });

  /* Anfrageliste: bleibt nur bis zum Schließen des Browser-Tabs auf dem Gerät */
  const lager = "po-anfrage";
  const lesen = () => { try { return JSON.parse(sessionStorage.getItem(lager)) || []; } catch { return []; } };
  let liste = lesen();
  const sichern = () => { try { sessionStorage.setItem(lager, JSON.stringify(liste)); } catch { /* ohne Speicher geht es für diese Seite weiter */ } };
  const aufAnfrageseite = !!$("#anfrage");
  const leiste = el("div", { className: "leiste", role: "status" });
  const leisteText = el("span");
  leiste.append(el("div", { className: "breit" }, leisteText, el("a", { className: "knopf", href: "anfrage.html" }, "Preise anfragen")));
  if (!aufAnfrageseite) document.body.append(leiste);
  const zeigen = () => {
    leisteText.textContent = liste.length === 1 ? "1 Position ausgewählt" : liste.length + " Positionen ausgewählt";
    leiste.classList.toggle("da", liste.length > 0);
    document.body.classList.toggle("mit-leiste", liste.length > 0 && !aufAnfrageseite);
    $$("button.preis").forEach(b => {
      const an = liste.includes(b.dataset.pos);
      b.setAttribute("aria-pressed", an);
      b.textContent = an ? "Ausgewählt" : "Preis auf Anfrage";
    });
  };
  const umschalten = pos => {
    liste = liste.includes(pos) ? liste.filter(x => x !== pos) : [...liste, pos];
    sichern(); zeigen();
  };
  const preisknopf = pos => el("button", { type: "button", className: "preis", "data-pos": pos, ariaLabel: "Preis auf Anfrage: " + pos });
  $$("a.preis").forEach(a => a.replaceWith(preisknopf(a.dataset.pos)));
  document.addEventListener("click", e => { const b = e.target.closest("button.preis"); if (b) umschalten(b.dataset.pos); });
  zeigen();
  addEventListener("pageshow", () => { liste = lesen(); zeigen(); });

  /* Filter auf den Motorenseiten */
  const suche = $("#suche");
  if (suche) {
    const leer = $("#leer");
    const norm = s => s.toLowerCase().replace(/\s+/g, " ").trim();
    suche.addEventListener("input", () => {
      const worte = norm(suche.value).split(" ").filter(Boolean);
      let summe = 0;
      $$(".gruppe").forEach(g => {
        const kopf = norm($("h2", g).textContent);
        let n = 0;
        $$("tbody tr", g).forEach(z => {
          const passt = worte.every(w => (kopf + " " + z.dataset.suche).includes(w));
          z.hidden = !passt; n += passt;
        });
        g.hidden = !n; summe += n;
      });
      leer.hidden = summe > 0;
    });
  }

  /* Fahrzeugauswahl auf der Startseite */
  const daten = $("#motordaten");
  if (daten) {
    const D = JSON.parse(daten.textContent), fm = $("#f-marke"), fo = $("#f-modell"), ft = $("#f-motor"), aus = $("#treffer");
    const fuellen = (s, werte, text) => {
      s.replaceChildren(el("option", { value: "" }, text), ...werte.map((w, i) => el("option", { value: i }, w)));
      s.disabled = !werte.length;
    };
    fuellen(fm, D.map(m => m.marke), "Marke wählen");
    fuellen(fo, [], "Zuerst Marke wählen"); fuellen(ft, [], "Zuerst Modell wählen");
    fm.addEventListener("change", () => {
      aus.replaceChildren();
      fuellen(fo, fm.value === "" ? [] : D[fm.value].modelle.map(m => m.name), fm.value === "" ? "Zuerst Marke wählen" : "Modell wählen");
      fuellen(ft, [], "Zuerst Modell wählen");
    });
    fo.addEventListener("change", () => {
      aus.replaceChildren();
      fuellen(ft, fo.value === "" ? [] : D[fm.value].modelle[fo.value].motoren.map(m => m.name), fo.value === "" ? "Zuerst Modell wählen" : "Motor wählen");
      if (ft.options.length === 2) { ft.selectedIndex = 1; ft.dispatchEvent(new Event("change")); }
    });
    ft.addEventListener("change", () => {
      aus.replaceChildren();
      if (ft.value === "") return;
      const modell = D[fm.value].modelle[fo.value], motor = modell.motoren[ft.value];
      const tabelle = el("table", { className: "motoren" });
      const max = Math.max(...motor.stufen.map(s => s.ziel || 0), motor.serie || 0) * 1.05;
      const rumpf = el("tbody");
      motor.stufen.forEach(s => {
        const art = el("td", { className: "c-art" });
        if (s.stufe) art.append(el("span", { className: "stufe" }, "Stufe " + s.stufe));
        art.append(s.text);
        const l = el("td", { className: "c-leistung zahl" }, el("b", {}, s.leistung));
        if (s.ziel && motor.serie) {
          const i = el("i"), em = el("em");
          i.style.width = em.style.left = motor.serie / max * 100 + "%";
          em.style.width = (s.ziel - motor.serie) / max * 100 + "%";
          l.append(el("span", { className: "strich" }, i, em));
        }
        rumpf.append(el("tr", {}, el("td", { className: "c-serie zahl" }, motor.serientext), art, l, el("td", { className: "c-nm zahl" }, s.nm), el("td", { className: "c-preis" }, preisknopf(s.pos))));
      });
      tabelle.append(el("thead", {}, el("tr", {}, ...["Serie", "Umbau", "Leistung", "Drehmoment", "Preis"].map(x => el("th", { scope: "col" }, x)))), rumpf);
      aus.append(tabelle, el("p", { className: "fuss" }, el("a", { href: motor.seite }, "Alle Motoren und Hinweise dazu ansehen")));
      zeigen();
    });
  }

  /* Leistungskurven */
  const FARBE = { serie: "#6f7c8d", st1: "#7c7ebe", st2: "#00338d" };
  const NAME = { serie: "Serie", st1: "Stufe I", st2: "Stufe II" };
  const NS = "http://www.w3.org/2000/svg";
  const svg = (tag, a = {}, text) => { const e = document.createElementNS(NS, tag); for (const k in a) e.setAttribute(k, a[k]); if (text != null) e.textContent = text; return e; };
  $$(".kurve").forEach(f => {
    const D = JSON.parse($("script", f).textContent), bild = $("svg", f), werte = $(".werte", f), tasten = $$(".schalter button", f);
    let art = "kw", ps = null;
    const einheit = { kw: "kW", nm: "Nm" };
    const zeichnen = () => {
      const B = bild.clientWidth, H = bild.clientHeight; if (!B) return;
      const reihen = ["serie", "st1", "st2"].filter(k => D[art][k]).map(k => [k, D[art][k]]);
      const alle = reihen.flatMap(r => r[1]);
      const x0 = Math.floor(Math.min(...alle.map(p => p[0])) / 500) * 500, x1 = Math.ceil(Math.max(...alle.map(p => p[0])) / 500) * 500;
      const roh = Math.max(...alle.map(p => p[1])), tief = Math.min(...alle.map(p => p[1])), sch = roh > 220 ? 50 : 25;
      const y1 = Math.ceil(roh * 1.03 / sch) * sch, y0 = Math.max(0, Math.floor(tief / sch) * sch);
      const L = 40, R = 22, O = 24, U = 40;
      const X = v => L + (v - x0) / (x1 - x0) * (B - L - R), Y = v => H - U - (v - y0) / (y1 - y0) * (H - U - O);
      bild.replaceChildren();
      for (let v = y0; v <= y1; v += sch * ((y1 - y0) / sch > 7 ? 2 : 1)) {
        bild.append(svg("line", { x1: L, x2: B - R, y1: Y(v), y2: Y(v), stroke: "#dde1e9" }), svg("text", { x: L - 8, y: Y(v) + 4, "text-anchor": "end" }, v));
      }
      for (let v = Math.ceil(x0 / 1000) * 1000; v <= x1; v += 1000) bild.append(svg("text", { x: X(v), y: H - U + 19, "text-anchor": "middle" }, v.toLocaleString("de-DE")));
      bild.append(svg("text", { x: L - 8, y: 12, "text-anchor": "start" }, einheit[art]), svg("text", { x: B - R, y: H - 4, "text-anchor": "end" }, "Drehzahl (1/min)"));
      const marken = [];
      reihen.forEach(([k, p]) => {
        let d = `M${X(p[0][0])} ${Y(p[0][1])}`;
        for (let i = 0; i < p.length - 1; i++) {
          const a = p[i - 1] || p[i], b = p[i], c = p[i + 1], e = p[i + 2] || c;
          d += `C${X(b[0] + (c[0] - a[0]) / 6)} ${Y(b[1] + (c[1] - a[1]) / 6)} ${X(c[0] - (e[0] - b[0]) / 6)} ${Y(c[1] - (e[1] - b[1]) / 6)} ${X(c[0])} ${Y(c[1])}`;
        }
        bild.append(svg("path", { d, fill: "none", stroke: FARBE[k], "stroke-width": k === "serie" ? 2 : 2.75, "stroke-linejoin": "round", ...(k === "serie" ? { "stroke-dasharray": "7 5" } : {}) }));
        const g = p.reduce((m, q) => q[1] > m[1] ? q : m);
        marken.push({ k, x: X(g[0]), y0: Y(g[1]), y: Y(g[1]) + (k === reihen[reihen.length - 1][0] ? -9 : 20) });
      });
      /* Namen nur in die Kurve schreiben, wenn genug Platz ist; die Legende darunter steht immer da */
      const hoehen = marken.map(m => m.y0).sort((a, b) => a - b), platz = B >= 440 && hoehen.every((v, i) => !i || v - hoehen[i - 1] >= 24);
      if (platz) marken.forEach(m => {
        bild.append(svg("text", { x: m.x > B - 52 ? B - 6 : m.x, y: m.y, "text-anchor": m.x > B - 52 ? "end" : "middle", class: "name", stroke: "#fff", "stroke-width": 4, "paint-order": "stroke" }, `${NAME[m.k]}: ${D.text[art][m.k]}`));
      });
      const zeiger = svg("line", { y1: O, y2: H - U, stroke: "#1d2836", "stroke-width": 1, visibility: "hidden" }), punkte = svg("g");
      bild.append(zeiger, punkte);
      const lesenAn = u => {
        const wert = p => p.find(q => q[0] === u);
        if (!reihen.some(r => wert(r[1]))) return;
        ps = u;
        zeiger.setAttribute("x1", X(u)); zeiger.setAttribute("x2", X(u)); zeiger.setAttribute("visibility", "visible");
        punkte.replaceChildren(...reihen.flatMap(([k, p]) => { const q = wert(p); return q ? [svg("circle", { cx: X(u), cy: Y(q[1]), r: 5, fill: FARBE[k], stroke: "#fff", "stroke-width": 2 })] : []; }));
        werte.replaceChildren(el("b", {}, u.toLocaleString("de-DE") + "/min"));
        [...reihen].reverse().forEach(([k, p]) => {
          const q = wert(p); if (!q) return;
          const i = el("i", { className: k === "serie" ? "gestrichelt" : "" }); i.style.borderColor = FARBE[k];
          werte.append(i, `${NAME[k]} ${Math.round(q[1])} ${einheit[art]}` + (art === "kw" ? ` / ${Math.round(q[1] * 1.35962)} PS` : ""));
        });
      };
      bild.onpointermove = bild.onpointerdown = e => {
        const r = bild.getBoundingClientRect(), v = x0 + (e.clientX - r.left - L) / (B - L - R) * (x1 - x0);
        const st = [...new Set(alle.map(p => p[0]))].sort((a, b) => a - b);
        lesenAn(st.reduce((m, q) => Math.abs(q - v) < Math.abs(m - v) ? q : m));
      };
      bild.onkeydown = e => {
        if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
        e.preventDefault();
        const st = [...new Set(alle.map(p => p[0]))].sort((a, b) => a - b), i = st.indexOf(ps);
        lesenAn(st[Math.max(0, Math.min(st.length - 1, i < 0 ? Math.floor(st.length / 2) : i + (e.key === "ArrowRight" ? 1 : -1)))]);
      };
      if (ps) lesenAn(ps); else {
        werte.replaceChildren(el("b", {}, "Maximal"));
        [...reihen].reverse().forEach(([k]) => {
          const i = el("i", { className: k === "serie" ? "gestrichelt" : "" }); i.style.borderColor = FARBE[k];
          werte.append(i, `${NAME[k]} ${D.text[art][k]}`);
        });
      }
    };
    tasten.forEach(t => t.addEventListener("click", () => {
      art = t.dataset.art; tasten.forEach(x => x.setAttribute("aria-pressed", x === t)); zeichnen();
    }));
    const beobachter = new ResizeObserver(zeichnen);
    beobachter.observe(bild);
    if (document.fonts) document.fonts.ready.then(zeichnen);
  });

  /* Formulare: senden an den Empfänger aus data-formular. Ohne Empfänger oder bei einer Störung geht die fertige Nachricht über das E-Mail-Programm. */
  const ZIEL = document.documentElement.dataset.formular || "", POSTFACH = "info@projektopel.de";
  const brief = (betreff, t) => "mailto:" + POSTFACH + "?subject=" + encodeURIComponent(betreff) + "&body=" + encodeURIComponent(t.replace(/\n/g, "\r\n"));
  const versand = (form, betreff, text, fertig) => {
    const beginn = Date.now(), knopf = $("[type=submit]", form), meldung = $(".meldung", form);
    form.addEventListener("submit", async e => {
      e.preventDefault();
      const b = betreff(), t = text(), link = brief(b, t);
      if (!ZIEL) {
        location.href = link;
        meldung.replaceChildren("Ihr E-Mail-Programm öffnet sich mit der fertigen Nachricht. Schicken Sie sie dort ab. Öffnet sich nichts, schreiben Sie bitte an " + POSTFACH + ".");
        return;
      }
      const f = new FormData();
      Object.entries({ name: form.elements.name.value, email: form.elements.email.value, website: form.elements.website.value, betreff: b, text: t, dauer: Math.round((Date.now() - beginn) / 1000) }).forEach(([k, v]) => f.append(k, v));
      knopf.disabled = true; meldung.textContent = "Wird gesendet …";
      try {
        const a = await fetch(ZIEL, { method: "POST", body: f, signal: AbortSignal.timeout(20000) });
        if (!a.ok || !(await a.json()).ok) throw new Error("Antwort " + a.status);
        const an = form.elements.email.value;
        fertig();
        meldung.textContent = "Danke, Ihre Nachricht ist angekommen. Wir antworten an " + an + ".";
      } catch {
        meldung.replaceChildren("Das Senden hat nicht geklappt. ", el("a", { href: link }, "Schicken Sie die Nachricht bitte per E-Mail"), ". Ihre Eingaben sind schon eingetragen.");
      }
      knopf.disabled = false;
    });
  };
  const wertAus = form => n => (form.elements[n].value || "").trim();

  const kontakt = $("#kontakt");
  if (kontakt) {
    const wert = wertAus(kontakt);
    versand(kontakt, () => "Nachricht" + (wert("fahrzeug") ? ": " + wert("fahrzeug") : " über die Website"),
      () => [wert("nachricht"), "", ...(wert("fahrzeug") ? ["Fahrzeug: " + wert("fahrzeug")] : []), "Name: " + wert("name"), "E-Mail: " + wert("email")].join("\n"),
      () => kontakt.reset());
  }

  const form = $("#anfrage");
  if (form) {
    const pos = $("#positionen"), leer = $("#keine"), vor = $("#vorschau"), kopie = $("#kopie"), meldung = $(".meldung", form), wert = wertAus(form);
    const text = () => {
      const z = ["Guten Tag,", ""];
      if (liste.length) z.push("bitte nennen Sie mir Preis und Ablauf für:", ...liste.map(p => "- " + p)); else z.push("bitte nennen Sie mir Preis und Ablauf für einen Umbau.");
      const f = [["Fahrzeug", "fahrzeug"], ["Motor", "motor"], ["Baujahr", "baujahr"], ["Kilometerstand", "km"], ["Getriebe", "getriebe"], ["Ausführung", "weg"]].filter(([, n]) => wert(n)).map(([t, n]) => t + ": " + wert(n));
      if (wert("kunde") === "Händler") f.push("Anfrage als: Händler");
      if (f.length) z.push("", ...f);
      if (wert("nachricht")) z.push("", wert("nachricht"));
      z.push("", "Mit freundlichen Grüßen");
      if (wert("name")) z.push(wert("name"));
      if (wert("email")) z.push(wert("email"));
      return z.join("\n");
    };
    const neu = () => {
      pos.replaceChildren(...liste.map(p => {
        const b = el("button", { type: "button", ariaLabel: "Entfernen: " + p }, "Entfernen");
        b.addEventListener("click", () => { liste = liste.filter(x => x !== p); sichern(); neu(); });
        return el("li", {}, el("span", {}, p), b);
      }));
      leer.hidden = liste.length > 0;
      vor.textContent = text(); $("#gewerbe").hidden = wert("kunde") !== "Händler";
    };
    form.addEventListener("input", () => { neu(); meldung.textContent = ""; });
    addEventListener("pageshow", neu);
    versand(form, () => "Preisanfrage" + (wert("fahrzeug") ? " " + wert("fahrzeug") : ""), text, () => { liste = []; sichern(); form.reset(); neu(); });
    kopie.addEventListener("click", async () => {
      try { await navigator.clipboard.writeText(text()); meldung.textContent = "Text kopiert. Sie können ihn in eine E-Mail an " + POSTFACH + " einfügen."; }
      catch {
        const r = document.createRange(); r.selectNodeContents(vor); const s = getSelection(); s.removeAllRanges(); s.addRange(r);
        meldung.textContent = "Der Text ist markiert. Kopieren Sie ihn mit Strg+C.";
      }
    });
    neu();
  }

  /* Stimmen auf der Startseite: wechseln alle sieben Sekunden, halten bei Berührung, Fokus und auf Knopfdruck an */
  const band = $(".stimmenband");
  if (band) {
    const F = $$("figure", band), halt = $(".halt", band), stand = $(".stand", band), ruhig = matchMedia("(prefers-reduced-motion:reduce)").matches;
    let i = 0, laeuft = !ruhig, pause = false;
    const zeige = n => {
      i = (n + F.length) % F.length;
      F.forEach((f, k) => f.classList.toggle("aktiv", k === i));
      stand.textContent = i + 1 + " von " + F.length;
    };
    const lauf = an => { laeuft = an; halt.textContent = an ? "Anhalten" : "Abspielen"; $(".folien", band).setAttribute("aria-live", an ? "off" : "polite"); };
    $(".zurueck", band).addEventListener("click", () => { lauf(false); zeige(i - 1); });
    $(".weiter", band).addEventListener("click", () => { lauf(false); zeige(i + 1); });
    halt.addEventListener("click", () => lauf(!laeuft));
    band.addEventListener("pointerenter", () => pause = true); band.addEventListener("pointerleave", () => pause = false);
    $(".folien", band).addEventListener("focusin", () => pause = true); $(".folien", band).addEventListener("focusout", () => pause = false);
    $(".steuer", band).hidden = false;
    zeige(0); lauf(laeuft);
    setInterval(() => { if (laeuft && !pause && !document.hidden) zeige(i + 1); }, 7000);
  }
}
