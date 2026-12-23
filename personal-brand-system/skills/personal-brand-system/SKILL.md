---
name: personal-brand-system
description: Builds a complete personal branding system from someone's own photo or logo and fonts - colours taken from the image, 6 or 7 fonts with clear jobs, reaction cutouts, social banners, a PDF guide and a Markdown guide. Use when someone wants a personal brand, brand kit, brand guide, or design system for themselves as a creator, freelancer or founder.
---

# Personal brand system

Turn one photo or logo, plus optional fonts and reaction photos, into a brand kit that the person can use the same day.

Reply in the person's language. Keep messages short. Never invent facts about them: the banner line, job and links come from their words, and anything you draft is labelled as a draft.

## Setup

Run scripts from this skill's folder and write results to the working folder. If a package is missing:

    pip install --break-system-packages pillow numpy scikit-learn fonttools brotli opencv-python-headless onnxruntime pymatting playwright

`cutout.py` downloads its model from GitHub once. If that is blocked, say so and ask for photos with a transparent background, or use the photos in plain frames.

## 0. Collect

Look at everything attached before asking anything. You need:

- A logo or portrait. Required: without one, ask for it.
- The name exactly as it should appear, in each script they use.
- What they make, in one line.
- Fonts (optional; a zip is fine), reaction photos (optional) and the platforms they use.

Ask at most three short questions, in one message, and only for what is missing and changes the result. One is always worth asking if they have not said it: **the style**.

| Style | What it means |
|---|---|
| Flat (default) | Solid colour blocks, no shadows, strokes or gradients |
| Neo-brutalist | Thick outlines, hard offset shadows, tilt |
| Minimal | Much empty space, small type, one accent |
| Editorial | Serif titles, large photos, thin rules |

If nobody can answer, use Flat and say so. Do not mix styles. When the person later removes something, such as shadows, remove it from every file, token and rule, not only from the pictures.

## 1. Colours

    python3 scripts/extract_colors.py PHOTO --k 9 --out colors.json

It returns real pixels, where each one sits in the image, its share, and the contrast of every pair. Choose six and give each a role: main, dark, light, background 2, background 3 and accent. If the person already has brand colours, keep them exactly and use the script only to check them.

- Name each colour after what it is, and say where it came from (jacket, wall, hair).
- Text needs 4.5:1 contrast, or 3:1 at 24px and above. Write the failing pairs into the guide as "never do this".
- For a photo, the accent is often a small area. Do not pick only the largest clusters.

## 2. Fonts

    python3 scripts/font_check.py FONT_FOLDER

It lists each font's family, weight, scripts covered and any licence text beside it. Choose 6 or 7, and give each exactly one job:

logo name, main title, section titles and banners, body text, article titles, buttons and menu, quotes and notes.

- If the person gave fewer fonts, fill the gaps from Google Fonts. One font may do two jobs when they want fewer.
- Check that every font covers the scripts it is used for. If a title font has no Latin letters, name the font that takes over for English.
- Do not use a font whose licence is unknown or not free when the brand will sell something. Leave it out, tell the person why, and name the replacement.
- Never modify a font file whose licence forbids it.
- Render Arabic at the real weight and look at it: marks such as the shadda can merge at Black weight.
- In any single design, use two or three of the fonts.

## 3. Reactions and cutouts

    python3 scripts/cutout.py OUT_FOLDER photo1.jpg photo2.jpg

It writes transparent PNGs and `sheet.jpg`. Look at the sheet. If dark clothes are missing, run that photo again with `--keep-dark`. If a hand or hair is missing, fix it before going on.

- Name each file by its meaning (`shocked`, `thinking`, `key-point`), and write one line on when to use it.
- Never change the face, body or clothes, and never flip the photo.
- Do not place a cutout on a colour close to the clothes: navy on navy disappears.
- If the photo was cropped through an arm, put that cut against the edge of a colour block or the canvas.

## 4. Banners

Read `references/social-sizes.md` for sizes and safe areas. Search for the current size before you rely on one, because platforms change them.

Build each banner as an HTML page, then render it:

    python3 scripts/render.py banner.html banner.png 2560 1440

- One face, one headline of seven words or fewer, one highlighted phrase.
- Keep the face and headline inside the safe area, and the avatar corner empty.
- Look at every banner at full size and at phone size before you deliver it.

## 5. The guide: PDF and Markdown

Make the PDF from one HTML file of 1600 x 900px pages:

    python3 scripts/render.py guide.html guide.pdf 1600 900

Pages, in order: cover, the idea in one sentence, logo do and do not, colours with numbered markers on the photo, using the colours with real contrast numbers, fonts and their jobs, fonts working together, shape rules, reactions, building blocks, banners with the safe area drawn, and a short checklist before posting.

Write the Markdown guide with the same rules and exact values: hex, RGB, sizes, weights, line heights, corners, spacing and font licences. Someone who has only this file must be able to make a design that matches.

If a Design System artifact type is available, also create or fill one with the same tokens. If the person has one open, update that one.

## 6. Check

- Render and look at every PDF page, banner and cutout. Fix overlaps, clipped names and empty boxes.
- Compare the hex codes, font names and rules in the PDF, the Markdown and the designs. They must match.
- Search the files for leftovers of any style that was removed.

## 7. Deliver

Send the PDF, the Markdown, the banners and one zip with `Banners`, `Logo`, `Reactions` and `Fonts`. Put a font in the zip only if its licence allows sharing; otherwise give its official link.

End with: the colours, a table of fonts and jobs, anything left out and why, and which text is a draft.

## Privacy

- Keep home address, school, phone number, birth date and age off every design.
- If the person may be under 18, use the nickname on public designs by default and say so. If they are younger than a platform's minimum age, say once, kindly, that a parent should run the account.
- Use only photos of the person themself, or of people they say agreed to it. Do not copy another creator's logo or look.
