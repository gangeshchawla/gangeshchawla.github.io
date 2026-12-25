# Design rules for gangeshchawla.com

Set in December 2026. The aim: a look that is recognisably this site, years from now, and does not read as AI-made. Keep these rules unless there is a deliberate decision to change them.

## Colour: two indigos

| Role | Hex | Use |
|---|---|---|
| Deep indigo | `#00416A` | Buttons, active tabs, chart bars, links in navigation |
| Light indigo | `#7FAFC8` | The marker: rules above numbers, link underlines in essays, the rule under the share-image headline |
| Pale indigo (charts) | `#A9C9DA` | The second series in a chart |
| Indigo wash | `#EDF3F5` | Section bands, cards, chart panels |
| Ink | `#121B26` | Headings and body text on light pages; dark footer |
| Body grey | `#4A535D` | Paragraph text |
| Paper | `#FFFFFF` | Page background |

The deep indigo is the colour of real indigo dye, the word for which comes from the Greek *indikon*, "from India". It leans slightly green. Never swap it for violet "indigo" (`#6366F1` and friends), which is an AI-design default.

Avoid: electric blue (McKinsey owns `#2251FF`), green (BCG), red (Bain), cream backgrounds, terracotta or amber accents.

## Type: Mukta only

- Mukta by Ek Type, Mumbai (SIL Open Font License, self-hosted in `assets/fonts`).
- Weights: 400 body, 500 headings, 600 labels and essay subheads, 700 rarely.
- One typeface for everything. No serif display face, no italics (Mukta has none).
- Headlines stay modest: hero 38 to 58px, essay title 34 to 50px.

## Shapes and details

- Corners: 4px on buttons, chips and inputs; 6px on cards and panels.
- No shadows, no hover lifts, no arrows inside buttons.
- Labels in sentence case, never all caps.
- Never colour or italicise one word or phrase of a headline.

## Charts

- Every chart with more than one colour has a legend saying what each colour means.
- Make new charts with `scripts/charts/make.py` and `scripts/charts/shoot.py` so they match the existing ones (800x600 layout, rendered at 1600x1200 webp).
- Footer line on every chart: a note on the left (for example "Indicative figures, rounded"), gangeshchawla.com on the right.

## Share images

- Essay cards are drawn by `scripts/og.py` in Mukta and indigo.
- The homepage image is `assets/og-image.jpg`: deep indigo panel, white Mukta headline, photo on the right.
