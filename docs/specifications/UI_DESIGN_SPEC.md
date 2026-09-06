# UI Design Spec — `app/templates/speak.html`

Scope: the single-page Hindi ↔ Garhwali translator served at `app/templates/speak.html`.
Constraints: one self-contained HTML file, inline `<style>`, no frameworks, no build step,
no external requests except Google Fonts. Everything below is implementable by editing that
file's `:root` block, `<style>` and class names only — the existing IDs (`srcText`, `tgtText`,
`srcLang`, `tgtLang`, `go`, `rec`, `recLabel`, `swap`, `clear`, `asrSpin`, `mtSpin`,
`asrStatus`, `mtStatus`, `lat`) and JS class toggles (`.rec`, `.empty`, `.err`, `hidden`)
must keep working untouched.

---

## 1. Design direction

**Quiet field instrument, not a consumer product.** The page should read like a well-made
research tool: warm paper-neutral ground, a single restrained green accent used only for the
two things that commit an action (Translate, and the focus/active affordance), generous
whitespace, and typography doing nearly all the hierarchy work. No gradients, no shadows
beyond a single 1px hairline plus one very soft ambient shadow on the panels, no coloured
hero, no rounded-pill "AI" styling.

**The Devanagari is the product; the Latin is scaffolding.** The two panels are the only
places with large type. Everything else — labels, statuses, hints — sits at 12–14px in a
muted ink so the eye lands on the Hindi/Garhwali text first. Because Devanagari carries
shirorekha above and matras below the baseline, panel text gets `line-height: 1.75` and
`text-rendering: optimizeLegibility`, well above the 1.6 in the current file.

**Credibility over confidence.** This is unreviewed MT from a small, short-sentence corpus.
The caveat banner is therefore a permanent, calmly-styled part of the layout — a bordered
amber note with a small ⚠︎ glyph, not a dismissible toast and not a red alarm — and the
target panel is visually marked as *machine output* with a small `मशीनी अनुवाद · unreviewed`
caption in the panel footer. Nothing in the UI should imply the output is verified.

**Tone words:** calm, hairline, papery, legible, honest.

---

## 2. Colour tokens

All tokens are defined in the base `:root`. The dark block redefines the same names inside
`@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { … } }` — keep the
existing `:not([data-theme="light"])` guard so a future manual toggle still works.

### Light (base `:root`)

| Token | Light hex | Role |
|---|---|---|
| `--bg` | `#F4F2ED` | Page ground (warm paper) |
| `--surface` | `#FFFFFF` | Panel / card fill |
| `--surface-sunken` | `#FAF8F4` | Textarea well, output well |
| `--ink` | `#14120E` | Primary text, Devanagari body |
| `--muted` | `#5F5B52` | Subtitle, status, hint, labels |
| `--placeholder` | `#6E6A61` | Textarea placeholder, output empty-state |
| `--line` | `#DCD8CF` | Hairline dividers, panel border |
| `--line-strong` | `#8E8878` | Borders of interactive controls (select, secondary button) |
| `--accent` | `#15603F` | Primary button fill, active mic dot ring, spinner arc |
| `--accent-hover` | `#0F4F33` | Primary hover fill |
| `--accent-ink` | `#FFFFFF` | Text on `--accent` |
| `--accent-soft` | `#E7F0EA` | Accent-tinted background (focused select, active swap) |
| `--danger` | `#A3271B` | Error status text |
| `--rec` | `#B23025` | Recording dot / recording button border |
| `--rec-soft` | `#FBECEA` | Recording button background |
| `--warn-bg` | `#FBF4E2` | Caveat banner fill |
| `--warn-line` | `#E4D3A2` | Caveat banner border |
| `--warn-ink` | `#5A4413` | Caveat banner text |
| `--focus` | `#1B6FC4` | Focus ring (deliberately *not* the accent, so it reads on green too) |
| `--shadow` | `0 1px 2px rgba(20,18,14,.04), 0 8px 24px -12px rgba(20,18,14,.10)` | Panel ambient shadow |

### Dark (`prefers-color-scheme: dark`)

| Token | Dark hex |
|---|---|
| `--bg` | `#141617` |
| `--surface` | `#1D2022` |
| `--surface-sunken` | `#191C1E` |
| `--ink` | `#E8E5DE` |
| `--muted` | `#A09E96` |
| `--placeholder` | `#94928A` |
| `--line` | `#33373B` |
| `--line-strong` | `#6E747A` |
| `--accent` | `#4FB183` |
| `--accent-hover` | `#6FCB9E` |
| `--accent-ink` | `#0C1410` |
| `--accent-soft` | `#1B2C24` |
| `--danger` | `#F08B7C` |
| `--rec` | `#E86C5A` |
| `--rec-soft` | `#2A1C19` |
| `--warn-bg` | `#2A2517` |
| `--warn-line` | `#4B4227` |
| `--warn-ink` | `#EBD59E` |
| `--focus` | `#7FB6F2` |
| `--shadow` | `0 1px 2px rgba(0,0,0,.30), 0 8px 24px -12px rgba(0,0,0,.55)` |

### Measured contrast ratios

Targets: **AA 4.5:1** for all body/UI text, **AA 3:1** for large text (≥24px or ≥18.66px bold)
and for the borders of interactive controls / focus indicators. Measured (WCAG 2.1 formula):

| Pairing | Light | Dark | Requirement | Pass |
|---|---|---|---|---|
| `--ink` on `--bg` | 16.72 | 14.43 | 4.5 | AAA |
| `--ink` on `--surface` | 18.71 | 13.02 | 4.5 | AAA |
| `--muted` on `--surface` | 6.76 | 6.10 | 4.5 | AAA |
| `--muted` on `--bg` | 6.05 | 6.76 | 4.5 | AAA |
| `--placeholder` on `--surface` | 5.39 | 5.26 | 4.5 | AA |
| `--accent-ink` on `--accent` | 7.56 | 7.08 | 4.5 | AAA |
| `--accent` on `--surface` (spinner arc, links) | 7.56 | 7.25 | 3.0 | Pass |
| `--accent-hover` on `--surface` | 9.60 | 8.36 | 3.0 | Pass |
| `--danger` on `--surface` | 7.33 | 6.78 | 4.5 | AAA |
| `--danger` on `--bg` | 6.56 | 7.51 | 4.5 | AAA |
| `--rec` on `--surface` | 6.28 | ≥6.0 | 4.5 | AA |
| `--warn-ink` on `--warn-bg` | 8.43 | 10.57 | 4.5 | AAA |
| `--line-strong` on `--surface` | 3.53 | 3.47 | 3.0 (UI border) | Pass |
| `--line-strong` on `--bg` | 3.16 | 3.84 | 3.0 (UI border) | Pass |
| `--focus` on `--bg` | 4.56 | 8.54 | 3.0 (focus indicator) | Pass |
| `--line` on `--surface` | 1.42 | 1.37 | none — decorative hairline only | n/a |

`--line` is decorative: it is never the *only* signal for an interactive control. Every
control that must be discoverable (`select`, secondary `button`) uses `--line-strong`.

---

## 3. Typography

### Google Fonts (the only permitted external request)

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap">
```

- **Devanagari — `Noto Sans Devanagari`, weights 400 / 500 / 600 / 700.** Chosen over
  Mukta/Hind because it has the widest conjunct and nukta coverage (Garhwali orthography in
  this corpus uses `ळ`, `ऽ`, and nukta forms that Hind renders inconsistently), a true 600,
  and metrics that match Inter closely enough to mix inside one line — which matters, because
  every language label in this UI is literally `गढ़वळी · Garhwali`.
- **Latin — `Inter`, weights 400 / 500 / 600.** Neutral, excellent at 12–13px, has tabular
  figures (`font-variant-numeric: tabular-nums`) which the latency readout needs so the
  number doesn't jitter between `98 ms` and `1104 ms`.
- Total load: 2 families, 7 faces, `display=swap`. If the fonts fail (offline lab machine),
  the fallback stacks below still put a real Devanagari font on screen.

### Fallback stacks

```css
--font-latin: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto,
              "Helvetica Neue", Arial, sans-serif;
--font-deva:  "Noto Sans Devanagari", "Nirmala UI", "Kohinoor Devanagari",
              "Mangal", "Lohit Devanagari", "Noto Sans", sans-serif;
--font-ui:    "Inter", "Noto Sans Devanagari", -apple-system, BlinkMacSystemFont,
              "Segoe UI", Roboto, sans-serif;
--font-mono:  ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
```

`--font-ui` is the mixed stack for anything containing both scripts (h1, the `<option>`s,
the mic label). Inter first, Devanagari fallback second — the browser falls through per
glyph, so `बोलें · Speak` renders Noto for the Devanagari and Inter for the Latin.

`body { font-family: var(--font-ui); }`, then `textarea`, `.out`, and `#tgtText` override to
`var(--font-deva)`.

### Type scale

Set `html { font-size: 100%; }` and express sizes in `rem` so 200% browser zoom and OS text
scaling both work. `1rem = 16px`.

| Element | Size | Line-height | Weight | Letter-spacing | Family |
|---|---|---|---|---|---|
| `h1` | `1.375rem` / 22px | `1.35` | 600 | `-0.011em` | `--font-ui` |
| `.sub` (subtitle) | `0.8125rem` / 13px | `1.5` | 400 | `0` | `--font-ui` |
| `.note` (caveat) | `0.8125rem` / 13px | `1.55` | 400 (`<strong>` 600) | `0` | `--font-ui` |
| `select` (language) | `0.875rem` / 14px | `1.4` | 600 | `0` | `--font-ui` |
| `textarea` (source) | `1.25rem` / 20px | **`1.75`** | 400 | `0` | `--font-deva` |
| `.out` (target) | `1.25rem` / 20px | **`1.75`** | 400 | `0` | `--font-deva` |
| `.out.empty` | `1.0625rem` / 17px | `1.7` | 400 | `0` | `--font-deva` |
| `.status` | `0.78125rem` / 12.5px | `1.45` | 400 | `0.005em` | `--font-ui` |
| `#lat` (latency) | `0.75rem` / 12px | `1.4` | 500 | `0.02em` | `--font-mono`, `tabular-nums` |
| `.primary` button | `0.9375rem` / 15px | `1.2` | 600 | `0.005em` | `--font-ui` |
| secondary button | `0.875rem` / 14px | `1.2` | 500 | `0.005em` | `--font-ui` |
| `.mic` button label | `0.8125rem` / 13px | `1.2` | 500 | `0` | `--font-ui` |
| `.hint` | `0.75rem` / 12px | `1.5` | 400 | `0.005em` | `--font-latin` |
| `kbd` | `0.6875rem` / 11px | `1` | 500 | `0.02em` | `--font-mono` |
| `.panel-caption` (new, "मशीनी अनुवाद · unreviewed") | `0.6875rem` / 11px | `1.4` | 500 | `0.06em`, `text-transform: uppercase` on the Latin half only — apply uppercase to a nested `<span>`, never to the Devanagari | `--font-ui` |

Devanagari-specific rules on the two panel bodies:

```css
textarea, .out {
  font-family: var(--font-deva);
  line-height: 1.75;
  text-rendering: optimizeLegibility;
  font-feature-settings: "kern" 1, "liga" 1;
  font-variant-ligatures: common-ligatures;
  word-break: normal;
  overflow-wrap: anywhere;      /* keep from current file */
  hanging-punctuation: none;
}
```

Do **not** apply `letter-spacing` to Devanagari — positive tracking breaks the shirorekha
join and conjunct clusters. All letter-spacing values above are 0 for the Devanagari rows.

---

## 4. Spacing & geometry

- **Base unit: 4px.** Scale used: `4, 8, 12, 16, 20, 24, 32, 40`. Expose as
  `--s1:4px … --s8:40px` if you prefer; literals are fine at this size.
- **Max content width: `1120px`** (`--maxw`), centred, on `header`, `main`, and the actions
  row. Slightly narrower than the current 1140px so the 20px Devanagari doesn't run past a
  comfortable measure at desktop.
- **Page gutters:** `24px` desktop, `16px` below 640px.
- **Header:** `padding: 32px 0 0`; `h1` → `.sub` gap `4px`; header block → caveat gap `20px`.
- **Caveat → panels gap:** `20px`.
- **Panel padding:** `18px 20px 16px`. Below 860px: `16px 16px 14px`.
- **Panel min-height:** `320px` desktop, `220px` mobile (`min-height` not fixed height — the
  panels must grow at 200% zoom).
- **Panel header (`.ptop`):** `padding-bottom: 12px; margin-bottom: 14px;` divided by a
  `1px solid var(--line)` rule.
- **Column gap:** `16px`. Swap column width: `48px`.
- **`.bar` (status line):** `margin-top: 14px; min-height: 22px; gap: 8px;` — the fixed
  min-height is important so the layout does not jump when a status appears.
- **Actions row:** `margin-top: 22px; gap: 14px;`.
- **Border radii:** `--r-panel: 16px`, `--r-control: 10px`, `--r-small: 8px` (kbd, banner
  icon), `--r-pill: 999px` (swap button, recording dot).
- **Border widths:** hairline dividers and panel borders `1px`. Interactive control borders
  `1px`, becoming `1.5px` on `:hover` is *not* allowed (it shifts layout) — change colour
  instead. Focus ring is `2px` outline + `2px` offset, drawn outside the box so nothing
  reflows.

---

## 5. Component specs

Global: `*{box-sizing:border-box}`, and a single shared focus treatment:

```css
:where(a, button, select, textarea, [tabindex]):focus-visible {
  outline: 2px solid var(--focus);
  outline-offset: 2px;
  border-radius: inherit;
}
:where(button, select):focus:not(:focus-visible) { outline: none; }
```

Never remove the outline without a replacement. The current file's `select{outline:none}` must go.

### 5.1 Panel (`.panel`)

- Resting: `background: var(--surface); border: 1px solid var(--line); border-radius: 16px;
  box-shadow: var(--shadow); display:flex; flex-direction:column;`
- The source panel's `textarea` and the target panel's `.out` both sit in a **well**:
  `background: var(--surface-sunken); border-radius: 10px; padding: 12px 14px; flex: 1;`
  This is the one structural change from the current file and it is what makes the two
  panels read as "input" vs "output" rather than two identical cards.
- `:focus-within` (source panel only): `border-color: var(--line-strong);` — a soft
  indication of which panel is live. No colour flash.
- Target panel gets a footer caption row above `.bar`:
  `मशीनी अनुवाद · <span>unreviewed output</span>` in `--muted` at 11px.
- Target panel has no hover state — it is not interactive.

### 5.2 Language `<select>`

- Resting: `font: 600 0.875rem/1.4 var(--font-ui); color: var(--ink);
  background: var(--surface); border: 1px solid var(--line-strong); border-radius: 10px;
  padding: 7px 32px 7px 12px; cursor: pointer; appearance: none;`
- Chevron: inline SVG as a `background-image` **data URI** (no external request), 10×6px,
  positioned `right 12px center`, `stroke: currentColor`. Because `currentColor` cannot be
  used in a data URI, supply two data URIs — one dark-stroke, one light-stroke — and swap
  the `background-image` in the dark media block.
- `:hover` → `background: var(--accent-soft); border-color: var(--accent);`
- `:focus-visible` → shared 2px `--focus` ring; also `border-color: var(--accent)`.
- `:active` → `background: var(--accent-soft);`
- Disabled: not used. If ever needed, `opacity:.5; cursor:not-allowed`.
- Options: set `option { background: var(--surface); color: var(--ink); }` so the native
  dropdown doesn't render white-on-white in dark mode on Linux/Chromium.

### 5.3 Mic button (`#rec`, inside `.mic`)

A pill with a dot + label. Three states, all driven by the existing `.rec` class and
`disabled` attribute — do not add new JS hooks.

- **Idle:** `background: var(--surface); color: var(--ink);
  border: 1px solid var(--line-strong); border-radius: 999px; padding: 7px 14px 7px 11px;
  display:flex; align-items:center; gap:8px; font: 500 0.8125rem var(--font-ui);`
  The `.dot` is `9×9px`, `border-radius:999px`, `background: var(--line-strong)` — **grey
  when idle**, not red. The current file shows a red dot at rest, which reads as
  "already recording". This is the single most important fix in this component.
  Hover: `background: var(--accent-soft); border-color: var(--accent);`
  Active: `transform: translateY(1px);`
- **Recording (`.rec`):** `background: var(--rec-soft); border-color: var(--rec);
  color: var(--rec); font-weight: 600;` `.dot` → `background: var(--rec)` plus the pulse
  animation (§6). Label text is already swapped to `रोकें · Stop` by the JS.
  Hover while recording: `background: var(--rec-soft); border-color: var(--rec);
  filter: brightness(.97);`
  Add `aria-pressed` toggling in JS (`rec.setAttribute('aria-pressed', recording)`) so the
  state is not colour-only — this is a two-line JS addition and it is required for AA.
- **Disabled:** `opacity: .45; cursor: not-allowed; border-color: var(--line);` dot stays
  grey, no hover response. The accompanying `#asrStatus` explains *why* (already implemented).

### 5.4 Swap button (`#swap`)

- Desktop: `width: 40px; height: 40px; padding: 0; border-radius: 999px;
  background: var(--surface); border: 1px solid var(--line-strong); color: var(--muted);
  font-size: 17px; line-height: 1; display:grid; place-items:center;`
  Container `.swap` is `display:flex; align-items:center; justify-content:center;` so the
  button is vertically centred against the panels.
- Hover: `color: var(--accent); border-color: var(--accent);
  background: var(--accent-soft);`
- Active: `transform: rotate(180deg) scale(.94);` — a 180° flip on press is the one piece of
  delight in this UI and it directly describes what the button does.
- Focus-visible: shared ring.
- Disabled: not used.
- Below 860px it becomes a horizontal chip: `width:auto; height:auto; padding: 8px 18px;
  border-radius: 999px;` and gets a visible label — render the button content as
  `⇄ <span class="swap-label">भाषा बदलें</span>` where `.swap-label` is
  `display:none` at desktop and `display:inline` below 860px. Needs `aria-label="Swap languages"`
  regardless (the current `title` alone is not an accessible name).

### 5.5 Primary button (`.primary`, `#go`)

- Resting: `background: var(--accent); color: var(--accent-ink); border: 1px solid transparent;
  border-radius: 10px; padding: 11px 24px; font: 600 0.9375rem var(--font-ui);
  min-height: 44px;` (44px is the touch-target floor).
- Hover: `background: var(--accent-hover);`
- Active: `background: var(--accent-hover); transform: translateY(1px);`
- Focus-visible: shared 2px `--focus` outline at `2px` offset — visible against the green
  because `--focus` is blue, not a lighter green.
- **Disabled** (its initial state, and during an in-flight request):
  `background: transparent; color: var(--muted); border-color: var(--line-strong);
  opacity: 1; cursor: not-allowed;` — an outlined, ghosted button rather than a faded green
  one. A 45%-opacity green pill against warm paper drops below 3:1 and looks broken.
- **Busy:** while `#mtSpin` is visible, the button is disabled; do not also put a spinner
  inside it (the panel already has one) — but do swap its label to `अनुवाद हो रहा…`.

### 5.6 Secondary button (`#clear`)

- Resting: `background: transparent; color: var(--muted); border: 1px solid var(--line-strong);
  border-radius: 10px; padding: 10px 16px; font: 500 0.875rem var(--font-ui); min-height: 40px;`
- Hover: `color: var(--ink); border-color: var(--ink); background: var(--surface);`
- Active: `transform: translateY(1px);`
- Focus-visible: shared ring.
- Disabled: `opacity:.45; cursor:not-allowed;` (not currently used).

### 5.7 Status line (`.bar` / `.status`)

- Container `.bar`: `display:flex; align-items:flex-start; gap:8px; margin-top:14px;
  min-height: 22px;`
- Neutral `.status`: `color: var(--muted); font-size: .78125rem; line-height: 1.45;`
- Error `.status.err`: `color: var(--danger); font-weight: 500;` plus a leading `⚠︎` inserted
  via `.status.err::before { content: "⚠︎ "; }` so the error is not signalled by colour alone.
- Both `#asrStatus` and `#mtStatus` need `role="status"` and `aria-live="polite"` on the
  element (add to the HTML; no JS change — `textContent` assignment triggers the
  announcement). `#lat` should be `aria-live="off"`.
- Long errors wrap; the panel must not scroll horizontally.

### 5.8 Spinner (`.spin`)

- `width: 14px; height: 14px; border: 2px solid var(--line); border-top-color: var(--accent);
  border-radius: 999px; flex: none; margin-top: 3px;` (the `margin-top` optically aligns it
  to the first line of a `flex-start` status).
- Animation `spin .8s linear infinite`.
- Reduced motion: see §6 — becomes a pulsing dot.
- Keep `hidden` as the show/hide mechanism (JS already uses it); add
  `[hidden]{display:none!important}` because `.spin` sets `display` implicitly via flex.

### 5.9 Caveat banner (`.note`)

- Layout: `display: grid; grid-template-columns: 20px 1fr; gap: 10px; align-items: start;`
  with a `::before` containing `⚠︎` at `font-size: 14px; line-height: 1.5; color: var(--warn-ink);
  opacity: .8;`
- Box: `background: var(--warn-bg); border: 1px solid var(--warn-line);
  border-left: 3px solid var(--warn-line); border-radius: 10px; padding: 12px 14px;
  color: var(--warn-ink); font-size: .8125rem; line-height: 1.55;`
  The thicker left edge is the "not shouty but not ignorable" lever — it reads as a margin
  note. Do not use a saturated yellow fill, an icon circle, or a close button. It is
  permanent.
- `<strong>` inside → `font-weight: 600; color: var(--warn-ink);` (no colour change).
- Keep the existing copy. Add `role="note"`.

### 5.10 Output empty-state (`.out.empty`)

- Replace `opacity:.6` (which drops `--muted` below AA) with an explicit colour:
  `color: var(--placeholder); opacity: 1; font-style: normal;`
- Keep the Devanagari placeholder string `अनुवाद यहाँ दिखेगा…` but set it at 17px/1.7 so it
  is visibly *smaller* than real output — the size shift, not just the colour, is what tells
  the user nothing has been translated yet.
- Same treatment for `textarea::placeholder`: `color: var(--placeholder); opacity: 1;`
  (Firefox needs `opacity:1` explicitly.)
- The empty output well keeps `--surface-sunken` so the panel doesn't look broken when blank.

---

## 6. Motion

Everything is short and functional. No entrance animations, no layout transitions.

| What | Property | Duration | Easing |
|---|---|---|---|
| Button / select hover | `background-color, border-color, color` | `140ms` | `cubic-bezier(.2,0,.38,.9)` |
| Button press | `transform: translateY(1px)` | `70ms` | `ease-out` |
| Swap press | `transform: rotate(180deg) scale(.94)` | `220ms` | `cubic-bezier(.34,1.4,.64,1)` |
| Recording dot | `pulse` — `opacity 1→.35`, `scale 1→.7` | `1.1s` | `ease-in-out`, infinite |
| Spinner | `rotate 360deg` | `800ms` | `linear`, infinite |
| Output text appearing | `opacity 0→1` | `120ms` | `ease-out` — apply by toggling a `.fresh` class for one frame, or skip entirely; do **not** slide or scale translated text |

Reduced motion:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: .01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: .01ms !important;
    scroll-behavior: auto !important;
  }
  .rec .dot { animation: none; opacity: 1; }
  .spin {
    animation: none;
    border: 2px solid var(--accent);
    border-radius: 999px;
    opacity: .85;
  }
}
```

Note the deliberate override order: the blanket rule kills the spin, so the spinner is
redefined as a solid accent ring. Because a static ring conveys nothing on its own, the
*status text* ("Translating…", "Transcribing…") is what actually communicates progress —
which is why §5.7 requires `aria-live` on it. Never rely on the spinner alone.

---

## 7. Layout

### Desktop (≥ 861px)

```
┌──────────────── max-width 1120px, 24px gutters ────────────────┐
│ header      h1 / subtitle                                       │
│ .note       caveat banner (full width)                          │
│ .cols       grid-template-columns: 1fr 48px 1fr; gap: 16px;     │
│             align-items: stretch;                               │
│             [ source panel ] [ ⇄ ] [ target panel ]             │
│ .actions    flex, justify-content: center, gap: 14px,           │
│             [ Translate ] [ Clear ] [ keyboard hint ]           │
└─────────────────────────────────────────────────────────────────┘
```

- Panels are equal width and `stretch` to the taller of the two — keep this; the two
  Devanagari blocks must sit on the same baseline grid.
- The actions row is centred but the hint has `margin-left: 6px` and wraps to its own line
  below 720px (`flex-wrap: wrap`).

### Breakpoint: `max-width: 860px` (unchanged from the current file)

### Mobile (≤ 860px)

- `.cols { grid-template-columns: 1fr; gap: 12px; }`
- Order stays source → swap → target (DOM order; do not reorder with `order` — it breaks
  keyboard/tab sequence).
- `.swap { padding: 2px 0; }` and the swap button becomes the labelled chip from §5.4,
  full-width-centred, `min-height: 44px`.
- Panel `min-height: 220px`; the source textarea gets `min-height: 120px`.
- Gutters drop to 16px; header padding to `24px 0 0`.
- `.actions { flex-direction: column; align-items: stretch; }` with `.primary` and `#clear`
  full-width (`width: 100%`), and `.hint` centred below at `text-align: center`.
- Add a second breakpoint at `max-width: 480px`: panel body type drops to `1.125rem` / 18px
  (line-height stays `1.75`), and the `.hint` collapses to only
  `Ctrl+Space speak` (hide the Enter hints with a `.hint-desktop { display:none }` — the
  soft keyboard makes them irrelevant).

### 200% zoom

Nothing uses `px` heights on text containers, `.panel` uses `min-height` not `height`, and
`.bar`/`.actions` wrap. At 200% on a 1280px viewport the layout resolves to the ≤860px
stacked arrangement automatically — verify no horizontal scrollbar appears.

---

## 8. Two things to avoid

**1. Do not let the mic button's resting state look like it is recording.** The current file
paints `.dot` with `--rec` (red) at all times and only adds a pulse when `.rec` is applied,
so an idle page shows a static red dot next to "बोलें · Speak". At a glance — and especially
for a user who does not read the Latin label — that reads as a live microphone in a browser
tab, which is exactly the wrong thing to be ambiguous about. Idle dot is `--line-strong`
grey; red appears *only* together with the pulse, the `--rec-soft` fill, and
`aria-pressed="true"`.

**2. Do not style the target panel to look authoritative.** The temptation with a two-panel
translator is to make the output side feel finished — a tinted "result" background, a check
icon, a copy button with a success flourish, a larger or bolder rendering of the translation.
This model is fine-tuned on a median-4-word corpus and its output is unreviewed; visual
confidence would be a factual claim the system cannot back. Both panels use identical type
size, weight and colour for the Devanagari; the only asymmetry on the target side is the
*downgrading* signals — the `मशीनी अनुवाद · unreviewed` caption and the warnings status line.
Relatedly, never restyle the caveat banner into something dismissible or collapsed-by-default:
it is documentation of a known model limitation, not a notification.
