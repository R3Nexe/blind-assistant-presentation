# Layouts

Single-page app, no routing, no shared layout framework. One document: `prototype-app/index.html`.

## Page shell structure
`prototype-app/index.html` (body):
- `<h1>` — centered, dimmed, uppercase page title "BLIND Assistant".
- `.setup` — centered row of two ghost buttons: Start camera / Switch camera.
- `.tabs` — two-button segmented control (Navigation | Face Recognition), full-width, `max-width:900px`.
- `.grid` — `max-width:560px` centered column holding the two `.panel`s (only one active/visible at a time).
  - `.panel.nav` — video + Left/Center/Right zone chips + Motion/Trend/Guidance readout.
  - `.panel.rec` — video + status badge + Confidence/Identity readout + enroll form + people gallery.
- `.log` — full-width (`max-width:900px`) "Voice Output" feed at the bottom.

## Body base
```css
body{ margin:0; background:var(--bg); color:var(--text);
  font-family: ui-monospace, "SF Mono", "JetBrains Mono", Consolas, monospace;
  padding: 2rem 1.2rem 4rem; }
h1{ font-size:1.5rem; letter-spacing:.06em; text-transform:uppercase;
  color:var(--text-dim); text-align:center; margin:0 0 .4rem; }
.setup{ max-width:900px; margin:0 auto 1.6rem; display:flex; justify-content:center; gap:.7rem; flex-wrap:wrap; }
.tabs{ max-width:900px; margin:0 auto 1.2rem; display:flex; gap:.6rem; }
.grid{ display:grid; grid-template-columns:1fr; gap:1.2rem; max-width:560px; margin:0 auto; }
.log{ max-width:900px; margin:1.4rem auto 0; background:var(--panel);
  border:1px solid var(--border); border-radius:10px; padding:1rem 1.3rem; }
```

Mobile-first: content is a single centered column that works on a phone (the app's actual target device, served over HTTPS for camera access).
