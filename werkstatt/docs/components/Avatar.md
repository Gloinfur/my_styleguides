# Avatar

Zeigt eine Person als Kreis mit Kürzel, z. B. „erledigt von“, Zuständigkeit oder den angemeldeten Nutzer. *Neu in v1.1.0.*

## Aufbau

```html
<span class="ws-avatar" style="--avatar-color: var(--chart-3)" title="Jan" aria-label="Jan">Ja</span>
<span class="ws-avatar ws-avatar--neutral" title="Alle"><svg class="ws-icon">…</svg></span>
<button class="ws-avatar-btn" type="button" aria-label="Profil wechseln"><span class="ws-avatar">Ja</span></button>
```

| Klasse | Wann |
| --- | --- |
| `ws-avatar` | 28px, Standard in Kopfzeilen und Listen |
| `ws-avatar--sm` | 20px, inline in Metadaten, Buttons und Verläufen |
| `ws-avatar--lg` | 44px, Profilauswahl |
| `ws-avatar--neutral` | Keine bestimmte Person („Alle“) oder ein Icon statt Kürzel |
| `ws-avatar-btn` | Klickbarer Avatar mit 44px Trefferfläche |

## Regeln

- Die Farbe kommt über die Variable `--avatar-color`. Nimm dafür `chart-3` bis `chart-5`, **nie** `accent` oder `highlight`, denn Lila heißt „Aktion“ und Bernstein heißt „Hinsehen“. Feste Zuordnung pro Person, am besten über ein Attribut: `[data-person="jan"] { --avatar-color: var(--chart-3); }`.
- Kürzel mit 1–2 Zeichen. Der volle Name steht im `title` und `aria-label`.
- Farbe ist nie die einzige Unterscheidung: Kürzel und Name sind immer erreichbar.
- `radius-full` ist für Avatare erlaubt, sonst für nichts Größeres.
