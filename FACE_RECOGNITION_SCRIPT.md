# Face Recognition Module — Demo Script

For narrating the "Face Recognition" tab of the working prototype. Written to
walk live, in order: explain the concept, show the mechanics, then demo
enroll → approve → recognize on someone in the room.

---

## 1. What problem this solves

"This module answers one question: *who is this person in front of me.*
Not detection — a separate hazard system already knows something's there.
This is identity. And identity has a failure mode that's worse than usual:
if this tells a memory-impaired user that a stranger is their son, that's
not a bug, that's harm. So everything here is built around one rule —
**a false accept is far more dangerous than a false reject.** Staying quiet
is safe. Confidently naming the wrong person is not."

---

## 2. How it actually works

"Three real, running pieces — not mocked:

1. **Detection + embedding.** Every frame goes through InsightFace —
   SCRFD finds the face, a MobileFaceNet model turns it into a
   512-number vector. That vector is normalized, so comparing two faces
   is just a dot product — cosine similarity.

2. **Matching against a gallery.** Every enrolled person has a handful of
   stored vectors. A new face gets compared against all of them; the best
   score decides the outcome.

3. **Two thresholds, not one.** There's a lower threshold to *say a name*
   and a meaningfully higher one to *write a new vector into someone's
   stored template*. That gap is deliberate — announcing is reversible,
   corrupting someone's template with a bad match is not. It's how the
   system avoids slowly drifting toward recognizing the wrong person over
   time."

*(Optional, if asked for numbers: announce threshold calibrated to 0.6074
cosine similarity at a 0.1% target false-accept rate on captured data —
enroll threshold sits higher, around 0.6137.)*

---

## 3. The three outcomes

"A face lands in exactly one of three states, and each one behaves
differently on purpose:

- **Unknown** — no match. You'll hear a single low tone. No name, because
  there's nothing to say.
- **Seen** — matches someone who's been enrolled but never approved by a
  caregiver. You get two quick ticks, and the system will tell you *what
  they said about themselves* if anything — but it will never say their
  name. That's the anti-impersonation gate: anyone can claim to be anyone,
  so an unapproved match doesn't get to assert an identity.
- **Known** — approved. A rising two-note chime, and a full spoken
  introduction: *'This is [name], [who they are to you].'*"

---

## 4. Live demo — enroll someone in the room

"Let's put this into practice. I'll enroll [pick a volunteer]."

1. Switch to the **Face Recognition** tab, camera already running.
2. Point at the volunteer. Badge should read **unknown**, single low tone.
3. Type their name in the enroll field, optionally an introduction.
4. Tap **Enroll** (not approve) — "this is exactly what happens when the
   system passively meets someone new. It remembers the face, but it's
   provisional."
5. Point at them again — badge flips to **seen**, double-tick tone,
   *"Known face, not approved yet."* No name spoken.
6. Go to the **People** list, tap **Approve** — "this is the caregiver step.
   A real deployment would gate this behind whoever's responsible for the
   user, not a button on a phone."
7. Point at them a third time — badge flips to **known**, chime, and a full
   spoken introduction using their name.

"Same face, same camera, three different system behaviors — because the
*trust level* changed, not the recognition. That's the whole design in one
sequence."

---

## 5. Anticipated questions

**"Is this actually running, or is it scripted?"**
Live — every score and match on screen comes from a real backend call
(InsightFace, running against whatever's actually enrolled right now).

**"What happens with bad lighting or a side angle?"**
Recall drops — that's a documented, expected finding, not a hidden flaw.
The project's calibration work specifically measures how much worse
recognition gets from an angled/head-mounted camera versus a straight-on
photo, and reports that drop rather than hiding it.

**"Could someone trick it by claiming to be someone else?"**
Not into a *name* — the system will never assert an identity for anyone who
hasn't been explicitly approved, no matter how confident the match. That's
the specific vector this design closes.
