# BLIND Assistant

A real-time assistive web app for blind / low-vision users, built as a hackathon prototype. It runs in a phone browser and turns the camera into two aids, each with spoken output:

- **Navigation** — client-side motion/proximity detection that calls out **STOP / MOVE LEFT / MOVE RIGHT / Clear**, with stereo-panned earcons that track the hazard's side.
- **Face Recognition** — identifies enrolled people via a backend service, announces known faces, and lets a caregiver enroll and approve new people.

A persistent **Voice Output** log mirrors everything the app speaks.

## Project structure

```
blind-assistant-presentation/
├── prototype-app/
│   ├── index.html        # the entire app (UI + logic, single file)
│   └── serve_https.py    # tiny HTTPS static server for phone/LAN testing
├── certs/                # self-signed cert used by serve_https.py
├── deck.html             # standalone presentation deck
├── SCRIPT.md             # presentation script
├── FACE_RECOGNITION_SCRIPT.md
└── gallery_backup_*.json # example enrolled-people backup
```

## Prerequisites

- **Python 3** (for the HTTPS static server).
- A **modern mobile browser** (iOS Safari / Android Chrome).
- Phone and computer on the **same Wi-Fi network**.
- For the Face Recognition tab: the **recognition backend service** running and reachable (see [Backend service](#backend-service)). Navigation works without it.

> The camera requires a **secure context** (HTTPS, or `localhost`). Plain `python3 -m http.server` over your LAN IP will *not* grant camera access — use `serve_https.py`.

## Running

### Quick check on your computer

```bash
cd prototype-app
python3 serve_https.py
```

Open **https://localhost:8080/**. Because the cert is self-signed, click through the browser warning (**Advanced → Proceed**). `localhost` is a secure context, so the camera works here.

### On a phone (the intended target)

1. Ensure the phone and computer are on the **same Wi-Fi**.
2. Find your computer's LAN IP:
   - macOS: `ipconfig getifaddr en0`
   - Linux: `hostname -I`
3. Start the server: `cd prototype-app && python3 serve_https.py` (binds `0.0.0.0:8080`).
4. On the phone browser, visit **https://<your-LAN-IP>:8080/** (e.g. `https://192.168.29.140:8080/`).
5. Accept the self-signed-cert warning, then **grant camera permission** when prompted.

## Using the app

1. Tap **Start camera** and allow camera access. (The **Switch** button toggles rear/front camera; before starting it just sets the preference.)
2. For the best audio experience, **wear earphones** — the navigation earcons are stereo-panned toward the hazard.
3. Switch between the two modes with the **Navigation** / **Face Recognition** tabs.

### Navigation tab

- The **Active Guidance** display and speech read **Clear / STOP / MOVE LEFT / MOVE RIGHT**.
- The **Left / Center / Right** chips light up to show which zone triggered.
- **Motion** and **Trend** show the live analysis; camera shake/walking-bob is detected and ignored so it isn't mistaken for an obstacle.

### Face Recognition tab

- The **Identity** panel shows the detected person and a state badge:
  - **known** (green) — approved; announced by name.
  - **seen** (amber) — enrolled but not approved; only their self-introduction is relayed, never their name.
  - **unknown** (faint) — a tone only, no name.
- **Enroll this person**: type a name (and optional introduction), then **Enroll** (provisional) or **Enroll + approve**.
- **People**: lists everyone enrolled with sighting counts; **Approve** promotes a provisional person. **Refresh** re-fetches the list.

## Backend service

The Face Recognition tab talks to a service defined by `SERVICE_URL` in `prototype-app/index.html` (default `https://192.168.29.140:8000`). Update that constant to point at your recognition backend (and to your current LAN IP — check it with `ipconfig getifaddr en0`).

### Running the service (must be HTTPS)

The app page is served over HTTPS, so the browser can only call the backend
over **HTTPS too** — a plain-HTTP service is blocked (TLS/mixed-content). Start
the recognition service (from the `face_detection` module) over HTTPS, bound to
your LAN, reusing this repo's cert:

```bash
cd path/to/face_detection
uv run uvicorn service:app --host 0.0.0.0 --port 8000 \
  --ssl-keyfile  /absolute/path/to/blind-assistant-presentation/certs/key.pem \
  --ssl-certfile /absolute/path/to/blind-assistant-presentation/certs/cert.pem
```

Then, **once per device**, open `https://<your-LAN-IP>:8000/health` directly in
the browser and accept the self-signed-cert warning. This is a *separate origin*
from the app on `:8080`, so accepting the cert for the app does not cover the
service — you must accept `:8000` too, or every recognition call silently fails.

### Endpoints

| Method | Path | Purpose |
|--------|------|---------|
| `GET`  | `/health` | reachability check |
| `POST` | `/recognize` | recognize a face in a frame (multipart `frame`) |
| `POST` | `/enroll` | enroll a person (`frame`, `name`, `intro_text`, `approved`) |
| `GET`  | `/people` | list enrolled people |
| `POST` | `/people/:id/approve` | approve a provisional person |

If the service is unreachable, the recognition tab degrades quietly (the People list shows "service unreachable") and the rest of the app keeps working. If you see "service unreachable" when you expect a match, check, in order: (1) the service is running and listening on `0.0.0.0:8000`; (2) it's serving **HTTPS**, not HTTP; (3) you accepted the self-signed cert for `:8000` on that device; (4) `SERVICE_URL` matches your current LAN IP.

## Notes

- The UI is a single self-contained `index.html` (styled with Tailwind CDN + custom CSS, JetBrains Mono / Inter). No build step.
- Recognition polls every 700ms; motion analysis runs every 600ms on a small off-screen canvas so the live video stays smooth.
- Design honors `prefers-reduced-motion`.
