# MetricTile

Eine einzelne Kennzahl als Kachel, der Grundbaustein jeder Dashboard-Übersicht.

## Aufbau

`ws-card ws-metric` enthält:
1. `ws-metric__label`: was gemessen wird, optional mit einem Status-Badge rechts
2. `ws-metric__value`: der Wert in `metric` (Mono, 28px), die Einheit in `ws-metric__unit`
3. optional entweder `ws-metric__delta` (Veränderung) **oder** `ws-bar` (Auslastung, Füllung in `accent`, optional mit Grenzwert-Marke `ws-bar__limit` in `highlight`)

## Regeln

- Ein Wert pro Kachel. Zwei Werte bedeuten zwei Kacheln.
- Ein Delta ist eine Bewertung, keine Richtung: `ws-delta--up` = gut (success), `ws-delta--down` = schlecht (danger). Steigende Latenz ist also `--down`, auch wenn der Pfeil nach oben zeigt.
- Zahlen in deutschem Format (`1.284`, `42,7 %`) und so gerundet, dass der Wert auf einen Blick lesbar ist.
- Im 12-Spalten-Grid nimmt eine Kachel 3 Spalten ein, mit `space-6` Abstand.
- Der Konsument liefert die Daten und entscheidet, welche Richtung gut ist.
