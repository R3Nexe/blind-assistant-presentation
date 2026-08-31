# Components

**Stack:** Vanilla HTML + CSS + JS, single self-contained file. No framework, no build, no component library. All UI is hand-authored HTML with a `<style>` block using CSS custom properties. Font: monospace system stack (`ui-monospace, "SF Mono", "JetBrains Mono", Consolas`).

All markup and styles live in `prototype-app/index.html`. There is no shared component directory — "components" are CSS class patterns reused across the two panels.

## UI primitives (CSS class patterns)

### Setup buttons — `.setup button`
Ghost buttons (transparent bg, `--border` outline), uppercase, hover → cyan (`--rec`).
```css
.setup button{
  font-family:inherit; font-size:.85rem; text-transform:uppercase; letter-spacing:.03em;
  background:transparent; color:var(--text); border:1px solid var(--border); border-radius:6px;
  padding:.7rem 1.6rem; cursor:pointer;
}
.setup button:hover{ border-color:var(--rec); color:var(--rec); }
```

### Tab — `.tab` (`.tab.nav`, `.tab.rec`, `.active`)
Segmented control; a leading `.dot` colored via `currentColor`. Active nav tab = orange (`--nav`), active rec tab = cyan (`--rec`).
```css
.tab{ flex:1; font-size:.8rem; text-transform:uppercase; letter-spacing:.05em;
  background:var(--panel); color:var(--text-dim); border:1px solid var(--border);
  border-radius:8px; padding:.8rem 1rem; cursor:pointer; text-align:center;
  transition: border-color .15s, color .15s; }
.tab .dot{ display:inline-block; width:6px;height:6px;border-radius:50%; background:currentColor; margin-right:.5em; }
.tab.nav.active{ border-color:var(--nav); color:var(--nav); background: rgba(255,157,77,0.06); }
.tab.rec.active{ border-color:var(--rec); color:var(--rec); background: rgba(94,200,248,0.06); }
```

### Panel — `.panel` (`.panel.nav`, `.panel.rec`, `.active`)
Card container; only the active one is shown (`display:none` → `block`). Heading `h2` is tiny uppercase with a glowing `.dot`.
```css
.panel{ background:var(--panel); border:1px solid var(--border); border-radius:10px;
  padding:1.2rem 1.3rem; display:none; }
.panel.active{ display:block; }
.panel h2{ font-size:.7rem; letter-spacing:.12em; text-transform:uppercase;
  margin:0 0 .9rem; display:flex; align-items:center; gap:.5em; }
.panel.nav h2{ color:var(--nav); } .panel.rec h2{ color:var(--rec); }
.panel h2 .dot{ width:6px;height:6px;border-radius:50%; background:currentColor; box-shadow:0 0 6px currentColor; }
```

### Video frame — `.video-wrap` + `video` + `canvas.overlay`
Live camera feed with an absolutely-positioned transparent overlay canvas for bbox/zone marks.
```css
.video-wrap{ position:relative; border-radius:8px; overflow:hidden; border:1px solid var(--border); margin-bottom:1rem; background:#000; }
video, canvas.overlay{ display:block; width:100%; height:auto; }
canvas.overlay{ position:absolute; inset:0; width:100%; height:100%; }
```

### Readout row — `.readout` / `.row` (`.k` label, `.v` value)
Key/value stat rows separated by top borders. Value color inherits panel accent.
```css
.row{ display:flex; justify-content:space-between; border-top:1px solid var(--border); padding-top:.5rem; font-size:.875rem; }
.row .k{ color:var(--text-dim); } .row .v{ font-weight:600; }
.panel.nav .row .v{ color:var(--nav); } .panel.rec .row .v{ color:var(--rec); }
```

### Zone chips — `.zones` / `.zone` (`.active`)
Three equal Left/Center/Right proximity chips; active → orange highlight.
```css
.zone{ flex:1; text-align:center; padding:.5rem .3rem; border-radius:6px;
  border:1px solid var(--border); font-size:.7rem; letter-spacing:.06em;
  text-transform:uppercase; color:var(--text-faint); }
.zone.active{ border-color:var(--nav); color:var(--nav); background: rgba(255,157,77,0.08); }
```

### Status badge — `.badge` (`.unknown`, `.seen`, `.known`)
Pill for recognition state. unknown=faint, seen=amber, known=green.
```css
.badge{ display:inline-block; font-size:.7rem; letter-spacing:.08em; text-transform:uppercase;
  padding:.25em .6em; border-radius:999px; border:1px solid currentColor; margin-bottom:.9rem; }
.badge.unknown{ color:var(--text-faint); } .badge.seen{ color:var(--warn); } .badge.known{ color:var(--ok); }
```

### Enroll form — `.enroll`, `.enroll-row input`, `.enroll-actions button`
Text inputs + two action buttons (Enroll / Enroll+approve) with hover accents (amber / green).

### Gallery — `.gallery`, `.gallery-item`, `.approve-btn`, `.approved-tag`, `.mini-btn`
List of enrolled people with metadata and an approve action or an "approved" tag.

### Voice output log — `.log`, `.log-lines`, `.log-line` (`.new`)
Reverse-ordered feed of spoken lines with a faint timestamp `.t`; newest highlighted.
