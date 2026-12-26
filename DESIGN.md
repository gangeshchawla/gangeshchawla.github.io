# Design rules for gangeshchawla.com

Set in December 2026. The aim: a look that is recognisably this site, years from now, and does not read as AI-made. Keep these rules unless there is a deliberate decision to change them.

## Colour: jamun

| Role | Hex | Use |
|---|---|---|
| Jamun | `#3B1F4A` | Header and hero band, essay title band, chart title bands, buttons, active tabs, chart bars |
| Soft pink | `#E07A9E` | The marker, used thinly: rules above numbers, link underlines in essays, the selected belief and its timer line, the current page in the menu, the reading-progress line |
| Light jamun (charts) | `#C8B5D4` | The second series in a chart |
| Jamun wash | `#F3F2F4` | Section bands (beliefs, email sign-up), cards, contents box |
| Ink | `#121B26` | Headings and body text on light pages; dark footer |
| Body grey | `#2F3842` | Paragraph text |
| Paper | `#FFFFFF` | Page background |

Jamun is the deep purple of the Indian jamun fruit. Keep it deep and flat: never brighten it toward violet, and never use it in gradients, which is an AI-design habit.

History: indigo (`#00416A`, then a brighter neel) was tried in December 2026 and dropped as too flat.

Avoid: electric blue (McKinsey owns `#2251FF`), green (BCG), red (Bain), teal (crowded in healthcare), cream backgrounds, terracotta, amber or turmeric accents (they read as Claude's own branding), bright violet.

## Layout signature

- The header and hero sit on solid jamun with white text. This is the site's recognisable opening; keep it.
- Essay pages open with the title, summary and byline on the same jamun band.
- "Four things I believe" moves to the next belief every 6.2 seconds while on screen, sliding in from the right, with a filling pink timer line; it runs on computers only (phones and tablets stay still and use the tabs and arrows), pauses while scrolled out of view or on keyboard focus, and stays still for readers who turn off motion.
- Essay section headings carry a short soft pink line above them; charts sit in a thin grey frame.
- Soft pink is never a fill or a background, only a thin line.

## Essay reading aids

- Essays with three or more sections get an automatic "In this essay" list built from the section headings (scripts/build.mjs).
- On wide screens the list sits beside the text and marks the current section in soft pink; a thin soft pink line at the top shows reading progress (assets/site.js).
- The opening paragraph is set slightly larger.

## Type: Mukta only

- Mukta by Ek Type, Mumbai (SIL Open Font License, self-hosted in `assets/fonts`).
- Weights: 400 body, 600 headings and numbers, 500 for the beliefs quote, 700 rarely.
- One typeface for everything. No serif display face, no italics (Mukta has none).
- Headlines are confident: hero 42 to 70px, essay title 36 to 56px.

## Shapes and details

- Corners: 4px on buttons, chips and inputs; 6px on cards and panels.
- No shadows, no hover lifts, no arrows inside buttons.
- Labels in sentence case, never all caps.
- Never colour or italicise one word or phrase of a headline.
- No arrows after link text ("Read it", "All essays"); arrows only on the back link, the carousel buttons and the external-link mark.
- No 01/02/03 numbering on things that are not a sequence (the beliefs tabs).
- Only the newest card on the homepage carries a label ("Latest"); never stamp "Featured" on every card.

## Line breaks

- Headings, summaries and short lines use balanced wrapping; paragraphs use "pretty" wrapping, so no line ends with a single word at any screen size. Older browsers get a non-breaking space between the last two words (assets/site.js).
- On phones, essay paragraphs hyphenate long words only, to keep the right edge even.
- Check with a width sweep (320, 390, 768, 1280, 1440px) before publishing layout changes.

## Charts

- Every chart and table has a legend above it, at least 21px in the 800px layout so it can be read on a phone. `make.py` stops with an error if one is missing.
- Make new charts with `scripts/charts/make.py` and `scripts/charts/shoot.py` so they match the existing ones: a jamun title band with white title, 800x600 layout, rendered at 1600x1200 webp.
- Footer line on every chart: a note on the left (for example "Indicative figures, rounded"), gangeshchawla.com on the right.

## Share images

- Essay cards are drawn by `scripts/og.py` in Mukta and jamun.
- The homepage image is `assets/og-image.jpg`: jamun panel, white Mukta headline, photo on the right.
