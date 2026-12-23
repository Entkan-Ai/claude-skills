# Personal Brand System

A Claude plugin that turns your photo or logo into a full personal brand kit.

## What you get

- Six colours taken from your image, with contrast checked
- 6 or 7 fonts, each with one job
- Reaction photos cut out as transparent PNGs
- Banners for your social platforms
- A brand guide as PDF and Markdown

## Use it

Attach a photo or logo and say: "Make a brand system for me."

You can also add your own fonts, reaction photos and favourite style: flat, neo-brutalist, minimal or editorial.

## Try it in Claude Code

```
git clone https://github.com/Entkan-Ai/claude-skills
claude --plugin-dir ./claude-skills/personal-brand-system
```

## Good to know

- The first cutout downloads a model of about 180 MB from GitHub.
- Banner sizes change, so Claude checks the current size before it designs.
- Scripts need Python 3 and Chrome or Chromium. The packages are listed in `skills/personal-brand-system/SKILL.md`.

## What is inside

```
personal-brand-system/
  .claude-plugin/plugin.json
  skills/personal-brand-system/
    SKILL.md
    references/social-sizes.md
    scripts/
```
