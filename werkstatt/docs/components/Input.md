# Input

Einzeiliges Textfeld mit Label darüber, optionaler Hilfe darunter und Fehlermeldung.

## Aufbau

```html
<label class="ws-field">
  <span class="ws-label">Replikas</span>
  <input class="ws-input ws-input--mono" />
  <span class="ws-help">Hilfetext</span>
</label>
```

## Regeln

- Das Label steht immer sichtbar darüber. Ein Platzhalter ersetzt kein Label.
- Platzhalter zeigen ein echtes Beispiel („prod-eu-central“), ohne „z. B.“.
- `ws-input--mono` für technische Werte wie Tags, IPs, Pfade und Zahlen.
- Fehler: `ws-input--error` plus `aria-invalid="true"`, darunter `ws-help--error` mit Icon. Die Meldung sagt, was gilt („Mindestens 1 Replika angeben“), nicht nur „Ungültig“.
- Validieren beim Verlassen des Feldes oder beim Absenden, nicht bei jedem Tastendruck.
