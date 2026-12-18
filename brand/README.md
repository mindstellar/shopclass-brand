# ShopClass brand assets (SVG)

All assets are pure vector, self-contained (no font dependencies — wordmarks and
labels are converted to outlines), and safe to scale to any size.

| File | Use |
|---|---|
| `shopclass-logo.svg` | Primary large logo (icon + wordmark) |
| `shopclass-logo-compact.svg` | Short logo for nav headers / GitHub readme |
| `shopclass-icon.svg` | Mark only, transparent background |
| `shopclass-logo-mono.svg` | Primary logo, monochrome all-navy (single-color contexts) |
| `shopclass-logo-compact-mono.svg` | Short logo, monochrome all-navy |
| `shopclass-icon-mono.svg` | Mark only, monochrome all-navy |
| `shopclass-logo-dark.svg` | Primary logo for dark grounds: off-white and teal. Use on navy or darker grounds |
| `shopclass-logo-compact-dark.svg` | Short logo for dark grounds |
| `shopclass-icon-dark.svg` | Mark only, for dark grounds |
| `shopclass-board.svg` | 1920x1080 brand-guidelines board (all four sections) |

## png/

Transparent PNG exports of the SVGs above, for places that can't use SVG.

| File | Size |
|---|---|
| `shopclass-logo{,-mono,-dark}@{1,2,4}x.png` | 613x120, 1226x240, 2452x480 |
| `shopclass-logo-compact{,-mono,-dark}@{1,2,4}x.png` | 434x88, 868x176, 1736x352 |
| `shopclass-icon{,-mono,-dark}-{256,512,1024}.png` | Square, mark only |
| `shopclass-board.png` | 1920x1080 brand board |

## favicon/

| File | Use |
|---|---|
| `shopclass-favicon.svg` | SVG favicon — navy field, teal mark |
| `favicon.ico` | Multi-size icon (16 + 32 + 48) for `<link rel="icon">` / Windows |
| `favicon-{16,32,48,64,128}.png` | Transparent PNGs, browser & UI sizes |
| `favicon-180.png` | Apple touch icon (`apple-touch-icon`) |
| `favicon-{192,256,512}.png` | PWA / Android icons |
| `favicon-maskable-512.png` | Full-bleed maskable icon (mark inside the 80% safe zone) |
| `site.webmanifest` | Web app manifest wired to the icons above |

Deploy the `favicon/` folder at the site root (paths in the manifest assume
`/favicon/...`) and add:

```html
<link rel="icon" href="/favicon/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon/shopclass-favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/favicon/favicon-180.png">
<link rel="manifest" href="/favicon/site.webmanifest">
```

## Palette

- Deep Navy `#0F2742`
- Teal `#12A6A0`
- Warm Off-White `#F7F5F1`
- Slate Gray `#435466`
- Coral accent `#FF6B4A`

## Typography

- Headings / wordmark: **Manrope ExtraBold (800)** — SIL Open Font License
- Body: **Inter Regular/Medium** — SIL Open Font License

Both fonts are OFL-licensed, so embedding their outlines in these logos is
permitted, including commercial use.
