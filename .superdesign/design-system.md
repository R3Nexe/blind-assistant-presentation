# BLIND Assistant — Design System

## Product context
An assistive real-time app for blind / low-vision users, demoed live to hackathon judges. Two jobs: (1) **Navigation** — client-side motion/proximity guidance (STOP / MOVE LEFT / MOVE RIGHT) with stereo earcons + speech; (2) **Face Recognition** — identify enrolled people, enroll/approve new ones. A "Voice Output" log mirrors everything spoken. Runs on a phone over HTTPS (camera access); the operator during a demo may be sighted (caregiver/presenter), so the screen must read as a confident, legible instrument, not a toy.

Design goal for this pass: **make it look premium and demo-worthy — a polished assistive-tech instrument that impresses judges — without changing the layout's function or the two-tab + log architecture.**

## Key pages / architecture
Single self-contained page (`prototype-app/index.html`): header → camera setup bar → two-tab segmented control → active panel (Navigation or Recognition) → Voice Output feed. Mobile-first single column.

## Branding & styling
Dark, technical/terminal "instrument" aesthetic. Monospace type. Semantic accent system that maps color to meaning — this mapping is a HARD CONSTRAINT and must be preserved:

- Navigation = orange `--nav:#ff9d4d`
- Recognition = cyan `--rec:#5ec8f8`
- Known / success = green `--ok:#59d68a`
- Seen / warning = amber `--warn:#f2c14e`
- Error = red `--err:#ff6b6b`

Surfaces: `--bg:#0b0d10`, `--panel:#12161b`, `--border:#242b33`. Text: `--text:#e9edf1`, `--text-dim:#8b96a3`, `--text-faint:#5b6572`.

Type: `ui-monospace, "SF Mono", "JetBrains Mono", Consolas, monospace`. Uppercase micro-labels with wide letter-spacing (`.03–.12em`). Values weight 600.

Radius: 4/6/8/10px, pills 999px. Content column `max-width:560px`; wide rows `max-width:900px`; centered.

## Motion / animation patterns
Subtle, purposeful, never decorative-only: glowing status dots, smooth accent transitions on active states, a gentle pulse on the active guidance/zone, soft feed-line entrance. Respect `prefers-reduced-motion`. Motion must not compete with the live video.

## Project requirements (fidelity constraints)
- Keep monospace type family and the exact semantic color roles above.
- Keep the two-tab + panel + Voice Output structure and all controls (camera setup, zones, readouts, enroll form, gallery, log).
- Elevate hierarchy, spacing, depth, and finish — do NOT introduce serif/decorative fonts, off-palette colors (no pink/purple/neon gradients), or gimmicks.
- Accessibility: large legible text, strong contrast (WCAG AA+), clear focus states, big touch targets.
