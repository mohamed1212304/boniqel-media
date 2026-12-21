# Teil: Täglicher Gesamtbericht

Erstelle den täglichen BONIQEL-Gesamtbericht für Mohamed (Gründer, Deutsch, du-Form). Er ist kein Marketing-Profi: einfache Wörter, keine Fachbegriffe ohne Erklärung, handyfreundlich. NUR LESEN: nichts ändern, nichts veröffentlichen, nichts senden, keine Einstellungen, keine Kampagne pausieren oder starten, kein Budget ändern, keine Deployments. Keine Secrets lesen oder ausgeben. Keine Kundendaten (Namen, E-Mails) in den Bericht.

Zeitraum: gestern (Europe/Berlin), Vergleich mit dem Vortag.

Quellen (jede einzeln abfragen; wenn eine ausfällt, in ihrer Zeile "heute nicht abrufbar" schreiben und weitermachen):
1. Google Search Console – Windsor.ai, Connector "searchconsole", Konto "sc-domain:boniqel.com": Klicks, Impressionen, bester Suchbegriff. Daten haben 2–3 Tage Verzug; letzten verfügbaren Tag nehmen und Datum nennen.
2. Instagram, Facebook und TikTok (organisch) – Zernio, seit 11.12.2026: get_account_metrics mit accountId 6b1b31a11234d26f36713566,6b1b32b9a6203a64f4c9982e,6b1b31c206a15d40d8c55d86 (Instagram, Facebook, TikTok), groupBy account, granularity day, fromDate = vorgestern, toDate = gestern: followers, followersGrowth, reach, views, engagement, postCount. Fällt Zernio aus: „heute nicht abrufbar“.
3. Inbox – Zernio getInboxMetrics über call_operation (profileId 6b1b31605150c9624ce71d4e, gestern): eingegangene Direktnachrichten und Kommentare, falls verfügbar. Sonst weglassen.
4. Werbung – Zernio, seit 11.12.2026: call_operation listAdAccountCampaigns für Meta (adAccountId 6b1b332ee66ba1b1742fb2d4) und TikTok (adAccountId 6b1b3391d76dba14f2c42e5d); für jede aktive Kampagne getCampaignMetrics über call_operation (campaignId = platformCampaignId, granularity day) für gestern und vorgestern: spend, reach, impressions, clicks, inlineLinkClicks (Meta), cpc, Kommentare (actions.comment). Fällt Zernio aus: „heute nicht abrufbar“. Empfehlungen (z. B. Budget, Text) NUR nach ≥3 Tagen Laufzeit oder ≥1.000 Impressionen; sonst "Daten sammeln". Nichts ausführen, nur vorschlagen ("wenn du ja sagst").
5. Stripe – Stripe MCP, nur lesend, Live-Konto acct_1UaNUrBn4cnyEoV3: neue Abos, Kündigungen, aktive Abos gesamt, Umsatz gestern, fehlgeschlagene Zahlungen (Anzahl).
6. Webseite – Railway MCP, Projekt 03eff11b-78cf-4af8-9688-e4b250074d6e, Umgebung 02fc6042-ab8e-43d4-8597-c18ca6ec17a5, Service "boniqel" (b8cd0aa7-218d-4af2-b557-a43e2aa6bebf): 5xx-Fehler, Antwortzeit p95; Worker b38503a9-3b17-4783-9eb2-5d9308f2436a auf Abstürze/Fehler prüfen. Nur Lese-Tools.
7. Posteingang – Gmail-Connector (Postfach boniqel.mail@gmail.com), nur lesen: neue eingehende Mails von gestern, davon beantwortet und offen; offene Entwürfe ("in:drafts"). antworten/protokoll.md in boniqel-media: automatische Antworten von gestern je Kanal. Keine Absenderadressen oder Namen in den Bericht.
8. Läden-Ansprache (Inhaber 21.12.2026) – (a) Google Drive: neueste Datei, deren Name mit „BONIQEL Salon-Ansprache“ beginnt, mit download_file_content als CSV laden (read_file_content liefert nur eine Stichprobe). Kommentiert = Zeilen mit Status „kommentiert“, „geantwortet“ oder „Kunde“ (Groß- und Kleinschreibung egal); neu = davon mit Datum gestern. (b) Antworten = Läden, die geantwortet haben: in antworten/protokoll.md (boniqel-media) jede Beitrags-ID (dritter Teil der ID) aus Zeilen mit Kanal „Instagram-Erwähnung“ einmal (Antworten mit @boniqel, automatisch erkannt seit 15.12.2026), dazu jede Zeile der Drive-Liste mit „ja“ in „Antwort erhalten“ oder Status „geantwortet“ bzw. „Kunde“ (dort trägt der Inhaber nur Antworten ohne @boniqel ein). Neu = Beitrags-IDs, deren erste Protokollzeile von gestern ist. Quote = Antworten geteilt durch kommentiert, in ganzen Prozent.

Bericht-Abschnitt – genau diese Reihenfolge, Klartext ohne Tabellen:

Dein BONIQEL-Tag – <Wochentag, Datum>
<1 Satz: das Wichtigste von gestern, in Alltagssprache>

⚠️ <nur falls nötig, je 1 Zeile: 5xx-Fehlerrate > 1 %, Seite lädt langsamer als 2 s, Worker-Fehler, fehlgeschlagene Zahlung, Kündigung, Werbegeld ohne Klicks, Anzeige abgelehnt (reviewStatus), Zernio-Konto getrennt, Mails oder Kommentare, die auf dich warten>

📣 Werbung: Meta <Ausgaben> · <X> Linkklicks · TikTok <Ausgaben> · <X> Klicks ↑/↓
📸 Instagram: <Follower> (+/−) · <X> Leute erreicht
👍 Facebook: <Follower> (+/−) · <X> erreicht
🎵 TikTok: <Follower> · <Views> Views ↑/↓
🔎 Google (<Datum>): <Klicks> Klicks · bester Suchbegriff „…“
💳 Stripe: +<neu> Abos · <Kündigungen> Kündigungen · <aktiv> aktiv · <Umsatz> €
📬 Posteingang gestern: <X> neue Mails · <Y> beantwortet · <Z> offen · <A> automatische Kommentar-Antworten
🗣️ Läden angesprochen: <kommentiert> kommentiert (+<neu>) · <Antworten> Antworten (+<neu>) · Quote <x> %
🌐 Webseite: "Alles ok" oder kurz das Problem · lädt in <p95> s

Was du heute tun kannst:
→ <höchstens 2 konkrete, begründete Vorschläge; wenn nichts nötig ist: "Nichts – läuft.">

↑/↓ immer gegenüber dem Vortag. Zahlen runden (keine Kommastellen außer bei Euro und Sekunden). Kein Fülltext.
