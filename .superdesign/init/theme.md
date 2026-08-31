# Theme

## Part 1 — Compact token summary

Dark, technical/terminal aesthetic. Monospace type, low-chroma surfaces, semantic accent colors that map to app states (navigation=orange, recognition=cyan, ok=green, warn=amber, error=red).

**Colors (`:root`)**
| Token | Value | Use |
|-------|-------|-----|
| `--bg` | `#0b0d10` | page background (near-black) |
| `--panel` | `#12161b` | card / panel surface |
| `--border` | `#242b33` | hairline borders |
| `--text` | `#e9edf1` | primary text |
| `--text-dim` | `#8b96a3` | secondary text / labels |
| `--text-faint` | `#5b6572` | tertiary / muted |
| `--nav` | `#ff9d4d` | navigation accent (orange) |
| `--rec` | `#5ec8f8` | recognition accent (cyan) |
| `--ok` | `#59d68a` | success / known (green) |
| `--warn` | `#f2c14e` | warning / seen (amber) |
| `--err` | `#ff6b6b` | error (red) |

**Typography** — family `ui-monospace, "SF Mono", "JetBrains Mono", Consolas, monospace`. Sizes: h1 `1.5rem`; body/rows `.875rem`; controls `.7–.85rem`. Heavy use of `text-transform:uppercase` + `letter-spacing:.03–.12em` for labels. Weight 600 for values.

**Radius** — `4px` (mini controls), `6px` (buttons/chips/inputs), `8px` (tabs/video), `10px` (panels/log), `999px` (badges).

**Spacing** — rem-based; panel padding `1.2rem 1.3rem`; body padding `2rem 1.2rem 4rem`; gaps `.4–1.2rem`.

**Widths** — content column `max-width:560px`; wide rows (setup/tabs/log) `max-width:900px`; all centered.

**Effects** — glowing dots via `box-shadow:0 0 6px currentColor`; tinted active backgrounds using low-alpha accent rgba (e.g. `rgba(255,157,77,0.06)`).

## Part 2 — Raw source

CSS variables (from `prototype-app/index.html` `<style>`):
```css
:root{
  --bg:#0b0d10; --panel:#12161b; --border:#242b33;
  --text:#e9edf1; --text-dim:#8b96a3; --text-faint:#5b6572;
  --nav:#ff9d4d; --rec:#5ec8f8; --ok:#59d68a; --warn:#f2c14e; --err:#ff6b6b;
}
*{box-sizing:border-box;}
body{ margin:0; background:var(--bg); color:var(--text);
  font-family: ui-monospace, "SF Mono", "JetBrains Mono", Consolas, monospace;
  padding: 2rem 1.2rem 4rem; }
```
No Tailwind, no external CSS, no theme provider — the `<style>` block in `index.html` is the entire design system source.
