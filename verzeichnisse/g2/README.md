# G2, Capterra, GetApp, Software Advice: BONIQEL-Einträge

Stand 21.12.2026. Alle vier Seiten gehören zu G2 und werden über my.g2.com/boniqel gepflegt (der Inhaber ist dort
angemeldet, kostenloser Tarif). Ausgefüllt am 21.12.2026 mit Freigabe des Inhabers („Ja Versuch überall
90%-100% vollständig zu machen“).

## Stand der Vollständigkeit

| Seite | Stand | Was fehlt |
| --- | --- | --- |
| Cross-Marketplaces | 3/3 | nichts |
| Capterra | 5/5 | nichts |
| GetApp | 6/6 | nichts |
| Software Advice | 3/3 | nichts |
| G2 | 4/7, Profil 40 % | CTA-Einstellungen (UTM, Knopf), Banner, Videos, Downloads, Demo, Integrationen nur im Tarif „Starter“; „Featured Companies“ nur mit Firmen aus der G2-Datenbank (siehe unten) |

## Firmenangaben (Seller Information)

HQ: Dortmund, Germany. Seller Description (vorher ein falscher, automatisch erzeugter „health and wellness“-Text):
„BONIQEL makes digital stamp cards for small local businesses such as cafés, hair salons, barbers and shops.
Customers get their card by scanning a QR code at the counter, without an app, and keep it in Apple Wallet,
Google Wallet or the browser. Merchants design their own card, stamp at the counter by QR code and see their
customer list with insights. BONIQEL is developed and supported in Dortmund, Germany.“
Gründungsjahr 2026 und Firmengröße 0-1 (Inhaber 21.12.2026). LinkedIn zeigt den Platzhalter www.linkedin.com,
im Formular nicht änderbar.

„Featured Companies“ („Wird genutzt von“): Der Inhaber hat am 21.12.2026 erlaubt, Asselner Barber Shop, Anstoß
Kiosk und Ivano Backwaren zu zeigen. G2 lässt dort aber nur Firmen aus der eigenen Datenbank auswählen (Suche
über products.json), und keiner der drei Läden ist dort verzeichnet. Deshalb nicht eingetragen.

## Texte je Seite

G2 verlangt je Seite eigene Texte. Alle stützen sich auf `.agents/product-marketing.md`, `src/lib/home-i18n.ts`,
`src/lib/trade-pages.ts` („ohne Kassensystem“) und die freigegebenen Bildtexte.

- G2-Beschreibung: letzter Satz jetzt „14-day free trial without payment details, then €9.99 per month, cancel
  monthly, or €99.90 per year.“ (vorher 7 Tage).
- Capterra (EN): eigene Langbeschreibung (863 Zeichen), Kurzbeschreibung „Digital stamp cards for cafés, salons
  and small shops. Customers keep the card in Apple Wallet, Google Wallet or the browser, no app.“, Zielgruppe
  „Owner-run cafés, bakeries, hair salons, barbers, nail and beauty studios and kiosks that want regular customers
  to come back, without paper cards and without an app.“ Gleicher Text in der Kategorie „Loyalty Management“.
- GetApp (EN): Tagline „Digital stamp card and loyalty software for small shops“, Kurzbeschreibung (288),
  Langbeschreibung in fünf Absätzen (1135), vier Vorteile („Benefits“).
- Software Advice (EN): eigene Langbeschreibung in drei Absätzen (912).
- Deutsch (Reiter „International Markets“, Sprache „German“ für DE/AT/CH): Capterra mit Lang-, Kurzbeschreibung
  und Zielgruppe; GetApp mit Tagline „Digitale Stempelkarte und Kundenbindung für kleine Läden“, Kurz- und
  Langbeschreibung, Vorteilen und Preisbeschreibung; Software Advice mit Langbeschreibung. Jede Seite hat einen
  eigenen Wortlaut.

Vorher standen auf Capterra, GetApp und Software Advice allgemeine, automatisch erzeugte Texte („software
platform … manage operations“, Tagline „Business software solution for organizations“). Die sind ersetzt.

## Bilder und Video

- Bildschirmfotos: je fünf englische Bilder `../omr/en/en-01` bis `en-05` (Capterra höchstens 5, GetApp und Software
  Advice ebenfalls 5; vorher nur ein Logo-Bild). Gebaut mit `python3 -I ../omr/make_slides_en.py <ordner>` aus den
  `*-en`-Hilfe-Screenshots, gleiches Layout wie die OMR-Bilder. `en-06` (Gutscheine, QR-Plakat) ist noch frei.
- Video seit 28.12.2026: https://www.youtube.com/watch?v=DRGhdsGevvg (Zernio-Post 6b3228924e768b0b806f6361), mit
  Sprecherin Clara (KI-Stimme, auf YouTube gekennzeichnet), 36,5 s, `../omr/video/produktvideo-clara.mp4`, gebaut mit
  `../omr/make_video_clara.py`. Vorher: https://www.youtube.com/watch?v=yqSWyf5rOrQ ohne Ton, seit 28.12.2026 „nicht
  gelistet“ (nicht gelöscht). Am 28.12.2026 bei Capterra, GetApp und Software Advice auf den neuen Link getauscht
  (my.g2.com → Listings → jeweils „Videos“, gespeichert und nach Neuladen geprüft).

## Funktionen, Zielgruppe, Preise

- Kategorie „Loyalty Management“. 20 Funktionen als „native“ markiert (Loyalty Engine, Rewards, Loyalty Cards, CRM,
  Loyalty Analytics, Localization, Rewards/Promotions Management, Customizable Templates, Transaction History,
  Customizable Branding, Loyalty Program, Customer History, Activity Dashboard, Performance Metrics,
  Multi-Campaign, Engagement Tracking, Customer Profiles, Customer Database, Customer Activity Tracking). Nichts
  zu Kassensystem, NFC, KI oder Kundenpost (Kundenpost ist je Laden freigeschaltet).
- Zielgruppe: Self-Employed, 1-10, 11-50 Mitarbeiter; 1 bis 10 Nutzer; Branchen Consumer Services, Cosmetics,
  Food & Beverages, Health/Wellness/Fitness, Restaurants, Retail; Länder Deutschland, Österreich, Schweiz, Türkei.
- Preise: Monatsplan 9,99 € und Jahresplan 99,90 €, Testphase 14 Tage (siehe Tarif-Texte in my.G2).
