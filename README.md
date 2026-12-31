# Paredez Assets

Original shared design assets for [Ad Paredez](https://paredez.dev/) and his software projects.

## Contents

- **Paredez Mono 0.010** — regular, fixed-width typeface. TTF for desktop, WOFF2 for the web, and the original drawing/build source.
- **Course mark** — editable SVG masters, raster exports, favicons, app icons and social previews.
- **Theme** — the monochrome palette and font definition used across Paredez projects.

## Web usage

Vendor the `fonts/` and `theme/` directories together, then load the stylesheet:

```html
<link rel="stylesheet" href="/assets/paredez/theme/paredez.css">
```

```css
body {
    background: var(--paredez-background);
    color: var(--paredez-foreground);
    font-family: var(--paredez-font);
}
```

Keep project-specific marks and layouts separate. Pin a revision or vendor the files rather than depending on GitHub raw URLs at runtime.

## Rebuild the font

From the repository root, install Python dependencies with `python -m pip install "fonttools[woff]" Pillow skia-pathops`. Create a fresh output directory and run `python fonts/paredez-mono/build.py <output-directory>`. Inspect the generated specimen before replacing the checked-in font files.

## Rights

Copyright 2026 Ad Paredez. See [NOTICE.md](NOTICE.md). Public visibility does not grant third-party rights to the brand.