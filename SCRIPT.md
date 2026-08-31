# BLIND Assistant — Presentation Script

**Framing note (read before presenting):** This deck presents two independently-built
modules — a C++ hazard-navigation engine (`FOX-KNIGHT/Assistance`, repo:
`BlindAssistant`) and a Python face-recognition core (this repo,
`face_detection`) — under one product name, "BLIND Assistant." They are not
yet wired together at runtime. What *does* exist connecting them is a written
integration contract (`INTEGRATION.md`) specifying exactly how recognition
results are meant to feed into the voice-guidance output without touching the
C++ real-time loop. The script below is written to be truthful about that:
each module's claims are the ones each repo can actually back up, and the
"integration" slide says contract-written / not-yet-wired, not "already
working." If asked a direct question in Q&A about whether they run as one
binary today, the honest answer is no — say so.

---

## Slide 1 — Introduction & Vision

**Speaker:**
"Welcome, everyone, and thank you for being here. Today we're presenting
BLIND Assistant — a two-module prototype for a wearable assistive system for
the visually impaired. It answers two questions a sighted companion would
answer for you: *what's around me, and is it safe* — and *who is this
person approaching me*. The first is a real-time hazard and navigation
engine; the second is a face-recognition core that tells the difference
between a stranger, someone you've met, and someone approved and trusted.
Both pieces are working prototypes today, built independently, with a
written contract for how they merge."

---

## Slide 2 — Module 1: Hazard & Navigation Engine

**Speaker:**
"The first module is a native C++17 engine that runs today on a standard
webcam feed, no LiDAR or depth camera required. It's built from five pieces
that hand off to each other in a straight pipeline:

- **Hybrid Vision Engine** — fuses HOG pedestrian detection, Haar cascades,
  and adaptive MOG2 background subtraction to catch both people and static
  obstacles.
- **Kalman Tracker** — a 7-state Kalman filter per object (`x, y, area,
  aspect ratio, vx, vy, v_area`) with IoU matching, so a tracked person
  keeps their identity across occlusion instead of spawning a new track
  every frame.
- **Kinematics Engine** — turns a monocular pinhole-camera model into real
  depth, lateral position, closing velocity, and time-to-collision.
- **Occupancy Grid** — divides the walking corridor into left / center /
  right zones and computes the exact number of sidesteps needed to clear an
  obstacle.
- **Voice Guidance** — asynchronous Windows SAPI 5 speech with hard purging,
  so a new warning always cuts off a stale one instead of queuing behind it.

This is roughly 1,300 lines of C++, and it's a real, buildable Visual
Studio solution — not a mockup."

---

## Slide 3 — Module 2: Face Recognition Core

**Speaker:**
"The second module answers 'who is this.' It's a Python recognition core
built on InsightFace — SCRFD for detection, a MobileFaceNet embedder — and
it's designed around one hard safety rule: **a false accept is worse than a
false reject.** Telling a patient a stranger is their son is a real harm;
staying silent is not. So thresholds are calibrated FAR-first, not
accuracy-first — we fix the false-accept rate we're willing to tolerate,
then measure whatever recall that costs us.

On our own captured data: at a target 0.1% false-accept rate, the announce
threshold calibrated to **0.6074** cosine similarity, holding roughly 86%
recall. We also calibrate separately for **portrait** vs **egocentric**
(head-mounted) camera conditions, because that recall gap — how much worse
recognition gets from a chest/head camera versus a posed photo — is the
project's real deliverable, not a headline accuracy number.

The module also enforces a **provisional-vs-approved** distinction: a new
face is never announced by name until a caregiver has approved that person.
An unapproved match gets acknowledged, never named. That closes an
impersonation vector on day one, not as an afterthought."

---

## Slide 4 — Reliability

**Speaker:**
"Both modules were built with the same instinct: don't trust a single
signal, and design for the failure mode that hurts a vulnerable user most.

On the navigation side, the engine ships with a **Verify Pipeline** — a
built-in QA suite that runs 100 synthetic benchmark frames with approaching
pedestrians and background clutter, and reports precision, recall, F1, and
safety-assertion pass rate before you trust the build. Worth being precise
here: those are self-reported numbers from a synthetic benchmark the team
wrote, not an independent field trial — we're showing them as evidence of
engineering discipline, not as a claim of real-world accuracy yet.

On the recognition side, thresholds come from an actual ROC calibration
against captured impostor/genuine pairs, and the gallery only ever writes a
new embedding into someone's template above a stricter threshold than the
one used to just say their name — so a borderline match can be *announced*
without being allowed to *poison* that person's stored template."

---

## Slide 5 — How they fit together

**Speaker:**
"Conceptually, face recognition sits downstream of the hazard engine's
person detection: the C++ side says 'there is a person at this position';
the Python side answers 'and it's someone you know, or a stranger.' The
handoff is written down — a service boundary, not a shared process. The
two codebases pin incompatible dependency stacks — different Python
versions, different OpenCV builds — so the integration contract calls for
running recognition as its own service, called over the same IPC pattern
already used elsewhere in the stack, rather than importing one into the
other's process.

To be direct about where we are: that boundary is *specified*, not yet
*wired up*. Today these are two prototypes that run independently. The next
build milestone is standing up that service call."

---

## Slide 6 — Field Deployment Layer (in progress)

**Speaker:**
"The last piece is getting this off a laptop and onto the body. We've begun
work on a mobile sensor bridge — an Android app that streams camera, IMU,
GPS, audio, and barometer data off the phone in real time, with configurable
capture settings: resolution, frame rate, exposure lock, JPEG quality. What
you're looking at right now is exactly what it should look like at this
stage — an unlinked, zero-session dashboard. It's scaffolding for the next
phase, not a finished capture pipeline, and we're showing it as that."

---

## Slide 7 — Conclusion & Next Steps

**Speaker:**
"So: two independently working modules — real-time hazard navigation in
C++, and calibrated face recognition in Python — built around the same
design principle, that the costly failure mode gets designed against
first, not caught in testing. The next steps are threefold: wire the
integration contract into a live service call, bring the mobile sensor
bridge online as the field capture layer, and move from synthetic
benchmarks to real orientation-and-mobility field trials. Thank you for
your time — happy to take questions, including on exactly what's live
today versus what's specified for the next milestone."

---

## Anticipated Q&A

**"Does this run as one app today?"**
No — two separate builds (a Windows C++ solution and a Python CLI/venv).
The merge is a specified service boundary, not implemented yet.

**"Where do those 98% precision / 92.5% recall numbers come from?"**
The C++ side's built-in `VerifyPipeline`, run against 100 synthetic
benchmark frames the team authored — not a real-world or third-party
benchmark.

**"Is the face recognition threshold real or a placeholder?"**
It's calibrated from real captured images (417 genuine / 1,728 impostor
pairs, egocentric condition) — not a placeholder — but it's a small,
preliminary dataset (5-person set), so treat the number as directional,
not final.

**"Why show a mobile screen that says 'no link'?"**
Because that's honestly where that piece is — scaffolding, not yet
streaming. We'd rather show real early-stage state than a staged screenshot.
