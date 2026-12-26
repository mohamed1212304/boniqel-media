# Teil: Viral-Scan (samstags, im Morgenlauf)

Auftrag des Inhabers vom 26.12.2026: „Alles, was du für Social Media erstellst, soll viral gehen und mehr
Aufrufe bekommen; vorher analysieren und dich verbessern.“ Dieser Teil liefert dem Social-Wochenplan am
Sonntag die Vorbilder. Er liest nur; er schreibt niemandem, liked nichts, folgt niemandem.

1. Konten: stammvorteil (TikTok) und die übrigen Konten aus recherche/wettbewerber-videos-2026-12.md,
   höchstens 8. Dazu die eigenen Konten (TikTok, Instagram) über Zernio get_post_metrics, letzte 14 Tage.
2. Daten über den Apify-Connector (call-actor, get-actor-run, get-dataset-items), je Konto die letzten 12
   Videos: TikTok mit dem Actor clockworks/tiktok-scraper, Instagram mit apify/instagram-scraper. Ist ein
   Actor nicht verfügbar oder scheitert er: das Konto auslassen und im Bericht nennen. Nur öffentliche Zahlen
   und die erste Zeile (Hook) wörtlich; keine Kommentartexte, keine Namen von Privatpersonen.
3. Bewerten: Ausreißer-Faktor = Aufrufe / Median der 12 Videos desselben Kontos. Ab 3x Vorbild, unter 1,5x
   ignorieren. Kommentare je 1.000 Aufrufe zählen mit. Hook-Formel nach ig-reel/hooks.json benennen,
   falls verfügbar.
4. Ablage: recherche/swipe-<JJJJ>-KW<nn>.md mit den 5 stärksten Vorbildern (Faktor, Aufrufe, Kommentare je
   1.000, Länge, Branche, Hook wörtlich, Formel, Link) und drei Sätzen: welche Formeln und Branchen oben
   häufiger sind als unten, mit Anzahl; Stichprobengröße offen nennen. Dazu die eigenen drei besten und
   schwächsten Beiträge der letzten 14 Tage mit Aufrufen. commit + push auf main. Formel übernehmen, nie
   Video, Text oder Schnitt kopieren.
5. Bericht-Abschnitt „🔥 Viral-Scan“: eine Zeile mit dem stärksten Vorbild (Faktor, Hook, Branche) und eine
   mit dem stärksten eigenen Beitrag; Fehler als eine Zeile.
