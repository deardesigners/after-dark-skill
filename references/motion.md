# After Dark · motion

How animated posts and stories move. The numbers here are the ones in `motion/poster.html`, which rendered every published animated piece. If this page and the file ever disagree, the file is right.

## When to offer motion

Offer an animated version every time someone asks for an Instagram post or story, after the static piece is agreed. Recommend it most for:
- stories (they disappear, motion holds the eye for the first second);
- the first announcement of an evening and the reminder on the day;
- a reel cover or a carousel opener.

Skip it for print (flyers, coasters, posters, menus) and when the team is in a hurry and only needs the still today. The static post is always made first; the animated one uses the same words, the same layout and the same photo.

## The idea in one paragraph

The piece builds in about two seconds, then holds so people can read. Words land one by one, sharp and fast, partly overlapping. The photograph behind starts as the After Dark blur and comes into focus with the words, so the room appears as the message lands. Near the end it softens again, so the loop closes on the frame it opened on.

## Rules

1. Animate **by words**, never letter by letter. The one exception is the typed date.
2. Hits are sharp: a word lands in about 0.14 s with a small recoil. The frame itself never shakes.
3. Pieces differ from each other, but nothing playful: **no bouncing, hopping, falling, counting numbers**.
4. The whole build is about 2 s, with entrances overlapping, then a hold. No long chains of separate moves.
5. Large type, leading a little loose: 250 px on a 1520 px wide poster, line height 0.92–0.96.
6. The background photograph never waves, warps or drifts. It only changes focus.
7. The lamb develops out of a blur while it turns. It never jumps or slides.

## The moves

| Move | What happens | Numbers |
| --- | --- | --- |
| slam | The word arrives from larger, eases in to contact, a tiny recoil | 0.14 s, from scale 1.38, press 0.955 at 68 % |
| block | Same as slam, for the wordmark | 0.20 s, from scale 1.40 |
| rise | The word rises from below its own clip edge | 0.36 s, out-expo |
| slide | The word slides in from the side | 0.30 s, 300 px, out-expo |
| type | Letters appear one after another (dates only) | 0.016 s per character |
| track | Letters close in from far apart (sign-off, Via Ezio 21) | 0.55 s, start 1.9× wider |
| develop | The lamb comes out of a blur, slightly growing | 0.50 s, blur 18 px, from scale 0.92 |
| dots | "by reservation" dots grow from nothing past their size and settle, then stay still | 0.42 s each, overshoot 2.2, 0.07 s apart |

The lamb turns at 24 frames per second (121 frames, `motion/assets/lamb/`).

## The background

| Setting | Value |
| --- | --- |
| Start | the After Dark blur, 54 px out of focus |
| Focus | each hit snaps the photo one notch sharper (0.24 s, out-expo); the biggest slam counts as three notches |
| Scrim | black over the photo, 10 % when blurred, 36 % when sharp, so white type always reads |
| Zoom | the photo settles from 106 % to 100 % as it sharpens |
| Release | in the last 0.5 s everything softens again, so the loop closes |
| Grain | film grain jumps 12 times a second |
| Stories (9:16) | the photo comes into focus in one slow ease (0.2–3.0 s), holds about a second, eases back out |

## A clip from one photograph

The engine animates words. A piece can also be built the other way round: the
words stand still and only the photograph lives. It suits a story or a reel,
and it is the simplest animated piece there is.

- The frame opens fully smeared and settles into the After Dark still — the
  ground at 0.8 with the window on the hero at 0.16, grain throughout. It does
  **not** resolve into the untouched photograph: that throws the device away and
  the last frame no longer matches the static post.
- Ease the focus over about two thirds of the clip, then hold on the settled
  frame so people can read.
- Grain stays. Early on it is the heaviest thing in the frame; it is part of the
  look, not noise to clean off.
- Keep the photograph still. A zoom, even 106 % to 100 %, reads as a camera
  move and people notice it before they notice anything else.
- The last frame of the clip and the static piece should be the same file. Cut
  the still out of the render rather than making it twice.

## Motion in the photograph itself

Rule 6 says the photograph only changes focus. Making the subject move — melting
cheese, steam, a poured drink — means generating it, and that is a departure
from the kit. Ask the designer, and if the answer is yes:

1. Generate from the **original** photograph, not from a blurred one, with a
   locked-off camera in the prompt and camera movement in the negative prompt.
2. Check that the generation really is still: compare the first and last frames
   and look for the best alignment. Anything but zero means the model panned.
3. Put the generated frames through our own treatment — crop, focus ramp, grain,
   colour. The motion is borrowed; the look stays ours.
4. Cut it where the subject stops behaving. Melting cheese reads as cheese for
   about two seconds, then it flows like water.

To make a short clip longer, do not stretch frames or drop the rate. Compute
intermediate frames along the motion and keep 24 fps:
`minterpolate=fps=36:mi_mode=mci:mc_mode=aobmc:me_mode=bidir`. Check the result
where the movement is fastest — that is where ghosting shows first.

## Lengths and files

- Post 4:5: render at 1520 × 1900, deliver 1080 × 1350, 30 fps, H.264, crf 21. Loop 4.5–6 s.
- Story 9:16: 1080 × 1920, loop 6 s.
- References: `examples/motion/*.mp4`.

Handing a file to the café for Instagram:
- H.264 high profile, yuv420p, `-movflags +faststart`, and a silent AAC track —
  Instagram is unreliable with a video that has no audio at all.
- Grain costs a lot of bitrate: the same clip is two to three times heavier than
  a clean one. Say so rather than compressing the grain away.
- Figma takes an animated GIF as a fill, so a loop can sit in the file next to
  the stills, but only under 10 MB — about 430 px wide at 12 fps. Figma's own
  image export renders such a frame blank; it plays on the canvas and in
  presentation. Say that too, or it looks broken.
- A story sits under Instagram's furniture: keep the last line off the bottom.
  A baseline at 1700 of 1920 is safe; 1840, which the margin rule allows, goes
  under the message bar.

## Making a new animated piece

The variants already in `poster.html` (b, c, d, s, p) are older Thanksgiving pieces with the wide lock-up. Use them only for timing and moves. For a new piece take the positions from `references/layouts.json` (the static post it animates) and the short logo from `assets/short-logo/`.


The engine is `motion/poster.html`. Every piece is one entry in `VARIANTS` at the top of its script; nothing below that needs to change.

0. Start from the finished static layout (Layout v2 in `RULES.md`). The engine page is 1520 px wide: multiply every position and size of the 1080 px static layout by 1.407 for `box`. Keep the short logo a.d. where the static post has it.
1. Copy an existing variant (`p` for a post, `s` for a story, `c` for a poster with reservation dots) under a new one-letter key, and add the key to the list in the line `const V = [...]`.
2. Change the words in `texts`: each word is `seg('Word', time, 'move')`, positioned by `box: [x, y, width]` in pixels of the page. Keep the timings inside about 2 s.
3. Put the photo in `motion/assets/`, make its blurred twin with `ad_blur.py` (kit: `tools/`, skill: `scripts/`), and point `photo` and `bg` at them.
4. Check single frames: `node motion/render-cdp.mjs motion/poster.html out <key> 1,2.5,4` (needs Node 22 and Google Chrome).
5. Render the video: `node motion/render-cdp.mjs motion/poster.html frames <key>`, then
   `ffmpeg -framerate 30 -i frames/<key>-%04d.jpg -vf scale=1080:-2 -c:v libx264 -crf 21 -pix_fmt yuv420p out.mp4`.

An AI that can run code can do all five steps from a request like: "Animated post for Paint & Sip, Wednesday 2 December, 19:00, from this photo."
