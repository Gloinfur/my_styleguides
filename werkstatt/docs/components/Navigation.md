# App-Rahmen und Navigation

Rahmen für Apps, die auf Handy und Desktop laufen: oben eine Kopfzeile, auf schmalen Bildschirmen die Navigation als Leiste unten, ab 900px als Seitenleiste links. *Neu in v1.1.0.*

## Aufbau

```html
<div class="ws-app">
  <nav class="ws-nav" aria-label="Hauptnavigation">
    <div class="ws-nav__brand"><svg class="ws-icon">…</svg>Hearth</div>
    <a class="ws-nav__item" href="#heute" aria-current="page"><svg class="ws-icon">…</svg><span>Heute</span></a>
    <a class="ws-nav__item" href="#kalender"><svg class="ws-icon">…</svg><span>Kalender</span></a>
  </nav>
  <header class="ws-app__top">
    <h1 class="ws-app__title">Heute</h1>
    <button class="ws-avatar-btn" type="button" aria-label="Profil wechseln">…</button>
  </header>
  <main class="ws-app__main">…</main>
</div>
```

## Regeln

- **3 bis 5 Einträge** in der unteren Leiste, jeweils Icon (22px) plus kurzes Wort. Mehr gehört unter „Mehr“.
- Der aktive Eintrag trägt `aria-current="page"`: Lila Text und eine Lila-Marke (oben in der Leiste, links in der Seitenleiste).
- Die Marke (`ws-nav__brand`) erscheint nur in der Seitenleiste.
- `ws-app__main` hält unten Platz für die Leiste frei, inklusive `safe-area-inset-bottom`. Dafür im Viewport `viewport-fit=cover` setzen.
- Der Umbruchpunkt liegt fest bei **900px**. Wer eine Seitenleiste ohne App-Rahmen braucht, nimmt das Muster aus `examples/dashboard.html`.
- Toasts und schwebende Buttons müssen auf dem Handy über der Leiste sitzen (ca. 76px Abstand nach unten).
