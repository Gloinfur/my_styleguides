# my_styleguides

Sammlung meiner Design Systems für Websites, Tools und Apps. Jeder Styleguide liegt in einem eigenen Ordner und ist unabhängig versioniert.

## Styleguides

| Ordner | Für | Stil | Stand |
| --- | --- | --- | --- |
| [`werkstatt/`](werkstatt/README.md) | Tools, Dashboards, interne Apps | Dark-first, Lila und Bernstein, IBM Plex | v1.0.0 |

## Aufbau eines Styleguides

Jeder Ordner folgt derselben Struktur, damit Projekte und Skripte sie gleich behandeln können:

```
<name>/
├── README.md            Brand Book und Anleitung
├── CHANGELOG.md
├── tokens.json          Quelle der Wahrheit
├── css/
│   ├── tokens.css       generiert aus tokens.json
│   ├── components.css
│   └── <name>.css       Einstiegsdatei für Projekte
├── scripts/build_tokens.py
├── examples/            mindestens eine Beispielseite
└── docs/components/     Richtlinien je Komponente
```

## Konventionen

- **Ordnername** in Kleinbuchstaben mit Bindestrichen (`werkstatt`, `kunden-portal`)
- **CSS-Klassenpräfix** pro Styleguide eindeutig (Werkstatt: `ws-`), damit sich zwei Styleguides nie in die Quere kommen
- **Tags** mit Präfix: `<name>-vX.Y.Z`, z. B. `werkstatt-v1.1.0`. So lassen sich Styleguides unabhängig voneinander versionieren.
- **Themes** über `data-theme` auf `<html>`

## In einem Projekt nutzen

```bash
git submodule add git@github.com:Gloinfur/my_styleguides.git vendor/styleguides
git -C vendor/styleguides checkout werkstatt-v1.0.0
```

```html
<link rel="stylesheet" href="vendor/styleguides/werkstatt/css/werkstatt.css">
```
