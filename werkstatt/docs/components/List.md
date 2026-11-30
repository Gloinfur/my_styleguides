# Liste und Listeneintrag

Zeilen für Aufgaben, Termine und andere Einträge, die man auf dem Handy antippt. Die Touch-Schwester der Table. *Neu in v1.1.0.*

## Aufbau

```html
<div class="ws-list">
  <div class="ws-list__group"><svg class="ws-icon">…</svg>Bad<span class="ws-count">2</span></div>
  <div class="ws-list-item" data-done="false">
    <button class="ws-check" role="checkbox" aria-checked="false" aria-label="Bad putzen abhaken">…</button>
    <button class="ws-list-item__body" type="button">
      <span class="ws-list-item__title">Bad putzen</span>
      <span class="ws-list-item__meta"><span class="ws-badge ws-badge--danger">…Überfällig</span><span>alle 7 Tage</span></span>
    </button>
    <div class="ws-list-item__side"><span class="ws-avatar ws-avatar--sm">Ja</span></div>
  </div>
</div>
```

| Teil | Zweck |
| --- | --- |
| `ws-list` | Karte mit Haarlinie, hält die Einträge |
| `ws-list__group` | Gruppenkopf (z. B. Raum), rechts optional `ws-count` |
| `ws-list__done` | Gestrichelte Trennlinie vor dem Bereich „erledigt“ |
| `ws-list-item` | Drei Spalten: Anfang (Abhak-Feld, Avatar) · Inhalt · Ende |
| `ws-list-item--plain` | Ohne Abhak-Feld vorne, mit normalem Innenabstand links |
| `ws-list-item__body` | Inhalt. Als `<button>` oder `<a>`, wenn die Zeile ein Detail öffnet |
| `data-done="true"` | Titel durchgestrichen und gedämpft |

## Regeln

- Zeilenhöhe mindestens 60px, Trefferflächen mindestens 44px.
- Eine Zeile hat höchstens **eine** Hauptaktion vorne (abhaken) und eine Detail-Aktion (Inhalt antippen). Weitere Aktionen gehören in die Detailansicht.
- Status in den Metadaten als Badge, dreifach kodiert (Farbe, Icon, Wort).
- Für dichte Daten mit Spalten am Desktop bleibt die Table richtig.
