# Extractable Components

Single-file vanilla HTML/CSS app with no framework or component system. "Components" are CSS class patterns, not exportable modules — there are no React/Vue components to extract as Superdesign DraftComponents.

Recommendation: **skip component extraction** for this project. Drafts should be authored as inline HTML using the class patterns documented in `components.md`, keeping the whole page in one draft (matching the real single-file architecture).

## Reusable patterns (inline, not extracted)

### Layout
- **TabBar** — `.tabs` > `.tab.nav` / `.tab.rec` segmented control. State: active tab.
- **Panel** — `.panel` card with tiny uppercase glowing-dot heading. State: active/visible.

### Basic
- **GhostButton** — `.setup button` / `.enroll-actions button`: transparent, outlined, uppercase, accent hover.
- **StatRow** — `.row` with `.k`/`.v` key/value.
- **StatusBadge** — `.badge` with `unknown`/`seen`/`known` variants.
- **ZoneChip** — `.zone` with active accent state.
- **VideoFrame** — `.video-wrap` + `video` + `canvas.overlay`.
- **FeedLine** — `.log-line` with timestamp `.t` and `.new` highlight.

All are simple enough to inline in drafts; none warrant `create-component`.
