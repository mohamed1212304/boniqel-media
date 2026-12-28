# OMR Reviews: BONIQEL-Profil

Stand 21.12.2026. Öffentlich: omr.com/de/reviews/product/boniqel. Verwaltung: manage.omr.com/reviews/74991
(der Inhaber ist dort angemeldet, kostenloses Paket). Ausgefüllt am 21.12.2026 mit Freigabe des Inhabers
(„ja alles prof.“). Profilvollständigkeit danach 73 %; der Rest (Profilbild/-video, LinkedIn/X, zweiter CTA,
Disclaimer-Link, Download-Bereich) gibt es nur in bezahlten Paketen.

## Texte

- Kurz-Intro DE (172/180): „Digitale Stempelkarte für Cafés, Friseure und kleine Läden. Kunden sammeln Stempel in
  Apple Wallet, Google Wallet oder im Browser, ohne App. Dein Team stempelt per QR-Code.“
- Kurz-Intro EN (174/180): „Digital stamp card for cafés, hair salons and small shops. Customers collect stamps in
  Apple Wallet, Google Wallet or the browser, no app needed. Your team stamps by QR code.“
- Produktbeschreibung DE, letzter Satz (Feld 500 Zeichen samt HTML): „Nach 14 Tagen Test kostet der Tarif 9,99 € pro
  Monat inklusive Umsatzsteuer, monatlich kündbar, oder 99,90 € im Jahr.“ Die EN-Beschreibung ist seit 21.12.
  englisch (vorher derselbe deutsche Text).
- Website DE https://boniqel.com („boniqel.com besuchen“), EN https://boniqel.com/en („Visit boniqel.com“).

## Allgemeine Features

Cloud: verfügbar · On-premise: nicht verfügbar · 24/7-Support: nicht verfügbar · Deutschsprachiger Support:
verfügbar · Serverstandort DE: nicht verfügbar · Serverstandort EU: verfügbar (Amsterdam) · Nur EU-Unternehmen
beteiligt: nicht verfügbar (u. a. Google LLC, Apple, Railway, Stripe) · EU-Standardvertrag: keine Angabe (die
Datenschutzerklärung belegt keine eigenen Standardvertragsklauseln). OMR will diese Angaben künftig selbst von
boniqel.com lesen.

## Preise

- Kostenlose Testversion: 14 Tage. Disclaimer DE: „Preise inkl. 19 % USt. für Unternehmen in Deutschland. Ein Abo
  gilt für einen Standort. Für Kunden kostenlos.“ (EN entsprechend, je höchstens 120 Zeichen.)
- Monatsabo: 9,99 € je Standort und Monat, neun Funktionszeilen aus `src/lib/home-i18n.ts` (pricing.items).
- Jahresabo: 99,90 € im Jahr, „2 Monate gratis: 99,90 € statt 12 × 9,99 €“, 12 Monate Laufzeit, verlängert sich um
  12 Monate, kündbar zum Ende der Laufzeit.

Ändert sich ein Preis oder die Testphase, hier und in OMR (Produktbeschreibung, Kurz-Intro nicht betroffen,
Preise, Bild 1) nachziehen.

## Bilder (Reiter „Medien“, Reihenfolge 1 bis 6)

`omr-01` … `omr-06`, je 1920 × 1080, gebaut mit `make_slides.py` aus den öffentlichen Hilfe-Screenshots
`boniqel/public/help/*-de.webp` (Beispieldaten „Café Beispiel“). In `customers-insights-de` ist der Kasten
„Händler werben Händler“ ausgeblendet. Nicht verwendet: `counter-code-de` und `counter-open-de` (zeigen noch
„Testphase · noch 7 Tage“). Neu bauen: `python3 -I make_slides.py <ausgabeordner>` (braucht cairocffi, Pillow,
Inter unter /usr/share/fonts/opentype/inter und das Repo boniqel unter /home/claude/boniqel).

## Video (Capterra, GetApp, Software Advice)

`video/produktvideo-ohne-ton.mp4`, 41,5 s, 1920 × 1080, ohne Ton: die sechs Bilder je 6 s mit 0,5 s Überblendung,
dann eine Endkarte 5 s („14 Tage kostenlos testen“, „Danach 9,99 € im Monat, monatlich kündbar.“, „Keine
Zahlungsdaten nötig.“, „boniqel.com“). Gebaut mit `python3 -I make_video.py` (braucht ffmpeg und die Bilder hier).
Inhaber 21.12.2026: jetzt ohne Stimme öffentlich auf YouTube, nach dem 27.12. (ElevenLabs-Zeichen wieder da)
gegen die Fassung mit Sprecherin Clara tauschen. Die drei Verzeichnisse verlangen mindestens ein Video, sonst
wird der Eintrag nicht veröffentlicht.

Quellen der Aussagen: `.agents/product-marketing.md`, `src/lib/pricing.ts`, `src/lib/home-i18n.ts` (boniqel, main),
`antworten/wissen.md` (Abschnitte 4, 5, 7), `ops/legal/legal-documents.v1.14.approved.json` (Datenschutz).

## Produktvideo mit Stimme (28.12.2026)

`make_video_clara.py` baut aus den sechs Bildern und der Clara-Aufnahme (`video/clara-take.mp3`, ein Take, eleven_v4) `video/produktvideo-clara.mp4` (16:9, 36,5 s, Bildwechsel auf den Satzanfängen, Endkarte 8,7 s, keine Kreise). Auf YouTube: https://www.youtube.com/watch?v=DRGhdsGevvg. Die stumme Fassung `produktvideo-ohne-ton.mp4` bleibt im Repo; ihr YouTube-Video ist „nicht gelistet“.
