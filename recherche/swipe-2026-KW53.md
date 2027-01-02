# Swipe-Datei 2026-KW53 (Viral-Scan vom 02.01.2027)

Quelle: Apify, Actor clockworks/tiktok-scraper, Lauf tPXAFtBCioESW1VC3 vom 02.01.2027, je Konto die letzten bis zu 12 Videos
(ohne angeheftete). Konten aus `recherche/wettbewerber-videos-2026-12.md`: stammvorteil, koroot.io, barndaksa, btaqa0,
salons.rekaz, almo3lin (6 Konten; die Datei nennt keine weiteren und keine Instagram-Konten, daher kein Lauf mit
apify/instagram-scraper). Stichprobe: 64 Videos, koroot.io lieferte nur 4. Eigene Zahlen: Zernio get_post_metrics,
19.12.2026–01.01.2027. Nur öffentliche Zahlen und die erste Zeile; keine Kommentartexte, keine Privatpersonen.

Ausreißer-Faktor = Aufrufe / Median der Videos desselben Kontos (Mediane: stammvorteil 706, salons.rekaz 2.019,
koroot.io 51.909, btaqa0 234, almo3lin 18.500, barndaksa 513). Ab 3x Vorbild (8 Videos), unter 1,5x ignoriert (48 Videos).
Hook-Formeln nach `ig-reel/hooks.json`.

## Die 5 stärksten Vorbilder

| Faktor | Aufrufe | Kommentare je 1.000 | Länge | Branche | Hook (wörtlich) | Formel | Link |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 46,7x | 94.300 | 0,8 | 47 s | Salon (Beratung) | „اشتراكات الصالونات شي كثيررررر منكم مفوته“ (Salon-Abos: viele von euch verpassen das) | #14 The Callout | https://www.tiktok.com/@salons.rekaz/video/7723561913614945556 |
| 32,5x | 65.700 | 0,5 | 54 s | Salon (Beratung) | „يارا النمله وصالون تريت … وش الرابط بينهم؟“ (drei bekannte Namen mit Salon: was verbindet sie?) | #25 Someone Else's Result | https://www.tiktok.com/@salons.rekaz/video/7722160151297346837 |
| 9,2x | 6.508 | 0,0 | 45 s | Barber | „Er war einmal da. Er fand seinen Schnitt super. Und du siehst ihn nie wieder.“ (nach „Kommentiere KARTE 👇 …“) | #21 Mid-Sentence Start | https://www.tiktok.com/@stammvorteil/video/7723934535573916967 |
| 6,7x | 1.576 | 5,1 | 48 s | Barber | „هالحلاق يدفع للإعلانات، واللي جنبه ياخذ عملاءه برسالة وحدة.“ (Der Barber zahlt für Werbung, der Nachbar holt seine Kunden mit einer Nachricht) | #25 Someone Else's Result | https://www.tiktok.com/@btaqa0/video/7715895515333905686 |
| 6,7x | 4.706 | 3,2 | 49 s | Barber | „Einen Schnitt für 8 € gibt’s an jeder Ecke. Einen Barber, der an dich denkt, nicht“ (nach „Kommentiere KARTE 👇 …“) | #22 Contrarian Flip | https://www.tiktok.com/@stammvorteil/video/7725139204342172961 |

Weitere Vorbilder ab 3x: almo3lin Gastro 6,2x (#24 The Reveal, Süßwaren aus der eigenen Küche), koroot.io Café 4,9x (#10,
„Handy leuchtet am Café auf? Schreib ‚Karten‘“), salons.rekaz Salon 4,2x („Wie entstehen Salon-Angebote?“, #16).
barndaksa Café 3,0x („1.000 Becher diesen Monat, der Inhaber kennt 30“) liegt knapp darunter.

## Was oben anders ist (Stichprobe 8 oben gegen 48 unten, 6 Konten, klein)

1. Barber stellt oben 3 von 8 (alle drei neu seit dem letzten Scan), Salon 3, Gastro/Café 2; Beauty-Studios (Wimpern, Nägel) sind diese Woche oben gar nicht dabei.
2. Zwei Formeln tragen 3 der 8 Vorbilder: Personen-Geschichte (#25, 2x) und eine direkte Ansprache einer Gruppe (#14, 1x, der mit Abstand stärkste); reine Verlust-Szenen ohne Wendung stehen bei stammvorteil weiter unten (z. B. „Und dann liegt sie nebenan“ 2,0x).
3. Die Rechen-Hooks von barndaksa („400 Köpfe, kennt 15“) liegen diese Woche nur bei 1,7–3,0x; die Länge unterscheidet sich kaum (oben 45–54 s, unten meist 40–50 s).

## Eigene Beiträge, letzte 14 Tage (Aufrufe)

Beste drei:
1. Instagram-Reel (AR) „ليش بعض الزبائن يرجعوا أسرع من غيرهم؟“ (29.12.): 610 Aufrufe, 0 Kommentare
2. TikTok-Karussell „Kommt deine Stammkundin zum Auffüllen wieder …“ (21.12.): 260 Aufrufe
3. TikTok-Karussell „Eine Maniküre kostet bei dir zum Beispiel 35 € …“ (28.12.): 258 Aufrufe

Schwächste drei:
1. Instagram-Karussell „Volle Theke, lange Schlange …“ (25.12.): 15 Aufrufe
2. Instagram-Karussell „Kommt deine Stammkundin zum Auffüllen wieder …“ (21.12.): 17 Aufrufe
3. Instagram-Karussell „Deine Stempelkarte vom Friseur liegt schon wieder in der anderen Jacke?“ (23.12.): 17 Aufrufe

Formel übernehmen, nie Video, Text oder Schnitt kopieren.
