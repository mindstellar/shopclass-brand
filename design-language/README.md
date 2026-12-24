# ShopClass design language

The rules that make ShopClass pages, themes and docs look like one product. Taken from what
the mindstellar.com redesign really built, then cut down to fixed scales.

Open `index.html` in a browser to see every rule live.

Files:

| File | What it is |
|---|---|
| `index.html` | The specimen: every rule below, every token and every icon, shown live. Built, do not edit |
| `tools/specimen.html` | The specimen's source |
| `tokens.css` | All values as CSS variables, plus the brand shapes |
| `icons/` | The icon pack: `sprite.svg`, `icons.css`, and single files in `line/` and `sign/` |
| `tools/build_icons.py` | Builds the icon pack and `index.html` from one source |
| `tools/icon_check.py` | The checks the build runs on every icon |
| `tools/contrast_check.py` | Checks every text and background pair of the roles, in light and dark |

A site that uses this copies `tokens.css`, `icons/` and the fonts as they are. It types no colour,
font size, line height, letter spacing, radius, shadow, duration or easing of its own: if a page
needs a value that is not here, add the token here first.

## 1. Idea

ShopClass is a shop you own. The look comes from the four parts of the mark: the **awning**
(a shop), the **price tag** (selling), the **map pin** (a place) and the **chat bubble**
(people talking). Every shape in the system is one of these four, or the line they are drawn with.

Three rules hold it together:

1. **Show the real thing.** Real screenshots, real code, real numbers. No mock dashboards, no stock photos.
2. **Nothing is hidden.** "Show how it's made" can turn any part of the page over to its source.
3. **Plain and warm.** Short words, calm layout, one bright accent used rarely.

## 2. The logo

The logo is CC BY-ND. Never recolour it, cut it up, stretch it, or rebuild it.
Use the files in [`../brand/`](../brand) as they are. On navy, use the favicon tile or the
mono logo on off-white. The icon pack draws its own shapes; it never reuses logo parts.

## 3. Colour

| Name | Token | Hex | Use | Never |
|---|---|---|---|---|
| Navy | `--sc-navy` | `#0F2742` | Text, buttons, dark bands, outlines | |
| Navy raised | `--sc-navy-raised` | `#213B53` | A panel on navy; the text of a blog post | |
| Deep navy | `--sc-navy-deep` | `#0A1C31` | Code face, a command line on navy | |
| Teal | `--sc-teal` | `#12A6A0` | Marks, icon bodies, underlines, chart bars, fills | Body text on light (2.8:1) |
| Teal ink | `--sc-teal-ink` | `#0D716D` | Teal text on light (5.4:1) | Fills |
| Teal wash | `--sc-teal-wash` | `#E3F3EF` | Tinted bands, hover ground, inline code | |
| Off-white | `--sc-off-white` | `#F7F5F1` | Page ground, text on navy | |
| White | `--sc-white` | `#FFFFFF` | Cards, screenshots, the home footer | Page ground |
| Slate | `--sc-slate` | `#435466` | Paragraph text (7.2:1) | Headings |
| Line | `--sc-line` | `#D9DDDC` | Rules and borders | Text |
| Mist | `--sc-mist` | `#91A3AA` | Neutral data only | Text |
| Coral | `--sc-coral` | `#FF6B4A` | One mark per view: "here", "new", "you" | Text, buttons, large areas |

Components use the roles, not the primitives:

| Role | Is | For |
|---|---|---|
| `--ground` | off-white | The page |
| `--surface` | white | Cards, frames' screenshots, the home footer |
| `--ink` | navy | Headings, links, UI text |
| `--ink-soft` | slate | Paragraphs, meta, captions |
| `--ink-read` | navy raised | Running text of a blog post |
| `--rule` | line | Rules and borders |
| `--accent` / `--accent-text` | teal / teal ink | Marks and fills / teal words on light |
| `--on-accent` | navy | Text on a teal fill, in both modes |
| `--wash` | teal wash | Tinted bands, hover |
| `--dark`, `--on-dark`, `--on-dark-soft` | navy, off-white, off-white at 74% | Dark bands and their text |
| `--signal` | coral | The one "here" mark |
| `--focus` | navy | Focus ring, 3 px, offset 4 px |

Pairs that pass:

- Navy on off-white 13.9:1.
- Off-white on navy 13.9:1.
- Navy on teal 5.0:1, so a teal button has **navy** text.
- White on teal is 3.0:1. It fails, so it is not allowed.

Use about 80% off-white and white with 15% navy in light mode. In dark mode, use about
80% deep navy and navy with 15% off-white. Allow about 4% for teal and up to 1% for a
single coral mark per screen.
Mixes such as a rule on navy are `color-mix()` of two tokens, never a new hex.

### Dark mode

Light is the default. A page goes dark in two ways:

1. `html[data-theme="dark"]`: the visitor chose dark. Store the choice in localStorage
   `shopclass.theme` (`light` or `dark`; no key means "follow the system") and set the attribute
   from a small inline script in `<head>`, before the page paints.
2. No `data-theme` at all: the page follows `prefers-color-scheme`. This is the no-JavaScript path.

`html[data-theme="light"]` keeps light even on a dark system. Only the roles change; primitives keep
their values, so a page that uses roles needs no dark rules of its own.

| Role | Dark value |
|---|---|
| `--ground` | deep navy |
| `--surface` | navy |
| `--ink` | off-white |
| `--ink-soft` | off-white 72%, navy 28% |
| `--ink-read` | off-white 86%, navy 14% |
| `--rule` | off-white 16%, navy 84% |
| `--accent` | teal |
| `--accent-text` | teal 70%, off-white 30% (7.7:1 on the ground) |
| `--on-accent` | navy |
| `--wash` | teal 16%, deep navy 84% |
| `--dark` | navy raised: a dark band becomes a raised panel, so it still stands out |
| `--on-dark`, `--on-dark-soft` | off-white, off-white at 74% |
| `--signal` | coral |
| `--focus` | off-white |

Shadows turn to black at higher strength, and `color-scheme: dark` is set so form controls and
scroll bars follow.

Rules:

- Every text pair passes 4.5:1, and large text and UI 3:1. `tools/contrast_check.py` checks every
  role pair in both modes.
- Text on a teal fill is `--on-accent` (navy) in both modes. Never `--ink` on teal: in dark it is off-white, 2.8:1.
- A button or pill filled with `--ink` takes `--ground` text, which flips with it. Not `--on-dark`.
- Teal words use `--accent-text`. In dark that is a lighter teal; plain teal is for marks and fills only.
- Coral rules do not change: once per screen, never text.
- Screenshots stay as captured, in light. Their frames keep the dark awning and caption bar.
- The logo is never recoloured by hand. On navy or darker grounds use the official dark files (`brand/*-dark.svg`): off-white and teal.
- Icons: two-tone turns to off-white lines, a teal body and navy details; one colour stays the text
  colour; "on navy" does not change.
- Shapes: the scalloped edge, cap rule and bubble follow the roles. `.sc-awning.is-light` stays teal
  and off-white.
- Use a role, not a primitive, wherever the colour should flip. A primitive stays the same in both modes.

### Code

Blog code follows the page. Docs use a deep navy frame in both modes.
Set `color-scheme: dark` on a fixed dark box or `color-scheme: light` on a fixed
light box. The same `light-dark()` roles work in either box.

| Role | Light | Dark |
|---|---|---|
| `--code-bg` | White | Deep navy |
| `--code-text` | Navy | Off-white |
| `--code-keyword` | Teal ink | `#60D6CA` |
| `--code-string` | `#795013` | `#F5D38A` |
| `--code-number` | `#6D459B` | `#C9ACFF` |
| `--code-function` | `#1F5597` | `#8EC7FF` |
| `--code-type` | `#594087` | `#D3BFFA` |
| `--code-variable` | `#264966` | `#BDDAF3` |
| `--code-comment` | Slate | `#A8B9C9` |
| `--code-punct` | Slate | `#B2C3D5` |
| `--code-added` | `#076356` | `#82E2C8` |
| `--code-added-bg` | `#E2F4ED` | `#103937` |
| `--code-removed` | `#684083` | `#E0B9F4` |
| `--code-removed-bg` | `#F5EFFB` | `#302B4D` |
| `--code-mark-bg` | Teal wash | `#163C50` |

Keep gold, violet and blue inside code. Keywords stay teal. Never use coral
for text. Keep the plus and minus signs in diffs so colour is optional.
Every foreground must reach 4.5:1 on the box, a marked line and both diff
backgrounds. Run `python3 tools/contrast_check.py` after changing a role.

## 4. Type

Manrope 800 for headings, Inter for everything else, system mono for code.

| Token | Size | For |
|---|---|---|
| `--head-hero` | 56 to 83 px | The home hero line, once (`--head-hero-phone` 41 to 65 on a phone) |
| `--head-xl` | 46 to 78 px | h1, once per page |
| `--head-title` | 42 to 64 px | A post title, the market and chapter openers |
| `--head-lg` | 33 to 50 px | h2, section titles |
| `--head-ml` | 28 to 39 px | Blog story titles, h2 inside a post |
| `--head-md` | 24 to 31 px | h3 |
| `--head-ms` | 22 to 28 px | Chapter and related-post titles |
| `--head-sm` | 20 to 24 px | h4, card titles |
| `--head-phone` | 31 to 42 px | Big titles on a phone |
| `--head-phone-sm` | 26 px | Story titles on a phone |
| `--head-card` | 23 px | Card titles and chart captions at a fixed size |
| `--head-xs` | 20 px | Small titles, chart figures, the first paragraph of a post |
| `--text-lead` | 17 to 20 px | The hero lead, once |
| `--text-lg` | 17 to 19 px | Reading body on marketing pages |
| `--text-card` | 16 to 18 px | Body text inside a chapter or card |
| `--text-read` | 18 px | A blog post, a page lead |
| `--text-body` | 17 px | Card body; a post on a phone |
| `--text-md` | 16 px | UI body, buttons |
| `--text-ui` | 15 px | Dense lists, header and footer links, filter tabs |
| `--text-sm` | 14 px | Labels, tables, small links, the footer |
| `--text-label` | 13 px | Tab labels and card meta on a phone |
| `--text-xs` | 12 px | Captions, meta, chart labels |
| `--text-code` | 0.9em | Code, relative to its line |

Line height: `--leading-flat` 1 (one-line figures), `--leading-display` 1.05, `--leading-head` 1.13,
`--leading-title` 1.2 (card titles), `--leading-ui` 1.4, `--leading-body` 1.55 (short paragraphs),
`--leading-read` 1.65, `--leading-post` 1.75 (a post on a wide screen), `--leading-tab` 2 (text tabs).

Letter spacing: `--track-hero` -0.048em, `--track-display` -0.04em, `--track-head` -0.035em,
`--track-title` -0.025em, `--track-ui` -0.01em, `--track-caps` 0.035em (small capitals only).

- Manrope is only for headings and only at 800. Inter carries everything else.
- Inter weights: 400 for reading, 500 for UI, 600 for links and buttons, 700 for emphasis.
- Mono is only for code, commands, hashes and file paths. It is never decoration.
- Reading lines stop at `--measure` (68ch); a lead story's summary at `--measure-wide` (75ch), text
  beside a picture at `--measure-short` (50ch), a page lead at `--measure-lead` (37em).
  Headings use `text-wrap: balance` or `pretty`.
- A heading ends with a full stop when it is a sentence ("A listing form for each category."). A label does not ("Code contributors").
  On index pages the full stop is teal ink.
- No small label above a heading. The heading says it.

**Text colour.** Headings are navy. Paragraphs are slate (`--ink-soft`). A blog post's running
text is navy raised (`--ink-read`): softer than headings, darker than slate. On navy, paragraphs
are `--on-dark-soft`.

**Links.** Navy, Inter 600, a `--stroke` (1.5 px) teal underline at 0.22em. On hover the
underline turns the text colour and `--stroke-bold` (2 px). On navy the link is off-white with the
same teal underline. Filter tabs are plain text with a `--cap` (3 px) teal underline when active.

## 5. Space and layout

- Base unit 4 px. Steps: 4, 8, 12, 16, 24, 32, 48, 64, 96 (`--space-1` to `--space-9`).
- Between sections: `--section`, 54 to 90 px.
- Content width: `--page`, 1280 px, with a gutter of 5.5% each side. Wide pages fill it: title
  left, content right; they do not sit in a narrow column.
- Inside a group, use small steps. Between groups, jump at least two steps.
- There is more space above a heading than below it.
- Breakpoints: 700 px (phone) and 850 px (tablet) are the main ones; the header and hero also
  step at 990 and 1160. Layouts collapse to one column at 850.

## 6. Shapes

These are the brand's own forms. Use them; do not invent others.

| Shape | Where | Rule |
|---|---|---|
| **Awning** | Top edge of a screenshot frame, the hero, a shop card | Scallops hanging from a band, like the mark. On a navy frame, teal and off-white (`.sc-awning.is-light`). |
| **Large awning** | Tour frames, theme and plugin cards, the market item frame | Eight big half circles under a teal band (`.is-fixed`, 8 spans). |
| **Band edge** | Where one band meets the next | The band above hangs into the one below: a canopy of 18 scallops (`.canopy`, coloured with the upper band) or a scalloped edge (`.sc-edge`, `--edge` set to the upper band). At most one between two bands; not on every band. |
| **Cap rule** | Top edge of a board cell, card, chart group, table head or warning | `--cap`, 3 px, teal (or the category's colour; coral for a caution note). |
| **Price tag** | A version number or a price that is the point of the section | Navy tag, teal ring. Once per page. |
| **Speech bubble** | Quotes, people, chat, contributors | Big round corners with one sharp corner toward the speaker. |
| **Pin** | Places, "you are here" | The only shape allowed to be coral. |

**Frame.** Navy, radius 24, an awning on top, the screenshot on white inside, and a caption bar
under it with the shot's name ("Enlarge", "Desktop", "Mobile") and the expand icon. The whole bar
opens the image. The image keeps its `width` and `height` (no layout shift) and gets
`height: auto`, so it never stretches. Grid items holding images get `min-width: 0`.

Corners: `--radius-sm` 6, `--radius-md` 12, `--radius-lg` 16, `--radius-xl` 24, `--radius-stage`
18 to 31 (a full-width dark stage), the bubble and pill. Buttons and cards use 16, frames 24.

Lines: `--stroke` 1.5 px (hairlines, link underline), `--stroke-bold` 2 px (hover underline, the
active docs link bar), `--cap` 3 px.

Depth: `--shadow-soft`, `--shadow-lift`, and `--shadow-header`, a faint shade under the sticky
header once the page scrolls. No hard offset shadows, no glow, no glass.

**Footer.** One footer, two variants. On inner pages it sits on off-white, links at `--text-ui`,
the bottom line at `--text-sm` above a hairline. On the home page it is the compact white variant
(`--surface`), with tighter rows. Docs use the docs footer. "GPLv3" is the only underlined link in
the bottom line; the rest of the sentence is plain.

## 7. Icons

Two icon families, both drawn on the mark's rule: **the stroke is 1/12 of the grid**, with round ends and round joins. A third family, spots, holds the larger story drawings.

| Family | Grid | Stroke | For |
|---|---|---|---|
| Line | 24 | 2 | Actions, navigation, small labels |
| Sign | 48 | 4 | Features, section marks, empty states |
| Spot | 168 x 128 | 5.4 | One drawing per blog story, shown large in lists (`<svg class="icon spot">`) |

Each icon has three tones. **One class on the `<svg>` switches them**:

```html
<svg class="icon"><use href="icons/sprite.svg#sign-cart"/></svg>              <!-- two-tone -->
<svg class="icon mono"><use href="icons/sprite.svg#sign-cart"/></svg>         <!-- one colour -->
<svg class="icon invert"><use href="icons/sprite.svg#sign-cart"/></svg>       <!-- on navy -->
<svg class="icon sign"><use href="icons/sprite.svg#sign-cart"/></svg>         <!-- sign size -->
```

- **Two-tone:** navy lines; teal for the line icon's key part and the sign's body; off-white details; coral only for "new" (the dot of "alert") and "here" (the pin of "area", "pin", "places"). Spots may carry one coral part: the pin on the map, the gauge's needle, the pencil that changes the theme.
- **One colour:** the text colour. A body keeps its outline; a detail on it stays as a line or a dot, so the icon keeps its meaning. Use it inside text, buttons and dense UI.
- **On navy:** off-white lines, navy details.
- **Dark mode** uses off-white outlines and navy details automatically. The specimen offers **On light** to preview the light theme. On a light page, **On navy** shows the `.invert` class on a navy panel.

Drawing rules for new icons:

1. Live area: ink stays 1/16 of the grid in from each edge (1.5 on the 24 grid, 3 on the 48 grid).
2. Corners inside an icon use radius 1 to 3 on the 24 grid.
3. A sign has a teal body. In light mode, use navy outlines and off-white details. In dark mode, use off-white outlines and navy details. A line icon has one teal part; plain controls (chevrons, close, menu, plus, minus, play, pause) stay one colour.
4. No text inside icons. No brand logos of other companies.
5. A part that sits over another gets a halo (`{h}`), as in `file-tag` and `places`.
6. Add the icon to `tools/build_icons.py` and run it. The build stops if a detail drops out in one colour, a colour is off the list for its tone, a sign has no teal (or a line icon no teal part), or ink leaves the live area. Then look at all three tones.

A page can recolour a sign's parts through its custom properties (`--icon-body`, `--icon-detail`, `--icon-detail-line`), for example a navy tag body with teal stripes, or an off-white chat bubble.

Pack today: 73 line icons, 58 signs, 10 spots. The specimen shows the line icons and signs, in all three tones.

Every icon on a page comes from the pack. The only drawings outside it are the hero stage and the
tour signs, which animate pack drawings.

## 8. Motion

| Token | Value | Use |
|---|---|---|
| `--dur-xs` | 160 ms | Fades of secondary parts, hover |
| `--dur-s` | 280 ms | Small objects |
| `--dur-m` | 440 ms | Cards, a sign arriving |
| `--dur-l` | 720 ms | Morphs, a map opening, a sign swinging |
| `--ease-out` | `cubic-bezier(.22,1,.36,1)` | Arrivals |
| `--ease-in-out` | `cubic-bezier(.65,0,.35,1)` | Morphs and moves |
| `--ease-pop` | `cubic-bezier(.34,1.45,.64,1)` | Small objects landing (tag, pin, badge, tick) |

- One looping moment on the site: the home hero. It has a pause button and stops when it is off screen.
- Small signs play once as they scroll into view, then hold. Nothing else moves except hover.
- Nothing moves slower than 900 ms. Staggers are 70 ms.
- A finished state holds at least 1.4 s before it changes.
- Text arrives by typing or a short rise, never by scaling.
- Reduced motion: everything is still. The hero shows its finished frame, signs show at rest,
  hover transitions are off. Without JavaScript the page shows the same still state.
- Scripts read durations and easings from the tokens (`getComputedStyle`), not their own numbers.

## 9. Components

Shown live in the specimen.

- **Button.** 52 px tall on pages (44 px in dense UI), radius 16, Inter 600.
  - Primary: navy with off-white text.
  - Accent: teal with navy text.
  - Quiet: an outline in the rule colour.
  - Hover swaps navy and teal. One primary button per view.
- **Link.** See Type. An arrow icon follows when the link goes on to another page; the "out" arrow marks another site.
- **Screenshot frame.** See Shapes.
- **Feature block.** A sign at 3x, an h2 sentence, two short paragraphs, real screenshots in a frame. Blocks alternate sides. Never a grid of same-size icon cards.
- **Bar chart.** One shared track for every bar, so lengths compare. ShopClass navy, the next teal, the baseline mist. The number sits at the end of the bar.
- **Code face.** Use the dark code box. Use `--code-comment` for line numbers and `--code-mark-bg` for the key line. Link to the exact line in the source.
- **Tabs and chips.** Pills in the UI. Active is teal with navy text and `aria-pressed="true"`.
  Index filters (blog, market) are text tabs with a teal cap underline instead.

## 10. Voice

- Short sentences. Lead with the point.
- Say what the reader can do: "Search inside an area of the map", not "Powerful geo-search capabilities".
- Name the real place: "Users → Settings".
- Numbers are real and dated. If we did not measure it, we do not say it.
- No em dashes. No hype words. No small label above a heading.

## 11. Licence

The design language (rules, tokens, icons and tools in this folder) is [MIT](LICENSE).
The logo and mark stay [CC BY-ND 4.0](../brand/LICENSE). Manrope and Inter are under the
SIL Open Font License 1.1 (see `assets/`). The screenshot in `assets/` shows ShopClass itself.

## 12. Rebuild

```bash
python3 tools/build_icons.py    # checks every icon, then writes icons/, the sprite and index.html
python3 tools/contrast_check.py # checks every role pair in light and dark
```

Edit icons in `tools/build_icons.py` and the specimen in `tools/specimen.html`. Do not edit
`index.html` or `icons/` by hand; the build overwrites them. The specimen's token table is read
from `tokens.css` on each build, and its icon grids from the pack, so both always list every token
and every icon.
