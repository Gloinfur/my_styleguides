# Leerzustand

Was erscheint, wenn eine Liste leer ist. Er lädt ein, statt sich zu entschuldigen. *Neu in v1.1.0.*

## Aufbau

```html
<!-- Groß: ganze Ansicht leer -->
<div class="ws-empty">
  <svg class="ws-icon">…</svg>
  <div class="ws-empty__title">Noch nichts angelegt.</div>
  <div class="ws-empty__text">Leg die erste Aufgabe an.</div>
  <button class="ws-btn ws-btn--primary" type="button">Aufgabe hinzufügen</button>
</div>

<!-- Klein: in einer Liste, alles erledigt -->
<div class="ws-empty ws-empty--inline ws-empty--success">
  <svg class="ws-icon">…circle-check…</svg>
  <div><div class="ws-empty__title">Alles erledigt.</div><div class="ws-empty__text">Nächste Aufgabe: morgen</div></div>
</div>
```

## Regeln

- Ein Satz, der sagt, was hier hingehört, und optional ein Button mit der nächsten Aktion.
- `ws-empty--inline` innerhalb einer `ws-list`, die große Form für ganze Ansichten.
- `ws-empty--success` nur, wenn „leer“ etwas Gutes ist („Alles erledigt“). Dann mit `circle-check`-Icon.
