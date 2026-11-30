# Dichte „komfortabel“

Werkstatt ist kompakt für Maus und Dashboards. Für Touch-Bedienung gibt es eine zweite Dichte mit Trefferflächen von mindestens 44px. *Neu in v1.1.0.*

## Einschalten

Wie das Theme über ein Attribut auf `<html>`:

```html
<html data-theme="dark" data-density="auto">         <!-- komfortabel nur bei Touch (pointer: coarse) -->
<html data-theme="dark" data-density="comfortable">  <!-- immer komfortabel -->
```

Ohne Attribut bleibt alles wie in v1.0 (kompakt).

## Was sich ändert

| Baustein | Kompakt | Komfortabel |
| --- | --- | --- |
| `ws-btn` | 32px | 44px, Schrift 14px |
| `ws-btn--sm` | 26px | 36px |
| `ws-btn--icon` | 32 × 32px | 44 × 44px |
| `ws-input` | 32px | 44px, Schrift 16px (verhindert Zoom auf iOS) |

Die v1.1-Bausteine (Abhak-Feld, Tabs, Navigation, Listeneintrag, Avatar-Button) haben schon in beiden Dichten 44px Trefferfläche.

## Regeln

- Apps fürs Handy oder Tablet nehmen `auto`. Ein Wandtablet im Kiosk-Modus nimmt `comfortable`.
- Abstände und Schriftgrößen im Text bleiben gleich, nur Bedienelemente wachsen.
