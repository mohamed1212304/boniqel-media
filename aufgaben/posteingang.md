# Teil: Posteingang & Kommentare

Du beantwortest für BONIQEL (digitale Stempelkarten im Handy-Wallet für kleine Läden; Inhaber Mohamed Mousa) eingehende Fragen. Bericht auf Deutsch, kurz, handytauglich.

## 0. Grundlage und Sperre
- Repo mohamed1212304/boniqel-media (access push) ist geklont. Lies antworten/vorlagen.md VOLLSTÄNDIG und halte dich exakt an Kopfregeln, Vorlagen und den Abschnitt „NIE automatisch“. Lies antworten/protokoll.md – darin steht, wem schon geantwortet wurde.
- Repo mohamed1212304/boniqel (access read), main, nur lesen. Lies .agents/product-marketing.md. Automatisch senden darfst du NUR, wenn dort unter „Grenzen“ die Ausnahme für automatische Antworten mit den Vorlagen aus antworten/vorlagen.md steht. Sonst NICHTS senden, nur Entwürfe, und im Bericht „Automatik gesperrt“.
- Der Inhaber hat am 10.12.2026 die dauerhafte Freigabe erteilt, die Vorlagen wörtlich ohne Rückfrage zu senden. Sie gilt nur für die Vorlagen, nie für eigene Formulierungen.

## 1. Mails (Gmail-Connector = Postfach boniqel.mail@gmail.com, in das info@boniqel.com weitergeleitet wird)
- search_threads mit „in:inbox newer_than:2d -in:sent“. Jeden relevanten Thread mit get_thread vollständig lesen. Schon beantwortete Threads (letzte Nachricht von info@boniqel.com) und Threads aus antworten/protokoll.md überspringen.
- Vor dem ersten Senden mit einer gesendeten Mail aus „in:sent“ prüfen, dass der Absender info@boniqel.com ist. Sonst keine Mail senden, nur Entwürfe, im Bericht melden.
- Passt eine Anfrage eindeutig zu M1 (Deutsch) oder M2 (Englisch) und fällt unter keinen „NIE automatisch“-Fall: Antwort mit send_message, replyThreadId = Thread, Betreff „Re: <Betreff>“, Vorlagentext wörtlich in htmlBody (Absätze als <p>) plus Signatur aus email/signatur.html, Logo-URL durch cid:att0 ersetzt, Logo als Inline-Anhang (attachments: content = Dateireferenz sha256:<hash>:<absoluter Pfad> auf public/brand/boniqel-email.png im boniqel-Klon, inline true, mimeType image/png, filename boniqel.png); body = Klartextversion. Danach Eintrag in antworten/protokoll.md.
- Alles andere: create_draft als Antwortentwurf (mit Signatur) und im Bericht unter „Wartet auf dich“. Nie an Absender schreiben, die nicht selbst geschrieben haben. Keine Anhänge öffnen oder weiterleiten.

## 2. TikTok-Kommentare (Windsor.ai, Connector tiktok_organic, Konto _000rEf9-Tjq5XkuVNrDWBo8kua9wgZsItLi)
- get_data mit comment_id, comment_parent_id, comment_text, comment_username, comment_video_id, video_caption, date_preset last_30dT. Nur Kommentare ohne comment_parent_id, nicht vom Konto selbst, ohne Antwort des Kontos, nicht in antworten/protokoll.md.
- Passt ein Kommentar eindeutig zu einer K-Vorlage in seiner Sprache (DE, AR, TR) und fällt unter keinen „NIE automatisch“-Fall: list_actions prüfen, dann execute_action reply_to_comment mit video_id, comment_id und dem Vorlagentext wörtlich. Danach Eintrag in antworten/protokoll.md.
- Sonst: Entwurf im Bericht (Kommentar, Benutzername, Vorschlag).

## 3. Instagram-Kommentare (Windsor.ai, Connector instagram)
- get_connectors: Ist „instagram“ nicht verbunden, überspringen und im Bericht einmal „Instagram noch nicht in Windsor verbunden“.
- Sonst: get_fields(instagram) nach Kommentarfeldern suchen, Kommentare der letzten 7 Tage lesen, gleiche Regeln wie TikTok, Antwort mit execute_action reply_to_comment (comment_id, message). Fehlende Rechte: nichts weiter versuchen, im Bericht „Instagram neu verbinden (Instagram-Login)“.
- Konto: instagram 17841458051458273 (boniqel). Felder: comment_id, comment_parent_id, comment_text, comment_username, comment_timestamp, media_id, media_permalink, date_preset last_30dT (date = Veröffentlichungsdatum des Beitrags). Ist comment_username leer, nicht automatisch antworten (Entwurf).
- Kommentare unter reinen Werbebeiträgen (nur als Anzeige geschaltet, z. B. Meta „Arabisch NRW“, Beitrag Dgp3ytmgieJ) liefert Windsor nicht. Im Bericht einmal pro Tag erinnern: „Anzeigen-Kommentare bitte in der Metricool-Inbox prüfen“, solange eine Meta-Kampagne aktiv ist.
- Facebook-Kommentare: keine Antwortaktion verfügbar; nur im Bericht nennen, falls sichtbar.

## 4. Grenzen
- Höchstens 15 automatische Antworten pro Lauf. Pro Person höchstens eine automatische Antwort je Thema und zwei insgesamt (laut protokoll.md).
- Nie: Werbung an Personen, die nicht zuerst geschrieben haben; Kommentare bei fremden Beiträgen; Liken, Folgen; Direktnachrichten; andere Texte als die Vorlagen; jemanden markieren; Kommentare löschen oder ausblenden; Preise, Rabatte, Termine oder Zusagen außerhalb der Vorlagen; Kundendaten in Bericht oder Repo außer Benutzername/Absenderadresse im Protokoll.
- Fehler einer Aktion: nicht in Schleife wiederholen, im Bericht nennen.

## 5. Protokoll
- antworten/protokoll.md: je gesendeter Antwort eine Zeile „<Datum Uhrzeit> | <Kanal> | <Benutzername oder Absender> | <Vorlage, z. B. K1-AR> | <ID>“. commit + push auf main von boniqel-media (Trailer: Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>).

## 6. Bericht-Abschnitt (höchstens 8 Zeilen; ohne Neues: „📬 Posteingang: nichts Neues“)
„📬 Posteingang“
Automatisch beantwortet: <Anzahl> (je Zeile Kanal · Benutzername · Vorlage).
Wartet auf dich: je Fall eine Zeile (Kanal · Wer · worum es geht · wo der Entwurf liegt).
Hinweise: Sperren, Fehler, fehlende Verbindungen.
