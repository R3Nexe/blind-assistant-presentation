# Pages

## / (BLIND Assistant)
Entry: `prototype-app/index.html`
Self-contained — HTML markup, CSS (`<style>`), and JS (`<script>`) all inline in one file. No local imports.

Dependencies:
- `prototype-app/index.html` — everything (shell, both panels, log, all styles, all logic)
- (runtime, not context) `prototype-app/serve_https.py` — HTTPS static server
- (runtime, not context) backend service `https://192.168.29.140:8000` — recognition API; UI degrades quietly when down

Rendered regions (all in the one file):
1. **Header** — `<h1>` title.
2. **Setup bar** — Start camera / Switch camera buttons (share one camera stream between both video elements).
3. **Tabs** — Navigation | Face Recognition segmented control (`setMode`).
4. **Navigation panel** — live video + overlay, Left/Center/Right zone chips, Motion/Trend/Guidance readout. Client-side motion diff drives STOP / MOVE LEFT / MOVE RIGHT guidance plus stereo-panned earcons + speech.
5. **Face Recognition panel** — live video + overlay bbox, state badge (unknown/seen/known), Confidence/Identity readout, enroll form (name + intro, Enroll / Enroll+approve), people gallery with approve actions.
6. **Voice Output log** — reverse-chronological feed mirroring spoken lines.

**Context for design work:** pass `prototype-app/index.html` whole (~720 lines, under the 900 threshold) — it is the single source of truth for both structure and style.
