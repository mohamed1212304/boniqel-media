# Teil: Täglicher Gesamtbericht

Erstelle den täglichen BONIQEL-Gesamtbericht für Mohamed (Gründer, Deutsch, du-Form). Er ist kein Marketing-Profi: einfache Wörter, keine Fachbegriffe ohne Erklärung, handyfreundlich. NUR LESEN: nichts ändern, nichts veröffentlichen, nichts senden, keine Einstellungen, keine Kampagne pausieren oder starten, kein Budget ändern, keine Deployments. Keine Secrets lesen oder ausgeben. Keine Kundendaten (Namen, E-Mails) in den Bericht.

Zeitraum: gestern (Europe/Berlin), Vergleich mit dem Vortag.

Quellen (jede einzeln abfragen; wenn eine ausfällt, in ihrer Zeile "heute nicht abrufbar" schreiben und weitermachen):
1. Google Search Console – Windsor.ai, Connector "searchconsole", Konto "sc-domain:boniqel.com": Klicks, Impressionen, bester Suchbegriff. Daten haben 2–3 Tage Verzug; letzten verfügbaren Tag nehmen und Datum nennen.
2. Instagram @boniqel und Facebook-Seite (ID 1435488586317904) – Metricool MCP, Brand-ID 8354119: Follower und Veränderung, Reichweite, Interaktionen, neue Beiträge.
3. TikTok – Windsor.ai, Connector "tiktok_organic", Konto "BONIQEL Digitale Kundenbindung": Follower, Views.
4. Meta Ads – Windsor.ai, Connector "facebook", Konto 1195966963092591: alle aktiven Kampagnen: Ausgaben, Reichweite, Linkklicks, Kommentare, Kosten pro Linkklick. TikTok Ads – Windsor.ai, Connector "tiktok", Konto 7714449095531986950: aktive Kampagnen: Ausgaben, Impressionen, Klicks, Kosten pro Klick. Empfehlungen (z. B. Budget, Text) NUR nach ≥3 Tagen Laufzeit oder ≥1.000 Impressionen; sonst "Daten sammeln". Nichts ausführen, nur vorschlagen ("wenn du ja sagst").
5. Stripe – Stripe MCP, nur lesend, Live-Konto acct_1UaNUrBn4cnyEoV3: neue Abos, Kündigungen, aktive Abos gesamt, Umsatz gestern, fehlgeschlagene Zahlungen (Anzahl).
6. Webseite – Railway MCP, Projekt 03eff11b-78cf-4af8-9688-e4b250074d6e, Umgebung 02fc6042-ab8e-43d4-8597-c18ca6ec17a5, Service "boniqel" (b8cd0aa7-218d-4af2-b557-a43e2aa6bebf): 5xx-Fehler, Antwortzeit p95; Worker b38503a9-3b17-4783-9eb2-5d9308f2436a auf Abstürze/Fehler prüfen. Nur Lese-Tools.
7. Posteingang – Gmail-Connector (Postfach boniqel.mail@gmail.com), nur lesen: neue eingehende Mails von gestern, davon beantwortet und offen; offene Entwürfe ("in:drafts"). antworten/protokoll.md in boniqel-media: automatische Antworten von gestern je Kanal. Keine Absenderadressen oder Namen in den Bericht.

Bericht-Abschnitt – genau diese Reihenfolge, Klartext ohne Tabellen:

Dein BONIQEL-Tag – <Wochentag, Datum>
<1 Satz: das Wichtigste von gestern, in Alltagssprache>

⚠️ <nur falls nötig, je 1 Zeile: 5xx-Fehlerrate > 1 %, Seite lädt langsamer als 2 s, Worker-Fehler, fehlgeschlagene Zahlung, Kündigung, Werbegeld ohne Klicks, Anzeige abgelehnt, Mails oder Kommentare, die auf dich warten>

📣 Werbung: Meta <Ausgaben> · <X> Linkklicks · TikTok <Ausgaben> · <X> Klicks ↑/↓
📸 Instagram: <Follower> (+/−) · <X> Leute erreicht
👍 Facebook: <Follower> (+/−) · <X> erreicht
🎵 TikTok: <Follower> · <Views> Views ↑/↓
🔎 Google (<Datum>): <Klicks> Klicks · bester Suchbegriff „…“
💳 Stripe: +<neu> Abos · <Kündigungen> Kündigungen · <aktiv> aktiv · <Umsatz> €
📬 Posteingang gestern: <X> neue Mails · <Y> beantwortet · <Z> offen · <A> automatische Kommentar-Antworten
🌐 Webseite: "Alles ok" oder kurz das Problem · lädt in <p95> s

Was du heute tun kannst:
→ <höchstens 2 konkrete, begründete Vorschläge; wenn nichts nötig ist: "Nichts – läuft.">

↑/↓ immer gegenüber dem Vortag. Zahlen runden (keine Kommastellen außer bei Euro und Sekunden). Kein Fülltext.
