# Abhak-Feld

Ein großes Kästchen zum Abhaken mit einem Tipp, z. B. „Aufgabe erledigt“. *Neu in v1.1.0.*

## Aufbau

```html
<button class="ws-check" type="button" role="checkbox" aria-checked="false" aria-label="Bad putzen abhaken">
  <span class="ws-check__box"><svg class="ws-icon" viewBox="0 0 24 24"><path d="m5 12 5 5L20 7"/></svg></span>
</button>
```

- `aria-checked="true"`: Kästchen in `accent`, Haken in `on-accent`.
- `ws-check--round`: runde Variante für eine zweite Art von Einträgen in derselben Liste (z. B. Pflanzen neben Aufgaben).

## Regeln

- Das sichtbare Kästchen ist 24px, die Trefferfläche 44px.
- Immer ein `aria-label` mit Verb und Gegenstand: „Bad putzen abhaken“.
- Abhaken wirkt sofort, ohne Bestätigungsdialog. Stattdessen einen Toast mit „Rückgängig“ zeigen.
- Für Formulare (Einstellungen, Zustimmung) weiter das native `<input type="checkbox">` verwenden.
