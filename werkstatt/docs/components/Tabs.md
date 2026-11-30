# Tabs

Wechselt zwischen zwei bis vier gleichrangigen Ansichten desselben Bereichs, z. B. „Aufgaben“ und „Pflanzen“. *Neu in v1.1.0.*

## Aufbau

```html
<div class="ws-tabs" role="tablist" aria-label="Haushalt">
  <a class="ws-tab" role="tab" href="#haushalt" aria-selected="true"><svg class="ws-icon">…</svg>Aufgaben <span class="ws-badge ws-badge--accent">3</span></a>
  <a class="ws-tab" role="tab" href="#haushalt/pflanzen" aria-selected="false"><svg class="ws-icon">…</svg>Pflanzen</a>
</div>
```

## Regeln

- Aktiver Tab: `aria-selected="true"`, Text in `ink`, Unterstrich in `accent`.
- Höhe 44px, Icon 18px und optional. Eine Zahl als `ws-badge--accent` dahinter.
- Tabs als Links mit eigener Adresse, wenn die Ansicht teilbar sein soll. Als `<button>` mit `aria-controls`, wenn nur Inhalt umgeschaltet wird.
- Nicht als Hauptnavigation verwenden. Dafür gibt es `ws-nav`.
- Passen die Tabs nicht in die Breite, scrollt die Leiste waagerecht. Besser: weniger und kürzere Tabs.
