# Button

Löst eine Aktion aus. Es gibt vier Varianten und zwei Größen.

## Varianten

| Klasse | Wann |
| --- | --- |
| `ws-btn ws-btn--primary` | Die eine Hauptaktion der Ansicht („Deploy starten“). **Höchstens eine pro Ansicht.** Fläche `accent`, Text `on-accent`. |
| `ws-btn` | Standard für alle anderen Aktionen. Rand `border-strong`. |
| `ws-btn ws-btn--ghost` | Nebenaktionen in Toolbars, Tabellenzeilen, „Abbrechen“. |
| `ws-btn ws-btn--danger` | Destruktive Aktionen. Bei endgültigem Löschen immer mit Bestätigungsdialog. |

Zusätze: `ws-btn--sm` (26px, in Tabellen und dichten Toolbars), `ws-btn--icon` (quadratisch, nur Icon, **braucht `aria-label`**).

**Umschalter** (neu in v1.1.0): Ein `ws-btn` mit `aria-pressed="true"` zeigt einen eingeschalteten Filter („Nur meine“) in `accent-bg` mit Lila-Rand. Ausgeschaltet `aria-pressed="false"`. Ein Umschalter ist nie `--primary`.

In der Dichte „komfortabel“ (siehe `Density.md`) wachsen alle Buttons auf 44px.

## Regeln

- Beschriftung beginnt mit einem Verb und hat 1–3 Wörter, in Satzschreibung.
- Icon links und 16px groß. Nur dort einsetzen, wo es das Erkennen beschleunigt.
- Nicht deaktivieren, wenn sich das vermeiden lässt. Lieber beim Klick erklären, was fehlt.
- Während ein Vorgang läuft: Label zu „Wird deployt…“ ändern und einen Spinner anstelle des Icons zeigen.
- Der Konsument liefert `<button type="button">` bzw. `type="submit"` selbst.
