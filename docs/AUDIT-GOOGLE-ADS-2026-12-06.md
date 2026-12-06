# Google-Ads-Audit biberna.de – 06.12.2026

Konto 483-667-3168. Daten aus der Google-Ads-Oberfläche, nur gelesen. **Im Konto wurde nichts geändert.**
Zeiträume: 30 T = 06.11.–05.12.2026, Vorperiode = 07.10.–05.11.2026, 7 T = 29.11.–05.12.2026.
Werte ohne „prognostizierte“ Conversions (Google rechnet mit Prognose 30 T: 82.737 € statt 79.505 €).

Achtung: In den 30 Tagen liegen der Secret Black Friday Sale (22.–30.11.) und der F&F-Sale. Die 7-Tage-Werte
nach dem Sale sind deshalb der bessere Maßstab für Dezember.

## 1. Executive Summary – die drei größten Hebel

1. **Markenkosten senken (≈ 2.500–3.000 €/Monat).** Brand kostet 2,8-mal so viel wie in der Vorperiode
   (6.039 € statt 2.139 €), der CPC stieg von 0,81 € auf 1,25 € (7 T: 1,43 €). Der Impressionsanteil liegt schon
   bei 94 %. Das Mehrgeld kauft also kaum Reichweite, nur teurere Klicks. Dazu laufen Markensuchen in beiden PMax
   (Biber: ≈ 35 % der Suchkosten der Top-100-Begriffe sind „biberna …“) und schönen dort den ROAS.
2. **Wachstum nur in PMax Biber.** Einzige Kampagne, die bei verdoppeltem Spend ihren ROAS hielt
   (3,32 → 3,21, 7 T 3,20), und sie ist budgetbegrenzt. Generic-Biber-Begriffe ohne Marke tragen dort ROAS ≈ 3,1.
   Alles andere liegt unter dem Ziel 3,0.
3. **Mess- und Konto-Hygiene vor dem Peak.** Identitätsbestätigung bis **12.12.** (sonst Anzeigenstopp),
   „PMAX ohne Shopping“ mit allen Asset-Gruppen durch Richtlinien eingeschränkt, Kontoziele mit Seitenaufruf,
   Engagement, YouTube-Folgeaufrufen und Anruf-Lead als primär (wirkt auf alle „Conversions maximieren“-Kampagnen).

## 2. Kampagnen-Tabelle

| Kampagne | Budget/Tag | Kosten 30 T | Wert 30 T | ROAS 30 T | ROAS Vorper. | ROAS 7 T | CPA | CPC | Urteil |
|---|---|---|---|---|---|---|---|---|---|
| PMax \| Biber \| DE | 380 € (begrenzt) | 8.630 € | 27.682 € | **3,21** | 3,32 | 3,20 | 27,47 € | 0,19 € | **Skalieren** (+20 %, nach Marken-Ausschluss) |
| Search \| Brand \| DE | 350 € | 6.039 € | 28.467 € | 4,71 | 5,81 | 3,40 | 20,37 € | 1,25 € | **Optimieren** (Kosten deckeln) |
| PMAX ohne Shopping | 150 € (begrenzt) | 4.278 € | 10.628 € | 2,48 | 1,51 | 2,56 | 39,52 € | 0,28 € | **Optimieren** (Richtlinie, Marke raus, Budget halten) |
| Shopping \| Rest \| DE | 300 € (begrenzt) | 3.923 € | 10.022 € | 2,55 | – (neu 14.11.) | 2,33 | 31,84 € | 0,98 € | **Optimieren** (Budget nicht erhöhen) |
| Search \| Generic \| DE | 30 € (begrenzt) | 924 € | 1.595 € | 1,73 | 1,42 | 2,66 | 48,55 € | 0,79 € | **Optimieren / umbauen** |
| Performance Max-1 | 100 € | 1.853 € | 1.111 € | 0,60 | 2,81 | – | 116,88 € | 0,10 € | Pausiert lassen |
| Shopping \| Made in Germany \| US | 12 € | 0 € | 0 € | – | – | – | – | – | Pausiert (Entscheidung offen) |
| **Konto** | 1.210 € | **25.646 €** | **79.505 €** | **3,10** | 3,25 | 2,89 | 29,24 € | 0,29 € | |

Konto 30 T zur Vorperiode: Kosten +84 %, Conversion-Wert +75 %, Conversions 535 → 877, CPA 26,11 → 29,24 €.
Ø-Ausgabe 855 €/Tag, letzte 7 Tage 1.041 €/Tag.

**Einordnung gegen Shopify:** Google zählt erfahrungsgemäß ≈ 2,2-mal so viel wie Shopify-UTM
(Bericht 10.11.). Google-ROAS 3,0 ≈ Shop-UTM-ROAS 1,4; Break-even liegt bei ≈ 1,8 auf Shop-Umsatz.
Das Ziel 3,0–4,0 auf Google-Basis ist also eine Untergrenze, kein Puffer.

**Ausreißer**
- Budget verbrannt: Performance Max-1 bis zur Pause (1.853 € für ROAS 0,60, Discover-lastig).
- Budgetbegrenzt: Biber, PMAX ohne Shopping, Shopping Rest, Generic. Nur bei Biber lohnt mehr Budget.
- Shopping Rest liegt 7 T bei 2,33 trotz tROAS 250 % – Google verfehlt das eigene Ziel; mehr Budget würde das verschlimmern.

## 3. PMax- & Shopping-Analyse

**Struktur:** Biber in eigener PMax (custom_label_0 = biber), Rest in Standard-Shopping, dazu eine feedlose PMax.
Trennung nach Produktlinie ja, nach Marge nein (Margen-Buckets fehlen, HK liegen in `herstellkosten.json`).

**Marken- vs. generischer Traffic (Suchbegriffe, Top 100, 30 T)**

| Kampagne | Marke Kosten / Wert | ohne Marke Kosten / Wert |
|---|---|---|
| PMax Biber | 868 € / 3.492 € (ROAS 4,0) | 1.640 € / 5.042 € (ROAS 3,1) |
| PMAX ohne Shopping | 104 € / 477 € (4,6) | 263 € / 632 € (2,4) |

Bei Biber kommen ≈ 41 % des Such-Werts aus Markenbegriffen („biberna bettwäsche“, „biberna flanell bettwäsche“,
„biberna“, „biberna spannbettlaken“). Diese Käufe hätte die Brand-Kampagne (94 % Impressionsanteil) ohnehin geholt.

Gute generische Begriffe in Biber: „biber bettwäsche“ (379 € → 1.266 €), „biber bettwäsche 135x200“,
„biberbettwäsche 135x200“, „bettwäsche biber 135x200“, „biber bettwäsche kinder“, „biber spannbettlaken“.
Ohne Kauf: „flanell bettwäsche“ (81 €), „winterbettwäsche“ (37 €), „feinbiber bettwäsche 155x220“ (31 €),
„biber spannbettlaken 90x200“ (22 €).

**Status-Hinweise:** PMax Biber „Keine Produkte für einige der Standorte“ (AT als Standort, Feedlabel nur DE);
PMAX ohne Shopping „Alle Asset-Gruppen sind durch Richtlinien eingeschränkt“.

**Asset-Qualität:** in diesem Audit nicht neu geprüft. Stand 21.10.: Lifestyle-Bilder und Titel
„Familienunternehmen seit 1932“, „Versandkostenfrei bestellen“ tragen; Hochformat bekommt kaum Impressionen.

## 4. Search-Kampagnen

**Brand:** Suchbegriffe sauber (nur Marke und Tippfehler wie „biberina“, „bibema“). Problem ist allein der Preis:
„Conversions maximieren“ mit 350 €/Tag lässt Google den CPC hochziehen. Verlust an Impressionsanteil durch Rang
4,8 %, durch Budget 3,6 %.

**Generic:** 71 % Impressionsanteil durch Rang verloren, „Nicht genug relevante Keywords“, 30 €/Tag reichen nicht
für Lernen. Die Begriffe sind fast alle Biber-Varianten („biber bettwäsche 135x200 warm“, „winterbettwäsche
feinbiber“, „biber spannbetttücher“) – also Konkurrenz zu PMax Biber im eigenen Konto.

**Negative Keywords (Vorschlag, kontoweite Ausschlussliste, auch für PMax):**
`erwin müller`, `dobnig`, `hamminkeln` (Werksverkauf wird nicht beworben), `dihatex`.
In PMax Biber zusätzlich prüfen: `flanell bettwäsche` (Flanell ist nicht im Biber-Label).
Markennamen nicht als Negative in Search Brand, sondern als **Marken-Ausschluss** in beiden PMax.

**Quality Score:** nicht geprüft (Brand-CTR 38,9 % spricht für hohe Relevanz).

## 5. Tracking & technische Hygiene

- **Kauf:** 1 primäre Aktion, aktiv, in 7/7 Kampagnen → keine Doppelzählung. Gut.
- **Primär in den Kontozielen, aber kein Kauf:** Anruf-Lead (Überprüfung erforderlich), Engagement (2 Aktionen,
  Überprüfung erforderlich), Seitenaufruf, Folgeaufrufe auf YouTube (Überprüfung erforderlich). „In den
  Einkaufswagen“ und „Bezahlvorgang starten“ sind falsch konfiguriert. Brand und Generic bieten auf
  „Conversions maximieren“ mit Kontostandard-Zielen → sollten auf **kampagnenspezifisches Ziel nur Kauf**.
- **Geo (Präsenz vs. Interesse), Geräte, Werbezeitplan:** in diesem Durchgang nicht geprüft.

## 6. Quick Wins (innerhalb 24 h, jeweils Klick des Nutzers)

1. **Identitätsbestätigung** des Werbetreibenden abschließen (Frist 12.12.).
2. **Brand deckeln:** Gebotsstrategie auf „Ziel-Impressionsanteil, oben auf der Seite, 90 %, max. CPC 0,90 €“
   oder Budget 350 → 200 €/Tag. Erwartung: CPC zurück Richtung 0,80 €, ≈ 80–100 €/Tag weniger bei kaum weniger Käufen.
3. **Marken-Ausschluss** (Markenliste biberna/Schmänk/Castell) in PMax Biber und PMAX ohne Shopping.
4. **Kampagnenziel nur Kauf** in Brand und Generic (Einstellungen → Zielvorhaben → kampagnenspezifisch).
5. **PMAX ohne Shopping:** Richtlinienhinweis der Asset-Gruppen öffnen und beheben (Texte/Bilder).
6. **Negative Keywords** aus Abschnitt 4 in die kontoweite Liste.
7. **PMax Biber:** AT als Standort entfernen (kein AT-Feed in der Kampagne) und nach Schritt 3 Budget 380 → 450 €
   (+20 %). Finanziert aus der Brand-Einsparung, Kontobudget bleibt gleich.
8. Shopping Rest DE bei 300 € halten; liegt der ROAS 7 T am 13.12. noch unter 2,5 → 200 €.

## 7. Strategische Empfehlungen

- **Rückbau nach Versandschluss 21.12.:** Budgets ab 20.12. auf das Januar-Niveau (700–800 €/Tag), Geschenkbox/
  Gutscheine bis 24.12. separat bewerten.
- **Steuern nach DB nach Werbung** (`export_profit.py`), nicht nach Google-ROAS. Shop-UTM-ROAS-Ampel ≥ 1,4.
- **Margen-Labels im Feed** (custom_label_2 hoch/mittel/niedrig aus `herstellkosten.json`), danach
  Shopping/PMax nach Marge getrennt mit unterschiedlichem tROAS; Zielbild POAS.
- **Generic Search umbauen:** entweder auflösen (Biber-Begriffe gehören in PMax Biber) oder auf Exact-Match
  Größen-Keywords mit manuellem CPC und eigenem Budget ≥ 60 €/Tag.
- **CSS-Wechsel** prüfen: biberna läuft als einziger Händler über „Google Shopping“-CSS, alle Wettbewerber
  über CSS-Partner (Klickpreisvorteil bis ≈ 20 %).
- **Händlerbewertungen** im Shopping sichtbar machen (Wettbewerber zeigen 4,7–4,8 Sterne).
- **Auslandsmärkte** (AT/CH/US/UK/CA) je Feedlabel in eigene, kleine Kampagnen; US-Shopping erst nach DE-Peak.
- **Eventtextilien (tec.tex):** keine Kampagne im Konto. Eigenes Konto bzw. Lead-Kampagne (B2B) statt Mischung
  mit Bettwäsche-Zielen.
- **Incrementality-Test** (Geo-Holdout) im Januar, wie geplant.

## 8. Umsetzung 06.12.2026 (Go des Nutzers für Quick Wins 2, 3, 6, 7)

| Nr. | Änderung | Stand |
|---|---|---|
| 2 | `Search \| Brand \| DE`: Gebote „Conversions maximieren“ → „Angestrebter Anteil an möglichen Impressionen“, oben auf der Suchergebnisseite, 90 %, max. CPC 0,90 €. Budget bleibt 350 €. | erledigt |
| 3 | Ausschlussliste `Brand Carve-Out` (8 Phrase-Begriffe: biberna, bibarna, biberner, bieberna, castell, schmaenk, schmank, schmänk) zusätzlich an `PMax \| Biber \| DE` und `PMAX ohne Shopping` gehängt (jetzt 3 Kampagnen inkl. pausierter PMax-1). | erledigt |
| 6 | Kontoweite auszuschließende Keywords (Kontoeinstellungen, gelten für Search, Shopping, PMax): "erwin müller", "erwin mueller", "dobnig", "hamminkeln", "dihatex" (Phrase). | erledigt |
| 7a | `PMax \| Biber \| DE`: Standort Österreich entfernt, nur noch Deutschland (Standortoption „Präsenz“ war schon gesetzt). | erledigt |
| 7b | Budget 380 → 450 €: **nicht umgesetzt.** Googles Budget-Simulation: 418 € = +666 € Conv.-Wert/Woche bei +266 € Kosten (Grenz-ROAS 2,5), 475 € = +1.568 € bei +665 € (Grenz-ROAS 2,4). Liegt unter dem Ziel 3,0 und ≈ Shop-UTM 1,1. Erst die Wirkung von 3 (Marke raus) eine Woche ansehen. | offen, Entscheidung Nutzer |

Prüfpunkt 13.12.: Brand-CPC und Impressionsanteil (Ziel CPC ≤ 0,90 €, IS ≥ 85 %), Brand-Kosten/Tag; PMax Biber ROAS ohne Markenbegriffe; danach über Budget 7b entscheiden.

### Nachtrag 06.12.2026: Budget und Flanell

- **7b Budget PMax Biber 450 €:** vom Nutzer gewollt. Beim Speichern verlangt Google „Identität bestätigen“ (Reauth), das kann nur der Nutzer. Stand: weiter 380 €.
- **Flanell in Shopping Rest DE (30 T):** Label `flanell` 249 Produkte, 1.964 € → 57 Conv. / 4.896 € (ROAS 2,49, CPC 1,14 €); Rest ohne Label 1.869 € → 4.989 € (2,67, CPC 0,85 €). Suchbegriff „flanell bettwäsche“ 129 Klicks / 138 € / 1 Conv.; Größen-Begriffe konvertieren. Stichprobe 100 von 362 Flanell-Varianten: 77 nicht berechtigt (50 nicht auf Lager, 27 ausgeschlossen – Biber-Flanell-Spannbettlaken mit Label `biber`).
- **Umgesetzt:** neue Ausschlussliste `PMax Biber - Flanell raus` ("flanell", Phrase) an `PMax | Biber | DE`. Folge: Suchen nach „biber flanell spannbettlaken“ laufen dort nicht mehr; die Laken fehlen zugleich in Shopping Rest (Label `biber`) → Label im Zusatzfeed auf `flanell` umstellen.

### Validierung Flanell-Kampagne (06.12.2026)

Shopify-Bestellungen nach UTM, 06.11.–05.12. (first visit; Kosten aus Google):

| Kampagne | Kosten | Shopify-Umsatz | Shop-ROAS | Bestellungen mit Flanell-Artikel |
|---|---|---|---|---|
| Brand | 6.039 € | 15.795 € | 2,62 | 94 von 162 |
| PMax Biber | 8.630 € | 13.042 € | 1,51 | 48 von 158 |
| PMAX ohne Shopping | 4.278 € | 5.498 € | 1,29 | 33 von 63 |
| Shopping Rest | 3.923 € | 4.377 € | 1,12 | 26 von 61 |
| Generic | 924 € | 1.780 € | 1,93 | 6 von 22 |

PMax Biber 7 T: 96 % der Kosten Google-Suche, 3 % Discover. Shopping Rest 7 T Top-100-Begriffe: Marke ≈ 18 % der Kosten.
Empfehlung: `PMax | Flanell | DE` als Kopie der Biber-PMax (Label flanell, Brand Carve-Out, Textanpassung/URL-Erweiterung aus,
nur DE/Präsenz), Flanell in Shopping Rest ausschließen, Budget 60 €/Tag aus Shopping Rest, Biber-Flanell-Spannbettlaken im
Zusatzfeed auf Label flanell. Abbruch nach 14 Tagen, wenn Shop-UTM-ROAS (utm_campaign=pmax-flanell) < 1,4 oder Discover > 20 %.

## Umsetzung „PMax | Flanell | DE“ (06.12.2026, abends)

Angelegt als Kopie von PMax Biber, **pausiert**. Kampagnen-ID 24601539803, Asset-Gruppe 6782052027 „Flanell“.

| Einstellung | Wert |
|---|---|
| Produkte | Eintragsgruppe `custom_label_0 = flanell` (249 Einträge), alles andere ausgeschlossen |
| Budget / Gebot | 60 €/Tag, Conversion-Wert maximieren (wie Biber) |
| Standort | Deutschland, Präsenz |
| Asset-Optimierung | Textanpassung aus, Erweiterung der finalen URL aus |
| URL-Suffix | `utm_source=google&utm_medium=cpc&utm_campaign=pmax-flanell` |
| Finale URL | /collections/flanell-bettwaesche |
| Ausschlusslisten | Brand Carve-Out ja; „PMax Biber - Flanell raus“ von der Kopie entfernt |
| Suchthemen | flanell bettwäsche, flanellbettwäsche, flanell bettwäsche 135x200 / 155x220, melange flanell bettwäsche, flanell bettwäsche hirsch, flanell spannbettlaken, flanell kissenbezug, warme bettwäsche, winterbettwäsche |
| Texte | 14 Überschriften, 5 lange, 5 Beschreibungen, alle auf Flanell; keine Herkunftsangabe (Tencel-Flanell ist nicht DE), kein „beidseitig angeraut“ |

**Noch offen, bevor die Kampagne startet:**
1. Bilder: Die 20 Bilder sind noch Biber-Motive aus der Kopie. Gegen Flanell-Bilder tauschen (Shopfotos Melange-Flanell, Hirsch, Uni).
2. Beim Einschalten gleichzeitig Flanell in Shopping Rest ausschließen (Produktgruppe `flanell` → Ausgeschlossen) und Shopping-Rest-Budget 300 → 240 €. Bewusst noch nicht gemacht, sonst läuft Flanell bis zum Start nirgends.
3. Zusatzfeed: Biber-Flanell-Spannbettlaken auf Label `flanell`.

**Nebenbefund:** Die Asset-Gruppe von PMax Biber enthält „beidseitig angeraut“ (1 langer Titel, 2 Beschreibungen). Laut Hausregel nur „angeraut“ verwenden.

### Nachtrag Bilder PMax Flanell (06.12.)
Die 20 Biber-Bilder sind entfernt. Neu sind 20 Flanell-Bilder per Website-Scan (Kollektion flanell-bettwaesche + Produktseite 0840500), darunter eine Raumszene als Querformat 1,91:1, beschnitten ohne KI-Erweiterung. Das Hochladen eigener Dateien per Skript lehnt Google Ads ab („Ein Fehler ist aufgetreten“). Weitere Querformate fehlen noch für die Bewertung „Sehr gut“. Die Kampagne ist weiterhin pausiert.

## Suchbegriff-Lücken (Keyword-Planer DE, Ø Suchen/Monat, Anteil an möglichen Impressionen)

| Begriff | Suchen/Monat | Unser Anteil | Ware im Shop | Einschätzung |
|---|---|---|---|---|
| bettwäsche 135x200 | 33.100 | 1 % | ja | größte Lücke, teuer (bis 1,57 €), eher über Shopping/Generic |
| bettwäsche 155x220 | 27.100 | 2 % | ja | dto. |
| spannbettlaken (+ Größen 180x200 9.900, 140x200 8.100, 200x200 6.600, 120x200 5.400) | 22.200 | <1–6 % | 13 Artikel | klare Lücke, H4-Shopping-Kampagne liegt fertig, unveröffentlicht |
| biber bettwäsche | 18.100 | 32 % | ja | gut abgedeckt, Saison-Peak (+513 %) |
| flanell bettwäsche | 12.100 | 12 % | ja | → PMax Flanell |
| kinderbettwäsche 135x200 / kinderbettwäsche | 9.900 / 8.100 | 5 % / 3 % | 10 Artikel | Lücke |
| weihnachtsbettwäsche | 8.100 | 7 % | 3 Artikel | saisonal bis 21.12. |
| mako satin bettwäsche | 5.400 | 2 % | 18 Mako / 47 Satin | Lücke, nicht Winterthema |
| winterbettwäsche | 4.400 | 12 % | ja (Biber/Flanell) | 1 von 8 Suchen; 7 Tage 475 Impr. über PMax Biber/Shopping Rest |
| frottee bettwäsche | 4.400 | 10 % | 2 Artikel | klein |
| jersey bettwäsche | 3.600 | 12 % | 9 Artikel | ok |
| feinbiber bettwäsche | 2.400 | 42 % | ja | gut |

Nicht empfohlen: leinen bettwäsche (0 Artikel), Wettbewerbernamen (jysk, ikea, bassetti, müller).

**Korrektur:** „bettlaken (0 Artikel)“ war falsch. Die Bettlaken heißen im Shop „Biber Betttuch“ (Kollektion `bettucher`, Produkttyp `Betttuch`, 0002820 und 0002710, 14 Varianten), die Titelsuche nach „Bettlaken“ hat sie nicht gefunden. bettlaken hat 18.100 Suchen/Monat bei <1 % Anteil; Größen: 180x200 5.400 (<1 %), 140x200 4.400 (4 %), 200x200 3.600 (2 %), 160x200 / 90x200 / 120x200 je 2.400 (3 / 4 / 8 %). Die Größen 90–200x200 sind fast immer Spannbettlaken-Suchen, unsere Betttücher gibt es nur in 150x250 und 220x270.

## Umsetzung Bettlaken, Spannbettlaken, Kinderbettwäsche (06.12.)

Drei Kopien von „PMax | Flanell | DE“ angelegt, alle **pausiert**. Asset-Optimierung, Standort DE/Präsenz, Brand-Carve-Out-Liste und Gebotsstrategie (Conversion-Wert maximieren) aus der Vorlage übernommen; „PMax Biber - Flanell raus“ hängt nur an PMax Biber.

| Kampagne | ID / Asset-Gruppe | Budget | Produkte | Finale URL | UTM |
|---|---|---|---|---|---|
| PMax \| Spannbettlaken \| DE | 24601615181 / 6781953574 | 40 €/Tag | Produkttyp `spannbetttuch` (602 Einträge) | /collections/spannbettlaken | pmax-spannbettlaken |
| PMax \| Bettlaken \| DE | 24607821082 / 6781961825 | 15 €/Tag | Produkttyp `betttuch` (14) | /collections/bettucher | pmax-bettlaken |
| PMax \| Kinderbettwäsche \| DE | 24601001690 / 6781962035 | 25 €/Tag | 54 Artikel-IDs der Kollektion `kinderbettwasche` (1 Variante „nicht berechtigt“) | /collections/kinderbettwasche | pmax-kinder |

Texte je 14 Überschriften, 5 lange Überschriften, 5 Textzeilen; Fakten aus Shopify geprüft (Rundumgummi, Größen 90x190 bis 200x220 und Kinder 60x120–70x140; Betttuch 100 % Baumwolle, Herkunft Deutschland bei beiden Artikeln; Kinder 100x135+40x60 und 135x200+80x80, Feinbiber/Flanell 100 % Baumwolle mit Reißverschluss). Herkunftsaussage nur in der Bettlaken-Kampagne. Bilder per Website-Scan der Kollektion bzw. Produktseite (Betttuch 2820, Melange-Flanell Kinder 840520), jeweils mit Querformat-Zuschnitt. Google meldet keine Richtlinienprobleme.

Suchthemen:
- Spannbettlaken: spannbettlaken, spannbettlaken 180x200 / 140x200 / 90x200, jersey spannbettlaken, spannbettlaken boxspringbett, spannbettlaken topper, biber spannbettlaken, frottee spannbettlaken, bettlaken 180x200
- Bettlaken: bettlaken, betttuch, bettlaken ohne gummi, biber bettlaken, bettlaken 150x250, bettlaken 220x270, haustuch, bettlaken baumwolle, warmes bettlaken winter
- Kinder: kinderbettwäsche, kinderbettwäsche 135x200 / 100x135, babybettwäsche, biber kinderbettwäsche, flanell kinderbettwäsche, kinderbettwäsche einhorn / jungen / mädchen, bettwäsche kinder winter

**Vor dem Start klären (Überschneidungen):**
1. Dieselben Produkte laufen heute auch in PMax Biber (Label `biber`: Feinbiber-Spannbettlaken, Biber-Betttücher, Feinbiber-Kinderbettwäsche), in Shopping Rest DE (alles ohne `biber`) und in PMax Flanell (Label `flanell`). Beim Start entweder die drei Bereiche in den alten Kampagnen ausschließen (Produkttyp `spannbetttuch`/`betttuch` bzw. die 54 IDs) oder bewusst doppelt laufen lassen.
2. H4 „Shopping | Laken & Schutz | DE“ ist verworfen (Nutzerentscheidung 06.12.); Spannbettlaken laufen über die PMax oben, Matratzenschutz über die eigene PMax unten.
3. Budget 80 €/Tag zusammen, umzuschichten statt obendrauf (Vorschlag: aus Shopping Rest DE 300 → 240 € beim Flanell-Start, weitere 80 € aus Shopping Rest, wenn Spannbettlaken/Betttuch/Kinder dort ausgeschlossen werden).

## Umsetzung „PMax | Matratzenschutz | DE“ (06.12.), H4 verworfen

Nutzerentscheidung: eigene PMax für Matratzenschutz, H4 „Shopping | Laken & Schutz | DE“ verwerfen. H4 war nur im Assistenten konfiguriert und existiert in Google Ads weder als Kampagne noch als Entwurf (einziger offener Entwurf: „PMax | Rest | DE (Feed only)“, nicht angefasst). Es war also nichts zu löschen.

| Kampagne | ID / Asset-Gruppe | Budget | Produkte | Finale URL | UTM |
|---|---|---|---|---|---|
| PMax \| Matratzenschutz \| DE | 24596735451 / 6781968578 („Matratzenschutz“) | 20 €/Tag | Produkttyp `auflage` (81 Einträge, Linie „Sleep & Protect“) | /collections/matratzenschutz | pmax-matratzenschutz |

**Status: PAUSIERT.** Kopie von PMax Spannbettlaken, also gleiche Gebotsstrategie, Standort und Brand-Carve-Out.

- **Texte:** 14 Überschriften, 5 lange Überschriften, 5 Textzeilen. Fakten aus Shopify: Molton 100 % Baumwolle bis 95 °C, wasserdichte Auflagen und Hüllen, Noppen-Schoner, Stecklaken, Topper-Auflage, Größen 70x140 bis 200x200. **Keine Herkunftsaussage**, weil „Made in Germany“ nur für einen Teil der Artikel gilt. Das wasserdichte Molton-Spannbetttuch ist Produkttyp `spannbetttuch` und läuft daher in PMax Spannbettlaken.
- **Bilder (7):** Die Bilder aus dem Website-Scan der Kollektion tragen fast alle den Anhänger „Made in Germany“. Sie wurden deshalb nicht genommen.
  - Der Shop hat für Matratzenschutz kein Querformat. Querformat 1200x628 und Quadrat 1200x1200 wurden aus der Raumszene der Molton-Auflage 0808315 (Bild 3) zugeschnitten. Der Hinweis „AI GENERATED“ des Originals bleibt im Bild.
  - Dazu kommen 5 Bilder ohne Herkunftsanhänger aus der Asset-Bibliothek.
  - Die Zuschnitte liegen dreifach in der Asset-Bibliothek (Upload-Fehler und Wiederholung), ungenutzte Kopien stören nicht.
- **Anzeigeneffektivität „Schlecht“:** Das liegt an zu wenigen Bildern und am fehlenden Video. Vor dem Start bessere Bilder ohne Herkunftsanhänger ergänzen (z. B. Higgsfield-Szene).
- **Suchthemen:** matratzenschutz, matratzenschoner, matratzenauflage, molton matratzenauflage, wasserdichte matratzenauflage, matratzenschutz 90x200 / 140x200 / 180x200, matratzenschutz topper, inkontinenzauflage, stecklaken, nässeschutz matratze.
- **Überschneidung vor dem Start:** Die `auflage`-Artikel laufen heute in Shopping Rest DE. Beim Start dort den Produkttyp `auflage` ausschließen oder bewusst doppelt laufen lassen.
