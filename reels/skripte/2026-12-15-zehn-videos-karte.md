# 10 Videos mit Stichwort KARTE (Talking Head, Inhaber spricht selbst)

Stand: 15.12.2026. Auftrag des Inhabers (Chat, 15.12.2026): Die Methode aus einem TikTok von @leonweidner_ für BONIQEL umsetzen.

Lesefassung für den Inhaber (gleicher Inhalt, mit Diagramm): Claude Doc „BONIQEL: 10 Videos mit KARTE“, https://claude.ai/artifact/7cYxD4QUFbwh52mueaWed5

Methode in drei Schritten:

1. Die erfolgreichsten Videos der Nische heraussuchen. Für Leads zählen die Videos mit den meisten Stichwort-Kommentaren.
2. Skripte nach demselben Aufbau und mit demselben Kern schreiben, umgemünzt auf BONIQEL.
3. Nicht ablesen: jeden Satz einmal lesen und mit eigenen Worten in die Kamera sagen. 10 bis 20 Videos lang.

Quelle der Vorlagen: Apify-Abruf vom 15.12.2026 (Datensatz AcsgcTEHjdk5Rb9lo), 71 Beiträge von treueclub, taggt_, stammvorteil und trytappi, 4 Monate rückwirkend. Viele dieser Videos liefen als bezahlte Werbung; die Aufrufe sind deshalb höher als organisch.

Regeln für alle Skripte:

- Nur Fakten aus `antworten/wissen.md`. Keine Wettbewerber nennen, keine Umsatzversprechen. Rechenbeispiele im Bild als „Beispiel“ kennzeichnen.
- Kundenpost: nur Kunden mit Einwilligung, höchstens eine Werbung pro Woche, 9 bis 20 Uhr, keine Namen, keine Links. Automatische Erinnerung „Kunden, die länger nicht da waren“: nach 14 oder 30 Tagen, nur mit Einwilligung; den Text dazu schreibt der Laden selbst (`src/lib/wallet-messages-merchant-text.ts`, `inactiveText`).
- Keine Standort-Hinweise („Nähe-Push“), keine Mitgliedschaften, kein „Kunden werben Kunden“: gibt es bei BONIQEL nicht.
- Händlerstimme nur wörtlich oder gekürzt, mit Ladenname und Stand (Asselner Barber Shop, Stand Dezember 2026).
- Gesprochener Aufruf am Ende immer: „Schreib KARTE in die Kommentare, dann schick ich dir eine Beispielkarte für …“. Die Stichwort-DM schickt den Link zur passenden Branchenseite (Muster D1-KARTE in `antworten/vorlagen.md`).

## Vorlagen (nach Stichwort-Kommentaren)

Gezählt sind alle Kommentare unter dem Beitrag, nicht nur das Stichwort. Alle Vorlagen enden mit einem Stichwort-Aufruf.

| Rang | Vorlage | Anbieter | Kommentare | Aufrufe | Länge | Unser Skript |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | „If I opened a barbershop, I’d never have an empty chair. And not with discounts.“ https://www.instagram.com/p/Df2u4JBvV9z/ | trytappi | 2.383 | 590.712 | 62 s | 1 |
| 2 | „Ever had your phone buzz right as you walked past a restaurant?“ https://www.instagram.com/p/De_3AsJO9Ah/ | trytappi | 1.051 | 244.807 | 47 s | 6 |
| 3 | „If I opened a nail salon, I’d never run out of nails to paint.“ https://www.instagram.com/p/DgIXmLRiBaS/ | trytappi | 970 | 203.883 | 63 s | 2 |
| 4 | „You do Chloe’s lashes. She says: See you in three weeks!“ https://www.instagram.com/p/Dgk15bDMydZ/ | trytappi | 552 | 325.332 | 39 s | 4 |
| 5 | „If I opened a restaurant, I’d never have an empty table.“ https://www.instagram.com/p/DgW-9tNCPNM/ | trytappi | 474 | 63.627 | 79 s | 3 |
| 6 | „There’s a customer you’ve already lost… and you don’t know it yet.“ https://www.instagram.com/p/Dem7N8OBENI/ | trytappi | 465 | 133.768 | 39 s | 5 |
| 7 | „Die beste Werbung? Deine eigenen Kunden!“ https://www.instagram.com/p/DfKpMP8t045/ | taggt_ | 383 | 138.167 | 68 s | – (Kunden werben Kunden gibt es bei BONIQEL nicht) |
| 8 | „Your first coffee’s free. So what’s the café really after?“ https://www.instagram.com/p/DetcBlEC7jS/ | trytappi | 383 | 66.899 | 33 s | 10 |
| 9 | „Walked past a shop and their offer popped up? No, nobody’s tracking you.“ https://www.instagram.com/p/DekBDa0M5Df/ | trytappi | 336 | 122.501 | 33 s | 6 |
| 10 | „Your barbershop is full on Saturday and empty on Tuesday.“ https://www.instagram.com/p/DgpR_FQIGY0/ | trytappi | 327 | 35.648 | 62 s | 7 |
| 11 | „Wenn ich einen Dönerladen hätte, würde ich diese drei Strategien umsetzen“ https://www.instagram.com/p/Dg5u6pgNh32/ | taggt_ | 137 | 46.191 | 68 s | 3 |
| 12 | Inhalt nicht im Datensatz (Beschreibung nur „Kommentiere Treue“) https://www.instagram.com/p/DgxPRcqRAWC/ | treueclub | 131 | 274.070 | 43 s | – |
| 13 | „‘Ten stamps and your next coffee’s free’ is why nobody finishes your card.“ https://www.instagram.com/p/Det1fE0C_bK/ | trytappi | 84 | 62.557 | 35 s | 8 |
| 14 | „Dein Kunde ist zufrieden, bezahlt und verlässt dein Restaurant.“ https://www.instagram.com/p/DgsyGKYzbvH/ | taggt_ | 63 | 83.303 | 52 s | 9 |

Was die Videos oben gemeinsam haben:

- Erster Satz: eine Lage aus dem Ladenalltag oder „Wenn ich einen … hätte“, dazu ein Versprechen. Höchstens etwa 15 Wörter.
- Eine Branche pro Video (Barber, Nägel, Wimpern, Restaurant) statt „für alle Läden“.
- Drei konkrete Ideen, jeweils mit einer Beispiel-Nachricht in Anführungszeichen.
- Ein Schlusssatz zum Merken („Ein Barbershop verdient nicht am Haarschnitt, sondern am Kunden“).
- Aufruf: Stichwort kommentieren, dazu „Kennst du einen Barber? Schick ihm das.“
- 33 bis 79 Sekunden.

## Die 10 Skripte

Bei jedem Skript: Text oben im Bild steht während des ganzen Videos (wie im Beispielvideo). „Genau so sagen“ gilt nur für den ersten Satz und den Schluss; alles dazwischen in eigenen Worten.

### 1 · Barbershop: Nie ein leerer Stuhl

- Vorlage: Rang 1 (2.383 Kommentare). Branchenseite: boniqel.com/de/branchen/barber
- Text oben im Bild: Leere Stühle im Barbershop? (So würde ich es lösen)
- Erster Satz, genau so: „Wenn ich einen Barbershop hätte, hätte ich nie einen leeren Stuhl. Und zwar ohne Rabatte.“
- In eigenen Worten:
  1. Die Stempelkarte liegt im Handy, nicht in der Hosentasche. Kunde scannt einmal den QR-Code, die Karte landet im Wallet neben seinen Bankkarten. Keine App.
  2. War einer 30 Tage nicht da, bekommt er automatisch eine kurze Nachricht auf den Sperrbildschirm: „Dein Fade wächst raus. Donnerstag ist noch was frei.“ Nur, wenn er zugestimmt hat.
  3. Ruhiger Dienstag? Einmal die Woche eine Nachricht an alle: „Dienstag ohne Termin, doppelte Stempel.“
  4. Beweis, wörtlich: Der Asselner Barber Shop in Dortmund sagt: „Wir haben mittlerweile über 80 Kunden auf der Karte.“ (Im Bild: Asselner Barber Shop, Stand Dezember 2026)
- Schluss, genau so: „Ein Barbershop verdient nicht am Haarschnitt. Er verdient am Stammkunden. Schreib KARTE in die Kommentare, dann schick ich dir eine Beispielkarte für deinen Barbershop.“
- Beschreibung: Kommentiere KARTE, dann schicke ich dir eine Beispielkarte für deinen Barbershop. 👇 / Kennst du einen Barber? Schick ihm das. / #barbershop #barber #friseur #stempelkarte #stammkunden

### 2 · Nagelstudio: Nie ohne Kundinnen

- Vorlage: Rang 3 (970 Kommentare). Branchenseite: boniqel.com/de/branchen/nagelstudio
- Text oben im Bild: Kundinnen kommen nicht wieder? (So würde ich es machen)
- Erster Satz, genau so: „Wenn ich ein Nagelstudio hätte, würden mir nie die Kundinnen ausgehen. Und zwar ohne Rabatte.“
- In eigenen Worten:
  1. Schluss mit der Papierkarte in der Handyhülle. Die Kundin scannt einmal den QR-Code, tippt ihren Vornamen ein, fertig. Die Karte liegt in ihrem Wallet, ohne App.
  2. Jedes Auffüllen ein Stempel, und du bestimmst die Prämie. Zum Beispiel: jede sechste Nail-Art gratis.
  3. Auffüllen ist alle drei, vier Wochen fällig. Bleibt eine 30 Tage weg, bekommt sie automatisch eine Nachricht aufs Handy: „Deine Nägel sind fällig? Diese Woche ist noch was frei.“ Nur, wenn sie zugestimmt hat.
- Schluss, genau so: „Ein Nagelstudio verdient nicht am einzelnen Set. Es verdient an der Kundin, die wiederkommt. Schreib KARTE in die Kommentare, dann schick ich dir eine Beispielkarte für dein Nagelstudio.“
- Beschreibung: Kommentiere KARTE, dann schicke ich dir eine Beispielkarte für dein Nagelstudio. 👇 / Kennst du eine Nageldesignerin? Schick ihr das. / #nagelstudio #nageldesign #nails #stempelkarte #stammkunden

### 3 · Dönerladen: Drei Dinge sofort

- Vorlage: Rang 5 und 11 (474 und 137 Kommentare). Branchenseite: boniqel.com/de/branchen/imbiss-doener
- Text oben im Bild: Wenn ich einen Dönerladen hätte (3 Dinge, sofort)
- Erster Satz, genau so: „Wenn ich einen Dönerladen hätte, würde ich drei Dinge sofort machen.“
- In eigenen Worten:
  1. Jeder zehnte Döner gratis. Aber nicht auf Pappe: Der Kunde scannt den QR-Code an der Theke, während du schneidest. Karte im Handy, keine App.
  2. Zwischen 14 und 17 Uhr ist es ruhig? Dann gibt es in der Zeit zwei Stempel statt einem. Einmal die Woche erinnerst du alle per Nachricht aufs Handy daran.
  3. War einer 14 Tage nicht da, bekommt er automatisch eine kurze Nachricht: „Lange nicht gesehen. Heute gibt’s einen Stempel extra.“ Natürlich nur, wenn er zugestimmt hat.
- Schluss, genau so: „Döner gibt’s an jeder Ecke. Aber zu dir kommt er zurück, weil er schon sieben von zehn Stempeln hat. Schreib KARTE in die Kommentare, dann schick ich dir eine Beispielkarte für deinen Imbiss.“
- Beschreibung: Kommentiere KARTE, dann schicke ich dir eine Beispielkarte für deinen Dönerladen. 👇 / Dein Lieblingsdöner hat noch Papierkarten? Schick ihm das. / #döner #dönerladen #imbiss #stempelkarte #gastro

### 4 · Wimpern und Kosmetik: „Bis in drei Wochen!“

- Vorlage: Rang 4 (552 Kommentare, 17.154 Likes). Branchenseite: boniqel.com/de/branchen/kosmetik
- Text oben im Bild: „Bis in drei Wochen!“ (Und dann kommt sie nie)
- Erster Satz, genau so: „Du machst Saras Wimpern. Sie sagt: ‚Bis in drei Wochen!‘“
- In eigenen Worten:
  1. Drei Wochen vergehen. Vier. Sechs. Sara kommt nicht. Sie ist nicht sauer, sie hat es einfach vergessen. Und das Studio gegenüber hatte zufällig was frei.
  2. Deine Papier-Stempelkarte? Liegt irgendwo unten in ihrer Handtasche.
  3. Rechenbeispiel (im Bild „Beispiel“): Alle drei Wochen 45 €, das sind fast 800 € im Jahr. Weg.
  4. Mit BONIQEL liegt ihre Karte im Handy, im Wallet, ohne App. Jedes Auffüllen ein Stempel. Und nach 30 Tagen ohne Termin bekommt sie automatisch eine kurze Erinnerung aufs Handy, wenn sie zugestimmt hat.
- Schluss, genau so: „Und am Samstag liegt sie wieder bei dir. Schreib KARTE in die Kommentare, dann schick ich dir eine Beispielkarte für dein Studio.“
- Beschreibung: Kommentiere KARTE, dann schicke ich dir eine Beispielkarte für dein Kosmetikstudio. 👇 / Kennst du eine Lash-Stylistin? Schick ihr das. / #wimpern #wimpernverlängerung #kosmetikstudio #stempelkarte #stammkunden

### 5 · Café: Ein Stammgast ist schon weg

- Vorlage: Rang 6 (465 Kommentare). Branchenseite: boniqel.com/de/branchen/cafe
- Text oben im Bild: Ein Stammgast ist schon weg (Und du merkst es nicht)
- Erster Satz, genau so: „Es gibt einen Stammgast, den du schon verloren hast. Und du weißt es noch nicht.“
- In eigenen Worten:
  1. Drei Cappuccino die Woche. Dann: nichts mehr. Kein Streit, keine schlechte Bewertung. Er kommt einfach nicht mehr.
  2. Rechenbeispiel (im Bild „Beispiel“): 3,50 € dreimal die Woche, das sind über 500 € im Jahr.
  3. Eine Papierkarte merkt davon nichts. Eine Karte im Handy schon: Jeder Besuch wird gescannt, und wer seit 30 Tagen nicht da war, steht automatisch in einer eigenen Liste.
  4. Genau diesen Leuten schickst du eine kurze Nachricht auf den Sperrbildschirm. Nur ihnen, und nur, wenn sie zugestimmt haben.
- Schluss, genau so: „Nach 30 Tagen holst du ihn noch zurück. Nach einem halben Jahr eher nicht mehr. Schreib KARTE in die Kommentare, dann schick ich dir eine Beispielkarte für dein Café.“
- Beschreibung: Kommentiere KARTE, dann schicke ich dir eine Beispielkarte für dein Café. 👇 / Kennst du ein Café mit Papier-Stempelkarte? Schick ihm das. / #café #cafe #kaffee #stempelkarte #stammgäste

### 6 · Bäckerei: Wie kommt die Nachricht aufs Handy?

- Vorlage: Rang 2 und 9 (1.051 und 336 Kommentare). Dort geht es um Standort-Hinweise, die BONIQEL nicht hat; umgemünzt auf Kundenpost. Branchenseite: boniqel.com/de/branchen/baeckerei
- Text oben im Bild: Nachricht vom Bäcker aufs Handy? (Ohne App, ohne Nummer)
- Erster Satz, genau so: „Wie kommt eine Nachricht von deinem Bäcker auf deinen Sperrbildschirm? Ohne App, ohne Handynummer, ohne WhatsApp.“
- In eigenen Worten:
  1. Der Trick ist die Stempelkarte. Du hast beim Bäcker einmal den QR-Code gescannt und die Karte in deinem Wallet gespeichert, gleich neben deinen Bankkarten.
  2. Über diese Karte kann er dir eine kurze Nachricht schicken. Aber nur, wenn du zugestimmt hast, und höchstens einmal die Woche. Deine Nummer braucht er dafür nicht.
  3. Jetzt dreh es um: Wenn du der Bäcker bist, landest du genauso auf dem Handy deiner Stammkunden. „Frische Zimtschnecken sind da.“
- Schluss, genau so: „Keine Flyer, keine App, kein Werbebudget. Schreib KARTE in die Kommentare, dann schick ich dir eine Beispielkarte für deine Bäckerei.“
- Beschreibung: Kommentiere KARTE, dann schicke ich dir eine Beispielkarte für deine Bäckerei. 👇 / Kennst du einen Bäcker mit Papier-Stempelkarte? Schick ihm das. / #bäckerei #bäcker #stempelkarte #stammkunden #handwerk

### 7 · Friseursalon: Samstag voll, Dienstag leer

- Vorlage: Rang 10 (327 Kommentare). Branchenseite: boniqel.com/de/branchen/friseur
- Text oben im Bild: Samstag voll, Dienstag leer? (So füllst du den Dienstag)
- Erster Satz, genau so: „Dein Salon ist samstags voll und dienstags leer. Dabei kann auch der Dienstag Geld bringen.“
- In eigenen Worten:
  1. Am Montag eine kurze Nachricht an deine Stammkundinnen: „Dienstag ist noch was frei. Komm vorbei.“ Sie erscheint direkt auf ihrem Sperrbildschirm. Nur bei Kundinnen, die zugestimmt haben, höchstens einmal die Woche.
  2. Dienstags gibt es zwei Stempel statt einem. Wie viele Stempel pro Besuch gehen, stellst du selbst ein.
  3. Wer seit 30 Tagen nicht da war, bekommt automatisch eine Erinnerung. Genau die sind gerade fällig.
- Schluss, genau so: „Für einen vollen Dienstag brauchst du keine Werbung. Deine Kundinnen brauchen nur einen Grund, wiederzukommen. Schreib KARTE in die Kommentare, dann schick ich dir eine Beispielkarte für deinen Salon.“
- Beschreibung: Kommentiere KARTE, dann schicke ich dir eine Beispielkarte für deinen Salon. 👇 / Kennst du eine Friseurin? Schick ihr das. / #friseur #friseursalon #salon #stempelkarte #stammkunden

### 8 · Café: Warum keiner deine Karte vollmacht

- Vorlage: Rang 13 (84 Kommentare, 62.557 Aufrufe). Branchenseite: boniqel.com/de/branchen/cafe
- Text oben im Bild: Keiner macht deine Stempelkarte voll? (Ein Trick aus einer Studie)
- Erster Satz, genau so: „‚Zehn Stempel, dann ein Kaffee gratis.‘ Genau deshalb macht kaum jemand deine Karte voll.“
- In eigenen Worten:
  1. Am Anfang ist die Prämie einfach zu weit weg.
  2. Zwei Forscher in den USA haben das in einer Autowaschanlage getestet. Karte A: acht leere Felder. Karte B: zehn Felder, aber zwei Stempel schon geschenkt. Beide Male also acht Wäschen bis zur Prämie.
  3. Karte A haben 19 Prozent vollgemacht, Karte B 34 Prozent. Fast doppelt so viele. (Im Bild: Nunes & Drèze, Journal of Consumer Research, 2006)
  4. Also: Gib beim ersten Besuch gleich zwei Stempel. Wie viele Stempel du pro Besuch geben kannst, stellst du bei BONIQEL selbst ein.
- Schluss, genau so: „Gleiche Prämie, gleicher Aufwand. Nur der Start ist anders. Schreib KARTE in die Kommentare, dann schick ich dir eine Beispielkarte für dein Café.“
- Beschreibung: Kommentiere KARTE, dann schicke ich dir eine Beispielkarte für dein Café. 👇 / Studie: Nunes & Drèze (2006), „The Endowed Progress Effect“, Journal of Consumer Research. / #café #kaffee #stempelkarte #marketing #stammkunden

### 9 · Kiosk: Er zahlt und geht

- Vorlage: Rang 14 (63 Kommentare, 83.303 Aufrufe). Branchenseite: boniqel.com/de/branchen/kiosk-laden
- Text oben im Bild: Er zahlt und geht. (Und du erreichst ihn nie wieder?)
- Erster Satz, genau so: „Dein Stammkunde zahlt, sagt Tschüss und geht. Und du hast nichts von ihm. Keine Nummer, keine Mail, nichts.“
- In eigenen Worten:
  1. Neue Ware ist da? Morgen ist zu, weil Feiertag ist? Er erfährt es nur, wenn er zufällig vorbeikommt.
  2. Ein QR-Code an der Kasse ändert das. Er scannt einmal und hat deine Stempelkarte im Handy, ohne App.
  3. Und du kannst ihm einmal die Woche eine kurze Nachricht schicken, wenn er zugestimmt hat. Seine Nummer brauchst du dafür nicht.
- Schluss, genau so: „Er geht aus deinem Laden. Aber er bleibt erreichbar. Schreib KARTE in die Kommentare, dann schick ich dir eine Beispielkarte für deinen Kiosk.“
- Beschreibung: Kommentiere KARTE, dann schicke ich dir eine Beispielkarte für deinen Kiosk. 👇 / Kennst du einen Kiosk um die Ecke? Schick ihm das. / #kiosk #späti #einzelhandel #stempelkarte #stammkunden

### 10 · Bäckerei: Erstes Croissant gratis

- Vorlage: Rang 8 (383 Kommentare). Branchenseite: boniqel.com/de/branchen/baeckerei
- Text oben im Bild: Erstes Croissant gratis? (Darum geht es wirklich)
- Erster Satz, genau so: „Erstes Croissant gratis. Aber worum geht es der Bäckerei wirklich? Nicht ums erste Croissant. Ums zweite.“
- In eigenen Worten:
  1. Ein Gratis-Croissant allein endet an der Tür: gegessen, tschüss, nie wieder gesehen.
  2. Wenn es deine Bäckerei ist, mach es so: Das Gratis-Croissant gibt es, wenn er an der Theke den QR-Code scannt. Dann hat er deine Stempelkarte im Handy, ohne App, und der erste Stempel ist schon drauf.
  3. Ab jetzt sieht er bei jedem Besuch, wie nah die nächste Prämie ist. Und wenn er zugestimmt hat, erreichst du ihn einmal die Woche: „Frisches Bauernbrot ist da.“
- Schluss, genau so: „Das erste Croissant kostet dich Geld. Erst das zweite bringt welches. Schreib KARTE in die Kommentare, dann schick ich dir eine Beispielkarte für deine Bäckerei.“
- Beschreibung: Kommentiere KARTE, dann schicke ich dir eine Beispielkarte für deine Bäckerei. 👇 / Kennst du jemanden, der gerade eine Bäckerei eröffnet? Schick ihm das. / #bäckerei #neueröffnung #stempelkarte #stammkunden #croissant

## Aufnahme (eine Sitzung, etwa 40 Minuten)

- Alle 10 am Stück aufnehmen. Zwischendurch einmal Pulli oder Jacke wechseln, dann wirkt es wie an verschiedenen Tagen.
- Handy hochkant, Kamera auf Augenhöhe, eine Armlänge Abstand. Gesicht ins obere Drittel, darüber kommt der Text, unten die Untertitel.
- Licht von vorn (Fenster vor dir, nicht hinter dir). Ruhiger Raum; Kopfhörer mit Mikro sind in Ordnung.
- Kein „Hallo, ich bin …“. Das Video beginnt mit dem ersten Satz.
- Pro Skript: einmal lesen, Handy weglegen, frei sagen. Versprecher egal: kurz Pause, Satz neu anfangen, das wird rausgeschnitten.
- Danach die Clips in den Chat schicken. Schnitt, Text oben, Untertitel, Beschreibung, Einplanen über Zernio (Instagram, Facebook, TikTok) und die KARTE-Automatik je Beitrag übernimmt Claude.

## Reihenfolge und Takt

3 Videos pro Woche, jeweils 18:30 Uhr: zuerst 1, 4, 5, dann 2, 7, 6, dann 3, 8, 10, 9.
