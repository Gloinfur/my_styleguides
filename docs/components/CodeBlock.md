# CodeBlock

Zeigt Befehle, Konfiguration und Logs: eingelassen auf `surface-2`, in Mono.

## Aufbau

`ws-code` mit optionalem Kopf `ws-code__head` (Dateiname bzw. Quelle plus Kopieren-Button) und einem `<pre>`. Für Code im Fließtext gibt es `code.ws-inline`.

## Log-Hervorhebung

| Klasse | Farbe | Für |
| --- | --- | --- |
| `.t` | `ink-subtle` | Zeitstempel |
| `.pr` | `accent-text` | Prompt `$` |
| `.ok` | `success` | OK-Level |
| `.wr` | `warning` | WARN-Level |
| `.er` | `danger` | ERR-Level |

## Regeln

- Log-Level immer als Wort ausschreiben, die Farbe allein reicht nicht.
- Lange Zeilen scrollen horizontal und werden nicht umgebrochen.
- Jeder Befehl, den jemand ausführen soll, bekommt einen Kopieren-Button.
- Rohe Stacktraces gehören hierher, eingeklappt unter einer Alert, nie direkt in die Oberfläche.
