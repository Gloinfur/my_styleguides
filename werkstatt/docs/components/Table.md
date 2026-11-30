# Table

Dichte Datentabelle für Listen von Knoten, Deployments, Jobs und Ereignissen.

## Aufbau

Die `ws-table` sitzt in einem `ws-table-wrap` (Rand und Ecken). Der Kopf liegt auf `surface-2`, die Zeilen auf `surface-1` mit `border` als Trenner.

## Regeln

- Text links, Zahlen rechts: Zahlenspalten bekommen `ws-num` (Mono, tabellarische Ziffern). Auch der Spaltenkopf wird rechtsbündig.
- IDs und Hostnamen stehen in Mono (`mono-sm`).
- Status als Badge in einer eigenen Spalte, möglichst weit links.
- Zeilenaktionen als `ws-btn--sm ws-btn--ghost` ganz rechts, bei mehr als zwei Aktionen ein Icon-Button mit Menü.
- Ausgewählte Zeile: `aria-selected="true"` färbt sie in `accent-bg`.
- Fehlende Werte als „–“, nie leer lassen.
- Ab etwa 20 Zeilen den Kopf fixieren (`position: sticky`, `z-sticky`).
