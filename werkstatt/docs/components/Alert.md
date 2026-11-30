# Alert

Eine Meldung im Seitenfluss, die über einen Zustand informiert, der länger gilt. Kurze Rückmeldungen auf eine Aktion sind Toasts, keine Alerts.

## Varianten

`ws-alert--info`, `--success`, `--warning`, `--danger`. Die Fläche ist die jeweilige `-bg`-Farbe, das Icon steht in der Statusfarbe, der Text in `ink`.

## Regeln

- Ein Titel sagt in einem Satz, was los ist. Der Text darunter sagt, was zu tun ist.
- `role="alert"` nur bei `danger`, sonst `role="status"`.
- Eine Aktion höchstens: als Link im Text oder als `ws-btn--sm` rechts.
- Pro Bereich höchstens eine Alert. Mehrere Probleme werden zu einer Liste zusammengefasst.
- Keine Seitenstreifen-Akzente (farbiger linker Rand). Die getönte Fläche trägt die Bedeutung.
