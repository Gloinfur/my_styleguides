# Changelog

## werkstatt-v1.1.0 – 2026-11-30

Neue Bausteine für Apps mit Touch-Bedienung, übernommen aus dem freigegebenen Hearth-Entwurf. Alles ist neu hinzugekommen, bestehende Klassen und Tokens sind unverändert.

- **Avatar** `ws-avatar` (`--sm`, `--lg`, `--neutral`, Farbe über `--avatar-color`) und `ws-avatar-btn`
- **App-Rahmen und Navigation** `ws-app`, `ws-app__top`, `ws-app__title`, `ws-app__main`, `ws-nav`, `ws-nav__brand`, `ws-nav__item`: Leiste unten auf dem Handy, Seitenleiste ab 900px
- **Liste und Listeneintrag** `ws-list`, `ws-list__group`, `ws-list__done`, `ws-list-item` (`--plain`, `data-done`) mit `__body`, `__title`, `__meta`, `__side`, dazu `ws-count`
- **Abhak-Feld** `ws-check`, `ws-check__box`, `ws-check--round` (24px Kästchen, 44px Trefferfläche)
- **Agenda-Eintrag** `ws-agenda`, `ws-agenda__time`, `__title`, `__meta`, `__allday`, Tagestrenner `ws-agenda-day`, Kalenderpunkt `ws-cal-dot` (Farbe über `--cal-color`)
- **Tabs** `ws-tabs`, `ws-tab` (`aria-selected`)
- **Leerzustand** `ws-empty` (`--inline`, `--success`) mit `__title`, `__text`
- **Umschalt-Button:** `ws-btn[aria-pressed="true"]`; außerdem `a.ws-btn` ohne Unterstreichung
- **Dichte „komfortabel“:** `data-density="auto"` (nur bei Touch) oder `"comfortable"` auf `<html>` hebt Buttons und Inputs auf 44px. Ohne Attribut bleibt alles kompakt.
- Neue Beispielseite `examples/app.html`, neue Richtlinien in `docs/components/` (Avatar, Navigation, List, Check, Agenda, Tabs, EmptyState, Density), Button-Richtlinie um den Umschalter ergänzt

## werkstatt-v1.0.1 – 2026-11-30

- In den Unterordner `werkstatt/` des Repos `my_styleguides` verschoben. Einbindungspfad ist jetzt `werkstatt/css/werkstatt.css`.
- Tags ab jetzt mit Präfix `werkstatt-`

## v1.0.0 – 2026-11-30

- Erste Version: Farbkonzept Lila (accent) und Bernstein (highlight), Themes dunkel (Standard) und hell
- IBM Plex Sans und Mono, 11 Textstile, 4px-Raster, Radien 4/6/10px
- Komponenten: Button, Badge, MetricTile, Input, Table, Alert, CodeBlock
