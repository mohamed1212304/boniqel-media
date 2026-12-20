# KARTE-Serie: 10 Videos ohne Aufnahme des Inhabers

Stand: 15.12.2026. Auftrag des Inhabers (Chat, 15.12.2026): „Übernimm du was ich machen soll“ (statt selbst
aufzunehmen, produziert Claude die 10 Videos aus `2026-12-15-zehn-videos-karte.md`) und „Mache Andere 9 ab dem 27.12“.
Grund für den Start am 28.12.: Das ElevenLabs-Guthaben (Starter-Tarif) wird am 27.12.2026 um 22:25 aufgefüllt.

**Entscheidung des Inhabers (Chat, 15.12.2026 23:18): „erstelle die 2-10 nicht“.** Die Filme 2 bis 10 werden nicht produziert,
es gibt keinen geplanten Lauf dafür. Film 1 ist am 17.12.2026 um 18:30 eingeplant (Zernio-Post 6b21bce42fe293f7999bc96a).
Der Rest dieser Datei bleibt als Unterlage, falls der Inhaber die Serie später fortsetzen will; ohne neuen Auftrag nichts davon ausführen.

## Status

| Nr | Branche | Laden (Beispiel) | Kulisse | Symbol | Stand | Termin |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Barbershop | Barber Beispiel | barber (vorhanden) | scissors | eingeplant (reels/geplant/2026-12-17-karte-01-barber), Freigabe Inhaber | Do 17.12.2026 18:30 |
| 4 | Wimpern/Kosmetik | Studio Beispiel | kosmetik (neu) | lipstick | nicht erstellen (Inhaber 15.12.) | |
| 5 | Café | Café Beispiel | cafe (neu) | cup | nicht erstellen (Inhaber 15.12.) | |
| 2 | Nagelstudio | Nagelstudio Beispiel | nagelstudio (neu) | blossom | nicht erstellen (Inhaber 15.12.) | |
| 7 | Friseursalon | Salon Beispiel | salon (vorhanden) | scissors | nicht erstellen (Inhaber 15.12.) | |
| 6 | Bäckerei | Bäckerei Beispiel | baeckerei (neu) | croissant | nicht erstellen (Inhaber 15.12.) | |
| 3 | Döner/Imbiss | Imbiss Beispiel | imbiss (neu) | wrap | nicht erstellen (Inhaber 15.12.) | |
| 8 | Café | Café Beispiel | cafe (aus Nr. 5) | cup | nicht erstellen (Inhaber 15.12.) | |
| 10 | Bäckerei | Bäckerei Beispiel | baeckerei (aus Nr. 6) | croissant | nicht erstellen (Inhaber 15.12.) | |
| 9 | Kiosk | Kiosk Beispiel | kiosk (neu) | bag | nicht erstellen (Inhaber 15.12.) | |

Reihenfolge = Tabellenreihenfolge. Je Lauf höchstens 3 Filme. Ein Lauf trägt hier Stand und Termin ein.

## Was gilt (Inhaber-Entscheidungen)

- Vorlage: `marketing/social/karte-01-barber` im Repo mohamed1212304/boniqel, Branch `claude/video-karte-serie`
  (Bausteine: Kulisse mit Figuren und Wischblende, Rabatt-Schild, Ziffern 1 2 3, Wallet-Karte, Tageszähler,
  Sperrbildschirm mit Einwilligungs-Pille, Händler-Telefon Kundenpost, Händlerstimme, Kommentarfeld KARTE, Endkarte).
  Jeder Film bekommt einen eigenen Ordner `marketing/social/karte-NN-<branche>` (Kopie der Vorlage, eigene Szenen).
- `.claude/skills/boniqel-video/SKILL.md` auf demselben Branch gilt (Setup, Ehrlichkeit, Untertitel, Endkarte, Prüfung),
  mit diesen Abweichungen für die Serie: Stimme **Alexandro** (`JuAR5aASfomx0YTiNRiF`, `eleven_multilingual_v2`,
  Owner-Wahl 12.12.2026 für KARTE-Filme), keine v3-Tags, `atempo` 1,08 (Stimmprüfung „rot“ beim Tempo ist für
  diese Stimme bekannt und kein Abbruchgrund; Abbruch nur bei Text-Abweichung oder hörbarem Fehler),
  Sprechertext höchstens 60 Wörter (Werkzeug prüft das), kein Hook-Test, genau ein Take.
- Keine Kreise oder Ringe als Deko (02.12.2026). Stempelfelder wie die echte Karte (rund) sind erlaubt.
  Aus der Prüfung von Film 1 (15.12.2026): Hinweis-Pillen ohne Punkt, Lampen ohne Lichtkranz, nichts fällt
  durch die Untertitelzeile (Schilder erscheinen an ihrem Platz), die „Beispiel“-Pille wird während der echten
  Händlerstimme ausgeblendet und erst mit der nächsten Szene wieder gezeigt. Schilder nie über Gesichtern. Kundenpost-Ansicht
  immer „Wann: Jetzt senden“, Knopf „Senden“, Status „Gesendet“ („Planen“ steht nicht in der Faktenliste); das Häkchen
  „Ich habe Text und Empfänger geprüft.“ erst nach dem Tippen. Beginnt eine Untertitelseite einen Satz, groß schreiben.
  Senden-Knopf im Kommentarfeld mit neutralem Pfeil. Die Vorlage `karte-01-barber` enthält diese Korrekturen schon.
- Wallet-Mitteilungen zeigen als Symbol den Anfangsbuchstaben des Ladens, nicht das BONIQEL-Logo (08.12.2026).
- Kein „KI-generiert“-Schild im Video; beim Posten als KI-generiert kennzeichnen (06.12.2026).
- Eine Aufforderung: „Kommentiere KARTE!“ im Film, „Kommentiere KARTE, dann bekommst du eine Beispielkarte für …“
  in der Bildunterschrift. Kein Teilen-Aufruf, kein Link, höchstens 5 Hashtags. Endkarte ohne zweite Aufforderung:
  „9,99 € im Monat“, „14 Tage kostenlos · monatlich kündbar“, „boniqel.com“; 1,2 s KARTE-Halt, dann 3,4 s Endkarte.
- Bilder nur selbst gezeichnet (SVG in `kulissen.py`/`figuren.py`, wie Barber und Salon). Keine Fotos, keine
  Bilder über ElevenLabs (Inhaber), keine fremden Marken. Neue Kulissen: ein Blickpunkt, Ladenschild mit dem
  Beispielnamen, passende Figur (Varianten in `figuren.py` ergänzen, z. B. Schürzenfarbe), „Beispiel“-Pille immer.
- Händlerstimme (Asselner Barber Shop) nur in Barber- und Friseur-Filmen, wörtlich gekürzt mit Ladenname, Ort und Stand.
- Fakten nur aus `antworten/wissen.md`. App-Wortlaute wie in der Vorlage (aus `src/lib`).

## Ablauf je Film

1. Ordner anlegen, `text.json` (Seiten 1–5 Wörter, je Seite genau ein oranges Schlüsselwort, `spoken_aliases` für
   Zahlen, zwei Standbilder: Seite 1 = Titelbild, eine Szene aus der Mitte), `sprechertext.txt` = Text unten wörtlich.
2. Szenen in `film.js`/`film.template.html` an die Seiten binden, neue Kulisse bauen, `build.py`, `render.py draft`,
   Kontaktbogen alle 0,7 s ansehen (nichts abgeschnitten, keine Überlappungen, Übergänge sauber).
3. ElevenLabs: `account_get_usage`; reicht das Guthaben nicht für den Take (Kostenschätzung mit `estimate_only`),
   abbrechen und melden. Ein Take: `creative_create_flow`, `creative_generate_speech` (Alexandro,
   `eleven_multilingual_v2`, `generations_count` 1) → `creative_get_generations` → MP3 per curl in einen neuen leeren
   Ordner → `tools/elevenlabs_reel.py connector-take … --stimme-id JuAR5aASfomx0YTiNRiF --stimme-name Alexandro
   --modell eleven_multilingual_v2`; Wortzeiten mit `creative_transcribe_audio` (connect_from der Sprach-Knoten,
   kostenlos) → `words_download_url` per curl → `wortzeiten-import`; `stimme_regie.py`; `atempo` 1,08 setzen;
   `neuer_ton.py`.
4. `render.py stills`, Standbilder nach `assets/marketing/social/<name>/entwurf/`, `render.py film`, `poster`, `srt`.
5. Prüfer-KI: neuer Subagent (Agent-Tool, general-purpose), der die Entstehung nicht kennt, genau wie in
   `aufgaben/social-wochenplan.md` Abschnitt 5 (Bilder alle 1,5 s, cover.png, untertitel.srt, texte.md,
   stimme-regie.json, Faktenliste, Grenzen und Proof Points, Hook-Regeln) plus den Abschnitt „Was gilt“ dieser Datei.
   Bei Ablehnung einmal überarbeiten (nur Bild/Text, kein neuer Take), neuer Prüfer; zweite Ablehnung → nach
   `reels/verworfen/` mit Gründen.
6. Freigegeben: Ordner `reels/geplant/<datum>-karte-NN-<branche>/` in boniqel-media (reel.mp4, cover.png,
   cover-4x5.png, untertitel.srt, texte.md, info.json), commit + push; Quellen (ohne Medien) auf
   `claude/video-karte-serie` committen und pushen, nie nach main.
7. Einplanen über Zernio wie `aufgaben/social-wochenplan.md` Abschnitt 6 (Reel; Instagram, Facebook, TikTok;
   KI-Kennzeichnung), nächster freier Termin Di, Do oder Sa um 18:30 (Europe/Berlin), mindestens 24 h nach dem
   Lauf, nie 24.–26.12. und 31.12.–01.01., nie an einem Tag, an dem schon ein Beitrag geplant ist (list_posts).
   Ist Instagram in Zernio getrennt, trotzdem mit einplanen und im Bericht sagen.
8. Stichwort-DM: Nach der Veröffentlichung (ein späterer Lauf oder der Posteingang) je Instagram- und
   Facebook-Beitrag eine Zernio-Kommentar-Automation wie `KARTE · Barbershop-Reel · Instagram`
   (6b1f0018cd1626bfc0f0c87d): Stichwort KARTE, matchMode „exact“, repeat „once“, DM = D1-KARTE der Branche,
   öffentliche Antwort „Schau in deine Nachrichten 📩“ erst nach gesendeter DM. Fehlt die D1-KARTE-Variante der
   Branche in `antworten/vorlagen.md`, dort anlegen: derselbe Wortlaut wie „Barbershop“, nur Branche und
   Branchenseite getauscht (boniqel.com/de/branchen/<slug>). TikTok: D2-KARTE mit der Branchenseite.

## Sprechertexte (wörtlich, je höchstens 60 Wörter, Fakten geprüft am 15.12.2026)

### 4 · Wimpern und Kosmetik (Branchenseite kosmetik)

Du machst Saras Wimpern. Sie sagt: Bis in drei Wochen! Drei Wochen vergehen, dann vier, dann sechs. Sara kommt nicht. Sie hat es einfach vergessen. Deine Papierkarte liegt unten in ihrer Handtasche. Mit der Stempelkarte im Handy, ganz ohne App, bekommt sie nach dreißig Tagen automatisch eine Erinnerung, wenn sie zugestimmt hat. Kommentiere KARTE!

Szenen: Studio, Kundin geht („Bis in drei Wochen!“), Tageszähler bis 30, Papierkarte verschwindet in der Tasche,
Wallet-Karte, Sperrbildschirm „Deine Wimpern sind fällig? Diese Woche ist noch was frei.“ mit Einwilligungs-Pille, KARTE.

### 5 · Café: Ein Stammgast ist schon weg (Branchenseite cafe)

Es gibt einen Stammgast, den du schon verloren hast. Und du weißt es noch nicht. Drei Cappuccino die Woche, dann nichts mehr. Eine Papierkarte merkt das nicht. Eine Karte im Handy schon: Wer dreißig Tage nicht da war, steht automatisch in einer eigenen Liste. Und genau diese Leute bekommen eine kurze Nachricht, wenn sie zugestimmt haben. Kommentiere KARTE!

Szenen: Café mit leerem Stammplatz, Tageszähler, Händler-Telefon „Nachricht senden“ mit Gruppe „Seit 30 Tagen nicht da“,
Sperrbildschirm mit Einwilligungs-Pille, KARTE. Keine Euro-Rechnung im Film.

### 2 · Nagelstudio: Nie ohne Kundinnen (Branchenseite nagelstudio)

Wenn ich ein Nagelstudio hätte, würden mir nie die Kundinnen ausgehen. Ohne Rabatte. Drei Dinge. Eins: Die Stempelkarte liegt im Handy, ohne App. Zwei: Jedes Auffüllen ein Stempel, und du bestimmst die Prämie. Drei: Dreißig Tage nicht da? Dann kommt automatisch eine Nachricht, wenn sie zugestimmt hat. Ein Nagelstudio verdient an der Kundin, die wiederkommt. Kommentiere KARTE!

Szenen wie Film 1 (Wischblende leerer Platz → Kundin am Tisch, Rabatt-Schild, 1 2 3, Wallet-Karte, Händler stempelt,
Tageszähler und Sperrbildschirm, KARTE).

### 7 · Friseursalon: Samstag voll, Dienstag leer (Branchenseite friseur)

Dein Salon ist samstags voll und dienstags leer. Dabei kann auch der Dienstag Geld bringen. Schick deinen Stammkundinnen am Montag eine kurze Nachricht: Dienstag ist noch was frei. Sie landet auf ihrem Sperrbildschirm, wenn sie zugestimmt haben. Und dienstags gibt's zwei Stempel statt einem. Für einen vollen Dienstag brauchst du keine Werbung. Kommentiere KARTE!

Szenen: Salon (Kulisse salon) voll/leer per Wischblende, Händler-Telefon Kundenpost an „Alle mit Einwilligung“,
Sperrbildschirm, Wallet-Karte mit zwei Stempeln auf einmal, KARTE.

### 6 · Bäckerei: Nachricht aufs Handy (Branchenseite baeckerei)

Wie kommt eine Nachricht von deinem Bäcker auf deinen Sperrbildschirm? Ohne App, ohne Handynummer. Der Trick ist die Stempelkarte im Wallet. Über sie schickt der Bäcker höchstens einmal die Woche eine kurze Nachricht, aber nur, wenn du zugestimmt hast. „Frische Zimtschnecken sind da.“ Hast du eine Bäckerei? Kommentiere KARTE!

Szenen: Sperrbildschirm mit Nachricht vom „Bäckerei Beispiel“ (Hook), Wallet-Karte, Einwilligungs-Pille, Bäckerei-Kulisse, KARTE.

### 3 · Döner/Imbiss: Drei Dinge sofort (Branchenseite imbiss-doener)

Wenn ich einen Dönerladen hätte, würde ich drei Dinge sofort machen. Eins: Jeder zehnte Döner gratis, aber nicht auf Pappe, sondern im Handy, ohne App. Zwei: Zwischen vierzehn und siebzehn Uhr gibt's zwei Stempel statt einem. Drei: Vierzehn Tage nicht da? Dann kommt automatisch eine Nachricht, wenn er zugestimmt hat. Döner gibt's überall. Deiner hat die Stempel. Kommentiere KARTE!

Szenen: Imbiss-Kulisse, 1 2 3, Pappkarte → Wallet-Karte (10 Felder, Symbol wrap), Uhr 14–17 mit zwei Stempeln auf einmal,
Tageszähler bis 14 und Sperrbildschirm, KARTE.

### 8 · Café: Warum keiner die Karte vollmacht (Branchenseite cafe)

Zehn Stempel, dann ein Kaffee gratis. Genau deshalb machen so wenige deine Karte voll. Forscher haben das getestet: Acht leere Felder gegen zehn Felder mit zwei geschenkten Stempeln. Die zweite Karte machten fast doppelt so viele voll. Also: Gib beim ersten Besuch gleich zwei Stempel. Wie viele Stempel pro Besuch gehen, stellst du selbst ein. Kommentiere KARTE!

Szenen: zwei Karten nebeneinander (8 leer / 10 mit 2 geschenkt), Balken 19 % und 34 % mit Quelle im Bild
„Nunes & Drèze, Journal of Consumer Research, 2006“, Händler gibt 2 Stempel, KARTE.

### 10 · Bäckerei: Erstes Croissant gratis (Branchenseite baeckerei)

Erstes Croissant gratis. Aber worum geht es der Bäckerei wirklich? Ums zweite. Ein Gratis-Croissant allein endet an der Tür. Das Croissant gibt es, wenn er an der Theke den QR-Code scannt. Dann hat er deine Stempelkarte im Handy, und du gibst gleich den ersten Stempel. Das erste Croissant kostet dich Geld. Erst das zweite bringt welches. Kommentiere KARTE!

Szenen: Bäckerei-Kulisse, Croissant, QR-Aufsteller an der Theke, Scan, Wallet-Karte mit erstem Stempel, KARTE.

### 9 · Kiosk: Er zahlt und geht (Branchenseite kiosk-laden)

Dein Stammkunde zahlt, sagt Tschüss und geht. Und du hast nichts von ihm, keine Nummer, keine Mail. Neue Ware da? Er erfährt es nur, wenn er zufällig vorbeikommt. Ein QR-Code an der Kasse ändert das: Er scannt einmal, hat deine Stempelkarte im Handy, und du erreichst ihn einmal die Woche, wenn er zugestimmt hat. Kommentiere KARTE!

Szenen: Kiosk-Kulisse, Kunde geht, QR-Code an der Kasse, Wallet-Karte, Sperrbildschirm „Neue Ware ist da.“ mit
Einwilligungs-Pille, KARTE.

## Bildunterschriften (Muster aus Film 1, `reels/entwurf/2026-12-15-karte-01-barber/texte.md`)

Erste Zeile = Einstieg des Films. Danach 1–2 Sätze mit den Fakten des Films. Dann genau:
„Kommentiere KARTE, dann bekommst du eine Beispielkarte für dein(e/en) <Laden>.“ Danach höchstens 5 Hashtags.
