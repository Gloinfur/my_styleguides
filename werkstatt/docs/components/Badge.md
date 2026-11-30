# Badge

Zeigt einen Status oder eine kurze Eigenschaft direkt am Objekt, z. B. in Tabellenzeilen, Kartentiteln oder Listen.

## Varianten

`ws-badge--success`, `--warning`, `--danger`, `--info` für Zustände, die neutrale Basis `ws-badge` für Eigenschaften wie „Entwurf“ `--accent` (Lila) für ausgewählte oder aktive Metadaten wie die laufende Version und `--highlight` (Bernstein) für Aufmerksamkeit ohne Status: „Neu“, „Beta“, „Angepinnt“.

## Regeln

- Status ist immer dreifach kodiert: Farbe, Punkt oder Icon und ein Wort. Bei `warning` und `danger` steht ein Icon (`alert-triangle`, `circle-x`) statt des Punkts.
- Höchstens 1–2 Wörter. Mehr gehört in einen Tooltip oder eine Alert.
- Es gibt einen festen Wortschatz pro Produkt, z. B. *Gesund / Degradiert / Ausgefallen / Unbekannt*. Für denselben Zustand nie verschiedene Wörter verwenden.
- Badges sind nicht klickbar. Für Filter einen Ghost-Button verwenden.
- `--highlight` höchstens einmal pro Karte und nie mit Warn-Icon. Für Probleme gibt es `--warning`.
