# PUCKWERK

Kaffee und Siebträger-Zubehör für Zuhause – und Nachschub für Cafés. *Guter Espresso beginnt an der Werkbank.*

## Inhalt
| Datei / Ordner | Was |
|---|---|
| `PUCKWERK-Shopify-Theme.zip` | Shopify-Theme 7.1 „Die Kaffeewerkbank“ (Espresso/Bernstein, fließende Verläufe auf dunklen Flächen), fertig zum Hochladen |
| `theme/` | Quellcode des Themes (Online Store 2.0) |
| `ci/vorschau-shop-startseite.png` | Vorschau der Startseite mit Beispielprodukten |
| `PUCKWERK-CI.zip` | CI-Handbuch (Version 2.0, Creme/Graphit/Kobaltblau) + alle Logo-Dateien zum Weitergeben – **historischer Stand**, siehe Hinweis unten |
| `ci/PUCKWERK-CI-Handbuch.html` | Corporate-Design-Handbuch Version 2.0 (Creme/Graphit/Kobaltblau). Kapitel 08 zeigt den Seitenaufbau von Theme 7.0 – nicht mehr die aktuelle Farbwelt des Themes. |
| `ci/PUCKWERK-CI-Handbuch-Amber.html` | Farbvariante Espresso/Bernstein, sonst gleicher Aufbau wie Version 2.0 – flache Flächenfarben, kein Verlauf. |
| `ci/PUCKWERK-CI-Handbuch-Glossy.html` | Wie Amber, aber Cover und dunkle Kapitel mit fließendem Verlauf und metallischem Logo-Akzent. **Das entspricht dem aktuellen Stand des Shopify-Themes (7.1)** – Farben und Fußzeilen-/Für-Cafés-Verlauf sind 1:1 von hier übernommen. |
| `ci/logos/` | Logos als SVG (Schrift in Pfade umgewandelt) und PNG. Aktuell (Theme 7.1): Espresso/Bernstein/Creme. Daneben aus Kompatibilität die Zwischenstände Graphit/Kobaltblau (Theme 7.0, Version-2.0-Handbuch) und ganz früh Kupfer/Off-White; `…-gravur-schwarz.svg` für Lasergravur. |
| `ci/tools/` | Skripte, die Logos und die drei Handbuch-Varianten erzeugen (`build_guide.py` = Version 2.0, `build_guide_amber.py` = Amber, `build_guide_glossy.py` = Glossy) |
| `werkbank/puckwerk-werkbank.html` | Eigenständiger, klickbarer Konzept-Entwurf von „Die Kaffeewerkbank“ (siehe eigener Abschnitt unten) – im Browser öffnen |
| `werkbank/build.py` | Skript, das den Entwurf erzeugt |

## Konzept-Entwurf „Die Kaffeewerkbank“ → jetzt im echten Theme umgesetzt
`werkbank/puckwerk-werkbank.html` war der ursprüngliche, eigenständige Redesign-Entwurf für das erweiterte Geschäftsmodell – Kaffee zusätzlich zum Zubehör, plus B2B-Nachschub für Cafés (Pilot Regensburg und Umgebung) – mit eigenem Farb- und Formsystem (Creme, Graphit, Kobaltblau; kantige Karten statt runder Formen). **Seit Theme 7.0 ist genau diese Richtung die echte PUCKWERK-CI und das echte Shopify-Theme** (siehe „Version 7.0" unten) – die Datei bleibt als schneller, interaktiver Klick-Dummy erhalten, ist aber keine separate Designsprache mehr, sondern der Entwurf, aus dem Theme und CI jetzt gebaut sind.

- Eine HTML-Datei verhält sich wie eine 6-seitige Website (Start, Zubehör, Kaffee, zwei Produktseiten, Für Cafés) mit Routing per `#/pfad`.
- Filter (Durchmesser/Kategorie bzw. Zubereitungsart/Röstgrad), Variantenwahl, Galerie, Warenkorb und das Café-Formular sind im Browser wirklich bedienbar; Warenkorb und Formular sind als simuliert gekennzeichnet und senden nichts – im echten Theme (unten) sind Warenkorb und das Café-Formular dagegen echte Shopify-Funktionen.
- Fotos sind Platzhalter mit Bildunterschrift (kein erfundenes Bildmaterial). Produktdaten (Kaffee-Sortiment, Maße, Kompatibilität) sind Beispieldaten, im Text als solche markiert – vor Veröffentlichung mit echten Angaben abgleichen, ebenso die Gründungsgeschichte auf der Startseite.
- Neu erzeugen: `python3 werkbank/build.py` (liest Schriften/Logo direkt aus `theme/`).

## Theme einrichten
1. Shopify-Admin → **Onlineshop → Themes → Theme hinzufügen → ZIP-Datei hochladen** → `PUCKWERK-Shopify-Theme.zip`
2. **Navigation** (Onlineshop → Navigation): Hauptmenü `main-menu` mit *Kaffee, Zubehör, Für Cafés*; Footer-Menü `footer` mit *Versand & Rückgabe, Kontakt, Impressum, Datenschutz, AGB*.
3. **Kollektion „Kaffee“**: eine Kollektion (z. B. Handle `kaffee`) für Kaffeeprodukte anlegen und im Theme-Editor als Vorlage **„kaffee"** zuweisen (Kollektion → Theme-Vorlage) – sie bekommt dann die Filter „Zubereitungsart"/„Röstgrad" statt „Durchmesser"/„Kategorie".
4. **Seite „Für Cafés“**: Seite mit dem Handle `fuer-cafes` anlegen und als Vorlage `page.fuer-cafes` wählen. Das Formular „Bedarf anfragen“ nutzt Shopifys normales Kontaktformular – die Anfragen kommen an die in **Einstellungen → Benachrichtigungen** hinterlegte Shop-E-Mail-Adresse.
5. **Seite „Über uns“** mit dem Handle `ueber-uns` anlegen und als Vorlage `page.ueber-uns` wählen.
6. **Filter-Tags:** Produkte mit Präfix-Tags versehen, damit die Filter in Zubehör- bzw. Kaffee-Kollektionen etwas zum Anzeigen haben – z. B. `durchmesser-585-mm`, `kategorie-tamper` (Zubehör) oder `zubereitung-espresso`, `roestgrad-mittel` (Kaffee). Eine Filter-Gruppe erscheint nur, wenn passende Tags vorkommen; eigene Gruppen lassen sich im Theme-Editor über die Kollektions-Blöcke „Filter-Gruppe“ hinzufügen.
7. Im Theme-Editor: Kollektionen für die Kategorie-Kacheln auswählen, Produktfotos hinterlegen. Ohne eigenes Foto zeigt die Kategorie-Kachel automatisch Shopifys neutrales Platzhalter-Symbol.
8. **Beispieltexte prüfen:** Versandgrenze (49 €), Rückgabefrist usw. sind Platzhalter – an die echten Shop-Bedingungen anpassen. Alle Liefer-/Lagerangaben sind bewusst unkonkret gehalten, bis echte Zusagen vorliegen.
9. Optional: Das **Werkwissen-Blog** ist weiterhin im Theme vorbereitet (Standard-Blog-Vorlage), steht aber nicht mehr in der Hauptnavigation – bei Bedarf einen Blog mit Handle `werkwissen` anlegen und selbst verlinken.

## Version 7.1 (Farbwechsel: Bernstein statt Kobaltblau, fließende Verläufe)
- **Akzentfarbe gewechselt:** Kobaltblau weicht Bernstein (`#A8581C`), Graphit weicht einem wärmeren Espresso-Braun (`#2B1D16`), das Nebentext-Grau ist jetzt warm statt kühl (`#776A5E`) – kein Blau mehr irgendwo im Theme. Entspricht der Palette aus dem CI-Handbuch „Amber“.
- **Fußzeile und „Für Cafés“-Hero** haben jetzt einen fließenden, mehrschichtigen Verlauf statt einer flachen dunklen Fläche – dezent in der Fußzeile, kräftiger im Für-Cafés-Hero.
- **Überschrift im Für-Cafés-Hero** mit metallischem Verlauf (Creme → Bernstein → Espresso) und Tiefenschatten statt einfarbigem Text – angelehnt an das CI-Handbuch „Glossy“.
- Reine Farb-/Oberflächen-Auffrischung – Struktur, Navigation, Sortiment, Filter und Für-Cafés-Formular aus Version 7.0 bleiben unverändert.

## Version 7.0 „Die Kaffeewerkbank“ (komplette Umstellung: Farben, Formen, Sortiment)
- **Neues Farb- und Formsystem:** Espresso/Crema/Kupfer weicht Creme/Graphit/Kobaltblau; runde Pillen-Buttons und Kreis-Kacheln weichen eckigen Karten (Radius 3 px). Einzige bewusste Ausnahme bleibt das runde Bildzeichen (der „Puck“) selbst.
- **Sortiment erweitert um Kaffee:** neue Navigation *Kaffee · Zubehör · Für Cafés*. Die Kollektions-Vorlage `collection.kaffee` bringt eigene Filter (Zubereitungsart, Röstgrad) statt der Zubehör-Filter (Durchmesser, Kategorie).
- **Echte, JavaScript-freie Mehrfach-Filter:** Filter-Gruppen sind frei konfigurierbare Tag-Präfixe (Theme-Editor-Blöcke), die Umschaltung läuft über Shopifys native Mehrfach-Tag-URLs (`/kollektion/tag-a+tag-b`) – funktioniert ganz ohne JavaScript, mehrere Haken gleichzeitig möglich. Auf dem Handy liegt die Filterliste in einer Bottom-Sheet-Schublade.
- **Neue Seite „Für Cafés“:** B2B-Einstieg für das Regensburg-Pilotprojekt – drei Gesprächsthemen, ein Drei-Schritte-Ablauf und ein echtes Kontaktformular (Café, Ort, E-Mail, aktueller Bedarf) über Shopifys Kontaktformular-Mechanismus. Keine erfundenen Lieferzeiten, Lagerbestände oder Service-Zusagen.
- **Startseite neu aufgebaut:** kompakte Headline mit zwei Zielen (Shop / Für Cafés), fünf Kategorie-Kacheln (inkl. Kaffee), ein Für-Cafés-Teaser und die Gründungsgeschichte – statt Produktraster, Vorteile-Zeile und Newsletter-Block am Ende.
- **Ring-Motiv und Scroll-Reveal komplett entfernt:** Die Bewegung beschränkt sich auf zwei Stellen im ganzen Shop – das Aufklappen der Filter-Schublade und den Bildwechsel auf der Produktseite. Kein Lade-Intro, kein Scroll-Loop mehr.
- **CI-Handbuch synchronisiert** (Version 2.0): alle Kapitel – Farben, Logo-Farbvarianten, Gestaltungselemente, Bildstil-Bildunterschriften, Verpackungs-/Social-Media-Texte, Shop-Startseiten-Mockup – auf die neue Palette und Formsprache umgestellt.
- Bewusst unverändert gelassen: die Produktseiten-Galerie (bestehendes Mehrbild-Raster) und die Werkwissen-Blog-Infrastruktur (nicht mehr in der Hauptnavigation, aber weiter nutzbar, siehe „Theme einrichten").

## Version 6.0 (schlicht & einzigartig: große Typografie, ein Signatur-Moment)
- **Typografie statt Foto als Hauptdarsteller:** Die Hero-Überschrift ist jetzt sehr groß (Space Grotesk Bold) – „einzigartig“ durch Mut zur Größe, nicht durch Spielerei. Kein Bild nötig.
- **Ein Signatur-Moment beim Laden:** Das Ring-Motiv zeichnet sich einmal selbst, Dachzeile, Überschrift und Text heben sich leicht an. Läuft nur einmal pro Seitenaufruf, kein Loop.
- **Scrollen mit derselben Bewegungssprache:** Pro Abschnitt (Produkte, Kategorien, Newsletter) zieht sich einmal eine Kupferlinie auf, Dachzeile und Überschrift heben sich leicht an.
- **Vollständig robust:** Bei „Bewegung reduzieren“ (Betriebssystem-Einstellung) und ganz ohne JavaScript erscheint alles sofort, ohne Animation – beides getestet.
- Farben, Logo, Schrift und die Theme-5.0-Regeln (runde Kategorie-Bilder mit Kupferring, Pillen-Buttons) bleiben unverändert.
- Hinweis: Ein automatischer Screenshot/PDF-Export, der die Seite nicht scrollt, zeigt untere Abschnitte eventuell erst nach dem Scrollen (so entsteht z. B. `ci/vorschau-shop-startseite.png`) – echte Besucher sehen beim normalen Scrollen alles wie vorgesehen.

## Version 5.0 (näher am vollen CI: Kreise, Kupferlinien, Pillen-Buttons)
- **Kategorie-Bilder jetzt rund** mit 1 px Kupferring, genau wie im CI-Handbuch beschrieben („Bildausschnitte rund, Ringe als Hintergrundmotiv“). Ohne eigenes Bild erscheint weiterhin nur Shopifys neutrales Platzhalter-Symbol, jetzt im Kreis statt im Quadrat.
- **Buttons in Pillenform, Space Grotesk Bold** – wie bisher schon auf Verpackung, Gravur und Social Media, jetzt auch im Shop.
- **Dachzeilen in Kupfer mit Linie**: das „KICKER —“-Muster aus dem Handbuch zieht sich jetzt durch alle Abschnitte der Startseite.
- **Dezentes Ring-Motiv im Hero**: feine, sehr blasse konzentrische Kreise als Hintergrund hinter Überschrift und Text – rein abstrakt, kein Foto, keine Animation.
- Eckenradius von Karten, Bildern und Eingabefeldern großzügiger (Standard jetzt 16 statt 6 px).
- Unverändert aus Theme 4.0: keine gezeichneten/erfundenen Fotos, Produkte direkt nach dem Hero, keine Scroll-Animationen, volle Funktion ohne JavaScript und bei „Bewegung reduzieren“.

## Version 4.0 (komplettes Makeover: schlicht & produktorientiert)
- **Kein gezeichnetes Foto mehr:** die bisherigen CSS-Kaffeeflecken/Holz-Verläufe und erfundenen Produktnamen sind raus. Fehlt ein Bild, erscheint entweder gar keins (Hero, Bild-mit-Text) oder Shopifys eigenes neutrales Platzhalter-Symbol (Kategorien, Produktkarten) – nie eine Fantasie-Grafik.
- **Schlicht statt spektakulär:** keine Scroll-Animationen, kein Parallax, kein Karten-Stapel-Layout. Normale, gut lesbare Seite: Kopf- und Fußzeile dunkel mit weißem Logo, der Inhalt hell.
- **Produkte zuerst:** Auf der Startseite kommt das Produktraster direkt nach dem Hero, nicht erst nach mehreren Erzähl-Abschnitten.
- Ruhige, konventionelle Bausteine: Hero (Text, optional ein Bild), Produktraster, Kategorie-Raster, Vorteile-Zeile, Newsletter.
- Bewegung nur da, wo sie etwas erklärt: Menü gleitet ein, Karte hat einen dezenten Hover. Bei „Bewegung reduzieren“ und ganz ohne JavaScript ist die Seite identisch nutzbar.

## Was das Theme aus der CI umsetzt
- Die fünf CI-Farben (Espresso, Weiß, Bernstein, Nebentext-Grau, Creme); Espresso übernimmt Kopf- und Fußzeile-Kontrast
- Dunkle Flächen (Fußzeile, Für-Cafés-Hero) mit fließendem Verlauf statt Flächenfarbe, wie im CI-Handbuch „Glossy“
- Space Grotesk / Inter, **lokal im Theme** (keine Verbindung zu Google-Servern)
- Eckige Karten und Flächen (Radius 3 px) statt Pillen/Kreisen – einzige Ausnahme: das runde Bildzeichen
- Zurückhaltende Größen (Lesbarkeit und Produktraster vor großer Geste); Labels in Space Grotesk Versal
- Logo als Vektor: Espresso in der hellen Kopfzeile, Creme in der dunklen Fußzeile; Favicon aus dem Bildzeichen
- Tonalität: Du-Ansprache, kurze Texte, Fehlermeldungen im CI-Ton, keine unbelegten Liefer-/Service-Versprechen

## Geprüft
- Shopify Theme Check: 0 Probleme
- Shopifys eigener Liquid-Parser (Ruby-Gem, strikter Modus): alle 45 Liquid-Dateien fehlerfrei
- 19 Browser-Tests (Playwright): Kopfzeile, Menü, Suche, Ankündigungsleiste, Varianten, Beschreibungs-Accordion, Filter-Schublade (inkl. echtem Filter-Link), „Bewegung reduzieren“, ohne JavaScript – alle bestanden, keine Fehlermeldungen
- Nicht in einem echten Shopify-Shop getestet

## Neu erzeugen
```
python3 ci/tools/build_logos.py SpaceGrotesk-Bold.ttf ci/logos
python3 ci/tools/build_guide.py ci/logos ci/PUCKWERK-CI-Handbuch.html
cd theme && zip -rX ../PUCKWERK-Shopify-Theme.zip layout config templates sections snippets assets locales
cd ci && zip -rX ../PUCKWERK-CI.zip PUCKWERK-CI-Handbuch.html logos vorschau-shop-startseite.png
```
