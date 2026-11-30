# Agenda-Eintrag

Termine als Liste mit Uhrzeit links, gruppiert nach Tag. *Neu in v1.1.0.*

## Aufbau

```html
<div class="ws-list">
  <div class="ws-agenda-day">Heute, Mo 30.11.</div>
  <div class="ws-agenda">
    <div class="ws-agenda__time">16:30<small>17:15</small></div>
    <div>
      <div class="ws-agenda__title">Kinderturnen</div>
      <div class="ws-agenda__meta"><span class="ws-cal-dot" style="--cal-color: var(--chart-1)">Familie</span></div>
    </div>
  </div>
  <div class="ws-agenda">
    <div class="ws-agenda__time"><small class="ws-agenda__allday">ganztägig</small></div>
    <div><div class="ws-agenda__title">Oma zu Besuch</div></div>
  </div>
</div>
```

## Regeln

- Uhrzeiten in Mono und im 24-Stunden-Format, das Ende klein darunter.
- Ganztägige Termine stehen oben und tragen „ganztägig“ in Sans.
- Der Kalender wird über `ws-cal-dot` mit `--cal-color` gezeigt. Nimm die Diagrammfarben in fester Reihenfolge, und schreib immer den Kalendernamen dazu.
- Tage ohne Termine zeigen eine Zeile „Keine Termine“ in `ws-muted`, statt den Tag wegzulassen.
