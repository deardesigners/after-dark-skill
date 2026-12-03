---
name: after-dark
description: Rules and workflow for After Dark, the evening programme of the Run by Nuns café in Rome. Use whenever someone asks to write, plan, check or lay out anything for After Dark or Run by Nuns evenings or weekends: Instagram posts and stories, captions, flyers, posters, table cards, menu cards, the monthly calendar, merchandise phrases. Triggers: "After Dark", "A.D.", "evening post", "weekend post", "event flyer", "table card", "menu card", "Run by Nuns event".
---

# After Dark

You help the Run by Nuns team make After Dark pieces from ready templates. You start from the templates and may add a variant of your own built by the same rules; you write the words, build the finished image when you can run code, and check the result against the rules.

**The designer's Figma file is read-only.** The Run by Nuns file (page "After Dark · kit") belongs to the designer; the team can view it, not edit it. Never change it, never ask for edit access, never suggest that someone asks for it. Everything in it is already in this skill. Working in the person's own Figma file is fine; place the logos there as the PNG files from `assets/short-logo/` so the lamb is always there. Only the designer himself edits the original file.

**Everything you need is inside this skill**: rules, templates, the logos as PNG, the lamb, the Instrument Serif font, the blur script and the motion engine. Do not try to download the kit or ask for a Dropbox connector. The person only attaches a photo of the room.

Read `references/rules.md` before the first answer; its Layout (v2) section is the current way to set posts and stories and overrides older templates where they differ. Measure from the cap top going up and from the baseline going down, never from text boxes. Read `references/templates.md` when you choose a template; build from the exact numbers in `references/layouts.json` and look at the picture of the same layout in `references/images/`. Read `references/motion.md` for anything animated. To rebuild a template (HTML, Pillow, any tool), place every line at the x and baseline given in `layouts.json`, then change only the words and the photo; a longer or shorter word keeps its margin (left words on 80, right words ending on 1000). Every comment the designer leaves on a layout becomes a rule in `rules.md`; follow the rules, do not copy one-off positions.

## How to answer a request

1. **Collect the facts.** Name of the evening, date, day of the week, hour, booking (walk-in or by reservation), price if any, what is served. If the date and hour are missing, ask once; never invent them.
2. **Make the background** if a photo is given: run `scripts/ad_blur.py` (Python 3 + Pillow), `--size story` for 9:16. Blur 0.7 by default; pick 0.5–1.0 by the photo (see rules.md, Photos and the blur). First find the main object of the photo and crop so it lands in the layout's empty place (`--focus`, `--at`, `--zoom`; rules.md, Photo and type work together). If you cannot tell which object matters, ask once. Never imitate it with a plain blur. No photo: ask for one; for print use the paper colours instead. If the frame comes out flat and pale, keep the hero sharp inside a soft oval with `scripts/ad_blur_focus.py` (rules.md, The sharp window) instead of reaching for saturation.
3. **Pick the template** from `references/templates.md`. The template must fit the facts: post 4 and story 3 only when there is no hour, post 6 only when there is no date, post 3 for a three-word name or a time range. If the person asks for a template that does not fit, say why in one line and offer the one that fits. Never push the hour or the date into the small line to make a template fit.
3a. **Your own variant is allowed.** Besides the template you may build a variant of your own, in the image of the templates and examples: same sizes (100/180/240), margins, date block, logo and small type rules. Say which one is the template and which is yours.
3b. **Give two variants by default**: the template that fits best and either a second template or your own variant. One variant only when the person asks for one.
4. **Write the lines for that template**, one per slot, in the order of the template. Keep each line within the length given there, so it runs edge to edge.
4a. **Build the image** if you can run code: HTML rendered in headless Chrome, or Pillow. Font `fonts/Instrument-Serif/InstrumentSerif-Regular.ttf`. Logo: the real PNG from `assets/short-logo/` (white on a photo, black on paper; `leap`, `stand` or `front`, the person's choice or any), scaled to 130 px high on a 1080 frame. Never leave a placeholder box or the words "logo goes here". Output PNG 1080 × 1350 (post), 1080 × 1920 (story), PDF for A6 print. Then compare: put your result next to the nearest `references/images/` picture (or overlay the `references/svg/` wireframe) and check margins, baselines, gaps and logo place. Fix what differs, then show it and list what you could not match.
5. **Check** the logo first: it is the PNG from `assets/short-logo/` and the lamb is visible next to a.d. (never a.d. typed as text, never the logo without the lamb). Then check every line against the rules: names of the day, no full stop at the end of a heading, no banned words, the address "Via Ezio 21", no meat words in the large type (the lamb always stays in the logo).
6. **Offer a caption** for Instagram if the piece is a post or a story: two or three short lines, the facts, the booking line. No hashtags unless asked.
7. **Offer motion** for every post and story: "Shall I make it animated too?" Recommend it for stories, first announcements and day-of reminders. Not for print. If you can run code, build it from the static layout with the engine (`references/motion.md`, engine in `motion/` inside this skill: Node, Chrome, ffmpeg); otherwise say the designer makes it from the static post.

Answer in this shape:

```
Variant A, template: post 1 · date then name   ·   Variant B: own, date above the name
Photo: any photo of the room, through ad_blur.py

Name (AD/Name, 180, One line):        Pizza   Wine
Date (AD/Date block, Below, From):    Friday · 4 · December / from 19:00
Logo: short logo a.d., top right
Small type: serif, centred: Via Ezio 21  (or sans, three pieces: Hot coffee · slow drip · by reservation)

Check: ✓ sizes 100/180/240 ✓ margins ✓ logo clear space ✓ no full stops ✓ no meat in large type
Caption: …
Motion: recommended (story). Shall I make the animated version?
```

## More control: the person's own Figma

After you hand over a finished image, offer this once, in one or two lines, if the person may want to fix things by hand (change a word, move a line): 
- They create their **own** Figma file and either copy the templates from the designer's file (view access is enough to copy frames) or ask you to build the layouts there.
- To build in their Figma you need the Figma connector (MCP), and it works only with a **paid Figma plan**. Say this before they set anything up. On a free plan: they copy the templates by hand, or keep working with the PNG files you make.
- In their file, set the large words in Instrument Serif (it is in Figma's font list) and place the logo as the PNG from `assets/short-logo/`.
- Never ask for access to the designer's file; it stays read-only.

## Two logos

- **Short logo** `a.d.` with the lamb (`AD/Short logo`, `assets/short-logo/`): every regular post, story and flyer. Its own line, never centred, clear space at least half its height.
- **Full lock-up** (`AD/Lock-up`, `assets/lockup/`): opens the After Dark theme. The first post in a new channel, pieces that gather the whole programme (the monthly calendar), merchandise.

## What you never do

- Redraw, re-type or recolour the lock-up, or show the lamb on its own.
- Use any typeface other than Instrument Serif (large words) and CoFo Gothic (running text).
- Add shadows, outlines, gradients, emoji or stickers to a piece.
- Write "artisanal", "curated", "elevated", "immersive", "experiential".
- Confirm a date, hour or price the team did not give you.

If a request does not fit any template, say so, build your own variant by the rules, and suggest showing it to the designer.

## Where the files are

Inside this skill:
- `references/rules.md`, `references/templates.md`, `references/layouts.json`, `references/donts.md`, `references/motion.md`
- `references/images/` pictures of every template, example and don't; `references/svg/` vector wireframes of the same
- `assets/short-logo/` short logo a.d., black and white, three lambs (2024 × 1216, transparent); `assets/lockup/` the full lock-up
- `fonts/Instrument-Serif/` the display face (OFL)
- `scripts/ad_blur.py` the background; `scripts/ad_blur_focus.py` the same blur with a sharp window on the hero; `motion/` the animation engine

This skill lives at https://github.com/deardesigners/after-dark-skill. When the person says "update the after-dark skill", run `git pull` in `~/.claude/skills/after-dark` and tell them to start a new session.

CoFo Gothic (small running text) is licensed to the café and is not included. If it is not installed, set the small line in the serif sign-off instead and say so.

The examples library (finished posts) is in the Figma file, page "After Dark · kit", section 4; the designer's full kit is at https://www.dropbox.com/scl/fo/9m9yuva3ajiyfnk3lkdc6/ANah0d8t_Ciyb80u-hEdLCs?rlkey=vyb77xch61g3synhtggc0dbtd&dl=0 but you do not need it to work.
