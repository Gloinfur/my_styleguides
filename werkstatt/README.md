# Werkstatt

Das Design System für Tools, Dashboards und interne Apps. Dunkel zuerst, Lila zum Handeln, Bernstein zum Hinsehen.

- **Live-Referenz mit Vorschau:** https://claude.ai/artifact/SRT3jbxFbYq8Bnhtuga5JT
- **Quelle der Wahrheit für Code:** `tokens.json` in diesem Ordner
- **Versionen:** Tags `werkstatt-vX.Y.Z` (die erste Version trägt noch den Tag `v1.0.0`)

## Inhalt

| Pfad | Was |
| --- | --- |
| `tokens.json` | Alle Tokens: Farben (dunkel/hell), Typografie, Abstände, Radien, Schatten, z-Index |
| `css/tokens.css` | Generiert aus `tokens.json`: CSS-Variablen plus `.ws-text-*`-Klassen |
| `css/components.css` | Komponenten-Klassen mit Präfix `ws-` |
| `css/werkstatt.css` | Einstieg: Schriften, Tokens, Komponenten und Basis-Styles |
| `scripts/build_tokens.py` | Baut `css/tokens.css` neu (nur Python 3, keine Abhängigkeiten) |
| `examples/dashboard.html` | Beispiel-Dashboard mit den Komponenten aus v1.0 und Theme-Umschalter |
| `examples/app.html` | Beispiel-App fürs Handy mit den Bausteinen aus v1.1 (Navigation, Liste, Abhak-Feld, Agenda, Tabs, Leerzustand), Theme- und Dichte-Umschalter |
| `docs/components/` | Richtlinien je Komponente |

## Einbinden

Das Repo `my_styleguides` als Submodul ins Projekt holen und auf einen Werkstatt-Tag festlegen:

```bash
git submodule add git@github.com:Gloinfur/my_styleguides.git vendor/styleguides
git -C vendor/styleguides checkout werkstatt-v1.1.0
```

```html
<html lang="de" data-theme="dark">
<head>
  <link rel="stylesheet" href="vendor/styleguides/werkstatt/css/werkstatt.css">
</head>
```

Theme wechseln: `document.documentElement.dataset.theme = "light"`.

Für Apps mit Touch-Bedienung zusätzlich `data-density="auto"` auf `<html>` setzen (siehe Abschnitt „Dichte“).

## Tokens ändern

1. `tokens.json` bearbeiten. Farben immer für `dark` **und** `light` angeben und Kontraste prüfen (Text ≥4.5:1, Bedienelement-Ränder ≥3:1).
2. `python3 werkstatt/scripts/build_tokens.py`
3. `werkstatt/examples/dashboard.html` in beiden Themes ansehen.
4. Eintrag in `werkstatt/CHANGELOG.md`, committen, taggen (`werkstatt-v1.1.0`). Umbenannte oder entfernte Tokens bedeuten eine neue Major-Version.

Die Live-Referenz in Claude und dieser Ordner sollen gleich bleiben. Änderungen also an einer Stelle machen und Claude bitten, die andere nachzuziehen.

---

## Prinzipien

1. **Dichte vor Deko.** Dashboards werden gelesen, nicht bestaunt. Lieber eine Zeile mehr Daten als ein großzügiger Rand. Abstände kommen aus dem 4px-Raster (`space-*`). Auf Touch-Geräten geht die Trefferfläche vor: Bedienelemente haben dort mindestens 44px (Dichte „komfortabel“).
2. **Status ist eindeutig.** Ein Zustand wird immer dreifach kodiert: Farbe, Icon und Text. „Warnung“ ist nie nur gelb.
3. **Zwei Farben, zwei Aufgaben.** `accent` (Lila) gehört der Interaktion: Primär-Aktion, Fokus, Auswahl, aktive Navigation, Fortschritt. `highlight` (Bernstein) lenkt Aufmerksamkeit ohne Statusbedeutung: „Neu“, angepinnt, Schwellenwerte, Vergleichsreihe. Keine der beiden ist Statusfarbe oder Flächenfüller. Bernstein ist selten: höchstens eine Stelle pro Karte.
4. **Zahlen in Mono.** Kennzahlen, IDs, Hashes, Hostnamen und Befehle stehen in `mono`. Zahlen springen dann nicht, und Technisches sieht technisch aus.
5. **Flächen statt Schatten.** Tiefe entsteht durch die Stufen `surface-0` bis `surface-3` und die Haarlinie `border`. Schatten gibt es nur für schwebende Ebenen (`shadow-popover`).

## Themes

Dunkel (`dark`) ist der Standard, Hell (`light`) ist eine gleichwertige Alternative. Umschalten geht über ein Attribut auf `<html>`:

```html
<html data-theme="dark">   <!-- Standard -->
<html data-theme="light">
```

Alle Tokens sind CSS-Variablen mit gleichem Namen (`var(--surface-1)`, `var(--ink)`, `var(--space-4)`). Schreib nie Hex-Werte in Komponenten, sonst bricht das andere Theme.

## Farbe

| Rolle | Tokens | Regel |
| --- | --- | --- |
| Flächen | `surface-0` Seite → `surface-1` Karte → `surface-2` Hover/eingelassen → `surface-3` schwebend | Jede Ebene sitzt eine Stufe über ihrem Untergrund. |
| Linien | `border` dekorativ, `border-strong` für Bedienelemente | Inputs und sekundäre Buttons brauchen `border-strong` (≥3:1). |
| Text | `ink` primär, `ink-muted` sekundär, `ink-subtle` Metadaten | Alle drei erreichen ≥4.5:1 auf jeder Fläche, in beiden Themes. |
| Akzent (Lila) | `accent`, `accent-hover`, `on-accent`, `accent-text`, `accent-bg`, `focus-ring` | Text auf `accent` immer in `on-accent`. Links in `accent-text`. |
| Highlight (Bernstein) | `highlight`, `highlight-hover`, `on-highlight`, `highlight-text`, `highlight-bg` | Nur für Aufmerksamkeit ohne Status. Nie auf Buttons, nie für Links. |
| Status | `success`, `warning`, `danger`, `info`, jeweils mit `-bg` | Text in der Statusfarbe auf ihrem `-bg`. Nie ohne Icon und Label. |
| Diagramme | `chart-1` (Lila) … `chart-5`, `chart-grid` | Reihenfolge einhalten: Hauptmetrik Lila, Vergleich bzw. Schwelle Bernstein. Mehr als fünf Reihen: zusammenfassen. |

**Lila und Bernstein im Zusammenspiel:**

- ✓ Primär-Button Lila, daneben ein Badge „Neu“ in `highlight-bg`/`highlight-text`
- ✓ Auslastungsbalken in Lila, die Grenzwert-Markierung darauf in Bernstein
- ✓ Diagramm: aktuelle Woche in Lila, Vorwoche in Bernstein
- ✗ Bernstein-Button oder Bernstein-Link, denn dann konkurriert er mit der Interaktion
- ✗ Bernstein als „Achtung“, dafür gibt es `warning`

**Warnung oder Highlight?** `warning` ist gelber und heller als der Bernstein-`highlight`. Weil die beiden verwandt sind, trägt Warnung immer ein Dreieck-Icon und das Wort „Warnung“ oder einen Zustand wie „degradiert“. Highlight trägt nie ein Warn-Icon.

## Typografie

- **Sans:** IBM Plex Sans für UI und Fließtext. **Mono:** IBM Plex Mono für Zahlen, Code und Logs. Beide sind frei über Google Fonts verfügbar:
  ```html
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
  ```
- Basisgröße ist 14px (`body`), in Tabellen 13px (`body-sm`).
- Gewichte: 400 normal, 500 für Labels und Mono-Werte, 600 für Überschriften. Kein 700.
- **Satzschreibung überall:** „Neuen Knoten hinzufügen“, nicht „Neuen Knoten Hinzufügen“. Keine Versalien-Labels.
- Kennzahlen setzen `font-variant-numeric: tabular-nums`.

## Abstände und Raster

Das 4px-Raster gilt überall: `space-1` (4) · `space-2` (8) · `space-3` (12) · `space-4` (16) · `space-6` (24) · `space-8` (32) · `space-12` (48).

- Innerhalb einer Komponente: 4–12px
- Karteninnenabstand: `space-4`
- Abstand zwischen Karten im Dashboard-Grid: `space-6`
- Seitenrand am Desktop: `space-8`, mobil `space-4`

**Dashboard-Grid:** 12 Spalten, Lücke `space-6`. Metrik-Kacheln nehmen je 3 Spalten ein, Diagramme 6 oder 12, Tabellen 12.

## Dichte

Standard ist **kompakt** (Bedienelemente 32px) für Maus und Dashboards. Für Touch gibt es **komfortabel** (44px), opt-in über `<html data-density="…">`:

- `auto`: komfortabel nur bei grobem Zeiger (`pointer: coarse`, also Handy und Tablet). Empfohlen für Apps.
- `comfortable`: immer komfortabel, z. B. für ein Wandtablet.
- kein Attribut: kompakt wie in v1.0.

Details in `docs/components/Density.md`.

## Ecken

Kleine, ehrliche Radien: `radius-sm` (4px) für Bedienelemente, `radius-md` (6px) für Karten, `radius-lg` (10px) für Dialoge und Popover. `radius-full` nur für Status-Punkte und Avatare. Es gibt keine Pill-Buttons.

## Icons

- Outline-Icons mit 1,5px Strichstärke, empfohlen [Tabler Icons](https://tabler.io/icons) oder Lucide. Nicht mischen.
- Größen: 16px inline und in Buttons, 20px in Navigation und Kartentiteln.
- Icons erben die Textfarbe (`currentColor`). Ein reines Icon-Button braucht ein `aria-label`.
- Feste Zuordnung für Status: OK `circle-check`, Warnung `alert-triangle`, Fehler `circle-x`, Info `info-circle`, läuft `loader-2` (rotierend).

## Sprache der UI-Texte

- Deutsch, per du, knapp und sachlich: „Deployment gestartet“, nicht „Ihr Deployment wurde erfolgreich gestartet!“
- Buttons beginnen mit einem Verb und haben 1–3 Wörter: „Deploy starten“, „Logs anzeigen“, „Knoten entfernen“.
- Fehler sagen, was passiert ist und was jetzt zu tun ist: „Verbindung zu prod-03 verloren. Erneut versuchen?“ Keine rohen Stacktraces in der Oberfläche, die gehören in einen ausklappbaren Codeblock.
- Leerzustände laden ein, statt sich zu entschuldigen: „Noch keine Alerts. Lege die erste Regel an.“
- Zahlen im deutschen Format: `42,7 %`, `1.024 MB`, Datum `30.11.2026, 21:25`. Relative Zeiten („vor 4 Min.“) bekommen einen Tooltip mit dem absoluten Zeitstempel.

## Barrierefreiheit

- Text erreicht ≥4.5:1, Bedienelement-Ränder, Icons und Fokus ≥3:1, und zwar in beiden Themes. Die Tokens sind darauf geprüft.
- Fokus ist immer sichtbar: `outline: 2px solid var(--focus-ring); outline-offset: 2px` auf `:focus-visible`.
- Alles ist per Tastatur bedienbar. Tabellenzeilen mit Aktion sind Links oder Buttons, keine klickbaren `div`s.
- Bewegung nur für Zustände (Spinner, Fortschritt), und `prefers-reduced-motion` wird respektiert.

## Komponenten

Die Grundausstattung für Dashboards: **Button**, **Badge**, **MetricTile**, **Input**, **Table**, **Alert** und **CodeBlock**.

Seit v1.1 kommen Bausteine für Apps mit Touch-Bedienung dazu: **Avatar**, **App-Rahmen und Navigation** (unten auf dem Handy, Seitenleiste ab 900px), **Liste und Listeneintrag**, **Abhak-Feld**, **Agenda-Eintrag**, **Tabs**, **Leerzustand**, der **Umschalt-Button** (`aria-pressed`) und die **Dichte „komfortabel“**.

Jede Komponente hat Richtlinien in `docs/components/`. Die Klassen liegen in `css/components.css` mit dem Präfix `ws-`. Sie funktionieren als reines CSS ohne Framework:

```html
<link rel="stylesheet" href="css/werkstatt.css">

<button class="ws-btn ws-btn--primary">Deploy starten</button>
<span class="ws-badge ws-badge--success"><span class="ws-dot"></span>Gesund</span>
```
