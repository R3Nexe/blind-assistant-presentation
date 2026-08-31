# Routes

No router. Single static HTML page served by `prototype-app/serve_https.py` (HTTPS on `0.0.0.0:8080`, self-signed cert in `certs/`, required for phone camera access).

| Path | File | Renders |
|------|------|---------|
| `/` (index) | `prototype-app/index.html` | The whole app. Two in-page tabbed views toggled by JS (`setMode`): **Navigation** (motion/proximity guidance) and **Face Recognition** (identify + enroll people). A "Voice Output" log sits below both. |

There is also `deck.html` (a large standalone presentation deck) at the repo root — a separate artifact, not part of the app UI.

Backend dependency: the recognition view calls a service at `https://192.168.29.140:8000` (`/health`, `/recognize`, `/enroll`, `/people`, `/people/:id/approve`). Not part of the frontend; the UI degrades quietly when unreachable.
