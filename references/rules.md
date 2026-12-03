# After Dark · rules

The evening programme of Run by Nuns, Via Ezio 21, Prati, Rome.
These rules hold for every piece: posts, stories, flyers, posters, table cards, menu cards, merchandise.

## Two logos

- **Full lock-up** opens the After Dark theme: the first piece in a new channel, pieces that gather the programme (the monthly calendar), merchandise.
- **Photo and type work together.** The main object of the photo (a hand drawing, a glass, a plate, a face turned away) sits in the empty place the layout leaves: the stretched gap between the words of a one-line name, the centre between the type blocks, the free half of the frame. Reference: `images/photo-fit-paint-and-sip.jpg`, where the hand with the pencil sits in the gap between "Paint" and "& Sip" (an older post: its type is not set by these rules, only the fit of photo and words is the point).
- If the photo is larger than the frame, crop it so the object lands in that gap: `ad_blur.py --focus fx,fy --at ax,ay [--zoom z]`.
- If it is not clear which object matters, ask the editor in one line before building ("the glass or the hands?").
- Or pick the template whose empty place already sits over the object.
- Never set large type across the main object.

**Short logo** `a.d.` with the lamb (`AD/Short logo`) carries every regular post, story, flyer and coaster. Placement and clear space: Layout (v2) below.

## The lock-up

- One piece: `after` and `dark` sit on the outer edges of the `run by nuns` wordmark, the lamb stands between them.
- Use the files in `assets/lockup/` or the component `AD/Lock-up` in Figma. Never redraw it, never re-type the words.
- Never pull the lamb out and never enlarge it on its own. Scale the whole lock-up.
- On a photo or on black: the white lock-up. On paper: the black lock-up.
- The lock-up is small, never at the size of the large words.
- **The lamb's mood.** The lamb in the short logo has three poses: leaping, standing, facing you (`assets/short-logo/`). Pick by the mood of the evening, let it change from post to post, or use the one the person likes. Only these files: never flip, mirror, redraw or show the lamb on its own.

## Typefaces

- **Instrument Serif** for the large words: the date, the day, the hour, the name of the evening, phrases. Tracking 0, never tighter. Free, in `fonts/`.
- **CoFo Gothic**, the café's own face, for running text: address, dishes, prices, small notes. It is licensed to the café and is not in this kit.
- No other typefaces.
- **Font switch in Figma.** The file has two font modes (collection RBN Type): `RBN · CoFo Gothic` for the real look and export, `Draft · Inter` when CoFo Gothic is not installed. Switch: click empty canvas → right panel, Page → RBN Type → choose the mode. New small text is always an instance of `Type/Caption`, `Label`, `Body` or `Note`, never a plain text box, or it will not switch.

## Words

- Write short. Name the thing itself: the bread, the wine, the hour. No "artisanal", "curated", "elevated", "immersive", "experiential".
- No full stop at the end of a heading or a phrase: "Tonight only", "At dusk". Full sentences in running text keep theirs. "A.D." keeps both stops.
- Names of the day: **Sunrise**, **At Dusk** (17:00–19:00), **After Dark**. Do not invent others.
- Phrases belong to the evening, not to the café in general: about the night itself, a little FOMO, nothing at anyone's expense, no pun that needs explaining.
- The sign-off is a short serif line centred at the foot: usually the address **Via Ezio 21**, or one short fact (by reservation, 25 materials included).

## Layout (v2, 2 December 2026)

Measured on a frame 1080 px wide (post 1080 × 1350, story 1080 × 1920). Figma components: `AD/Date block`, `AD/Name`, `AD/Short logo`.

**How to measure (applies to everything).** Measure from the top of the capitals going up, and from the baseline going down. Never from the edge of a text box, the top of an ascender or the bottom of a descender.
- Top margin: from the frame edge to the cap top of the first line: at least 130 px on a post, 250 px on a story (Instagram's interface sits above; nothing in the top-left corner, where the profile icon is).
- Side margins: 80 px. Bottom margin: from the last baseline to the frame edge: 80 px.
- Between blocks (name and date block): from the baseline of the upper block to the cap top of the lower one, about 80 px. The blocks are stitched: no empty line between them.
- Inside the date block: baseline to baseline 110 px (size 100, leading 110 %).

**Placing type by its baseline.** Tools position a text box by its top, the kit
positions type by its baseline. For Instrument Serif the two differ by
`leading / 2 + 0.339 × size`, so `box top = baseline − (leading / 2 + 0.339 × size)`;
the cap top sits `0.7167 × size` above the baseline. The same arithmetic works in
Figma, in Pillow and in HTML, and it is how `layouts.json` was measured. A
common fault in a layout someone has edited by hand: the size was changed and
the leading left behind — 240 type on a 180 leading. Fix the leading first, then
re-place by baseline, and the words barely move.

**Sizes.** Three only: 100 for the date block; 240 for the name when it fits the width, otherwise 180. A piece with only the day number and the name is set all in 180. Never scale type to fit a line, never mix sizes inside one phrase.

**Name of the evening** (`AD/Name`):
- One line: two words, the space stretched so they run margin to margin (Guest Supper, Clay Night).
- Leftover: a third word on the next line, starting near the centre line (Tarot Card / Night).
- Step: the last word goes up to the right end of the first line, the rest below on the left (Sip above Paint &).
- A word on a line of its own sits on a margin or starts at the centre line. Never centred.

**Date block** (`AD/Date block`): weekday on the left margin, month on the right margin. The day number sits on the same line between them, or one line lower, starting on the centre line with air around it. Then "from" on the left and the hour on the right; a range reads 18:00 — 21:00 with the dash in the middle. Never an hour without "from" (except a range). Never the day number far from the month. Punctuation as in the examples: a comma after the weekday and after the month ("Saturday," … "December,"), none after the hour.

**Order and place.** Date block above the name or below it, always stitched. On a post the name can sit on the vertical centre of the frame with the date stitched below. On a story, gather the type around the middle. Keep the type off the main object of the photo (a plate, a glass).

**Short logo** (`AD/Short logo`, a.d. with the lamb): for regular posts. The wide lock-up is for calendars, first announcements in a new channel and merchandise. The short logo has a line of its own, never inside a line of type and never centred: right margin near the foot, top right, or column 1 near the foot. An empty line of the large size between logo and type is fine. Clear space around the logo: at least half its height (about 65 px on a 1080 frame) to any cap top or baseline. It never touches the sign-off or the small line.

**Small type: two different things.** A piece carries one of them at the foot, never both.
- **Spaced line, sans** (CoFo Gothic, 28 px on a 1080 frame): one line cut into **three pieces**, stretched margin to margin with equal gaps, along the foot or across the middle. Example: `One long table          one guest baker          thirty seats`. See "The spaced line" below.
- **Serif line** (Instrument Serif, 46 px, style `AD/Post · Sign-off 46`): one short phrase **centred** at the foot. Examples: `Via Ezio 21`, `by reservation`, `25 materials included`, `bring a record · Via Ezio 21`.
Never two pieces pushed to the two edges (`By reservation ........ Via Ezio 21`): the foot splits in half and the piece looks scattered. Never mix the two levels in one line.
**The address is never a piece of the spaced line.** Via Ezio 21 is always the serif line, centred. A phrase about the evening (Raclette by candlelight) is a separate thing: join it to the address in the one centred serif line (`Raclette by candlelight · Via Ezio 21`), or set it as a three-piece spaced sans line across the middle and keep the address alone at the foot.

**Grid.** Six columns between the 80 px margins; 12 rows on a post, 16 on a story. Words and the logo move along the columns; only the day number moves freely along its line.

**Don't.** Centre a word or the logo on its own. Leave a gap between name and date, or run them into one block. Put anything in the top safe zone. Cut descenders with a frame or a text box.

**Everything else.** Photos go through the After Dark blur (see below). On a photo everything is white. Print: one colour, black, on coloured paper: red `#E04A32`, paper white `#F2F0EB`, yellow `#F2CF5B`, grey `#C4C2BD`. No photos in print. No drop shadows, no outlines, no extra graphics.

**Printing on the coloured stock.** The paper colours above are the sheet, not a
fill to print. When the piece goes on that stock, the artwork carries no
background at all: black ink only, and every pale area inside a drawing stays
unprinted. There is no white ink — a white shape on cream paper prints as a
bright patch, which reads as a mistake. Keep a printed background only when the
piece goes on plain white paper, and say which of the two the file is for.

## The spaced line

A second level of type: one short line in CoFo Gothic, cut into phrases and spread across the whole width, across the middle or along the foot of the piece. Equal gaps between phrases, no full stop at the end. One thought per line, never a list of facts.

Example: `Bread from the oven          wine by the glass          until late`

## Photos and the blur

- Best: the café's own shoot (`photos/`) or new photos of the room. Other photos are allowed (a landscape, a market, a guest's picture). Build with what was sent, and say in one line whether a photo of the room would work better and why. Pick frames with clear spots of light and large dark areas: candles, glasses, plates, hands, faces turned away.
- The device is not a plain blur: the photo is smeared a little more sideways than up and down, so lights become soft streaks, its colour is lifted, and a fine monochrome film grain lies on top.
- Make it with `scripts/ad_blur.py` in this skill (Python 3 + Pillow): `python3 scripts/ad_blur.py photo.jpg` for a post, add `--size story` for 9:16. `--blur` scales the blur: default 0.7, the room stays recognisable. Choose by the photo: 0.5 for a simple, dark frame with few details; 0.7 for most; up to 1.0 for a busy, bright frame where the details fight the type. The object (a glass, a plate, a face turned away) should still read as itself, and the white type must stay easy to read. `--grain` scales the grain, 1.0 is right. An AI that can run code does it for you.
- Place the result in the template as it is. No Figma blur or noise on top.
- The photo stays still: no warp, no drift, no zoom.
- Other treatments (smear, zoom, fluted glass, pixel) only after asking the designer.

## The sharp window

One blur for the whole frame can leave a picture looking pale and flat: with no
sharp detail the eye has nothing to hold on to, and people read that as weak
colour even when the colour is right. The cure is not more saturation.

Keep a soft-edged oval of detail on the hero — the drip, the glass, the hands —
and smear everything around it. `scripts/ad_blur_focus.py`: ground `--blur 0.8`,
window `--sharp 0.16`, `--window cx,cy,rx,ry` on the object, `--feather 190`.
Colour and grain go over the whole frame afterwards, so it stays one image and
not a cut-out. Put the window on the same spot the crop puts the object.

A still and the piece it belongs to must carry the same treatment. If the video
settles into the window blur, the static post cannot sit on a uniform one: side
by side the still looks washed out.

## Motion

- An animated post builds in about two seconds, then holds so people can read.
- Words land one by one, sharp and fast: a slam, a slide from the side, a rise from an edge, a typed date, letters closing in, the reservation dots popping once.
- The lamb turns slowly and comes out of a blur. The photo behind stays still and sharpens a step with each hit.
- Never: bouncing, hopping, falling, counting numbers, a shaking frame.
- **Offer motion.** Every Instagram post and story can also go out animated, and it should whenever there is time: motion stops the scroll. Always make the static piece first, then offer the animated version built from it, with the same words and layout. Print (flyers, coasters, posters) stays still.
- How to make it: `MOTION.md` and the engine in `motion/`. An AI that can run code makes it itself; one that cannot hands the static piece and the request to the designer.
- Reference files: `examples/motion/`.

## The lamb

- White on a photo; in motion it turns slowly.
- The lamb stays in the logo on every piece, wine and cocktail evenings included. Never remove it or swap the logo because of the menu.
- Meat stays out of the large words: no "meat", "beef", "lamb", "steak", "porchetta" in the name of the evening or a headline. Name the evening another way ("Late Night Kebab" → "Night Wraps", "Shawarma Night" is fine); the dishes can go into the caption.

## Sizes

| Piece | Size |
| --- | --- |
| Instagram post | 1080 × 1350 px (4:5) |
| Instagram story / reel cover | 1080 × 1920 px (9:16) |
| Flyer, poster, table card, menu card | A6, 105 × 148 mm, PDF for print |

## The print file

A6 is a sheet of A4 folded twice, so four flyers come off one A4.

Build the PDF on a page larger than the piece: trim 105 × 148 mm centred on a
125 × 168 mm page, 3 mm bleed, crop marks 8 mm long and 0.25 pt, set 3 mm off
the trim. Bleed only matters when ink reaches the edge; with no printed
background nothing bleeds, but the marks still tell the guillotine where to cut.

Keep the type live: embed Instrument Serif rather than outlining it, and take
the drawing out of Figma as vector (`exportAsync({format:'SVG_STRING'})`), not
as a picture. An HTML page printed by headless Chrome gives all of this —
`@page { size: 125mm 168mm; margin: 0 }`, positions in mm, then
`--headless --print-to-pdf --no-pdf-header-footer`.

Two things such a file does not have, and the person should hear it: it is RGB,
and it carries no TrimBox or BleedBox, only drawn marks. Both are fine for an
office printer and both need fixing for a print house.
