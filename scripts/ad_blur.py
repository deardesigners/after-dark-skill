"""After Dark blur: a photo of the café turned into the soft, grainy ground of a post.

    python3 ad_blur.py photo.jpg [out.jpg] [--size post|story] [--blur 0.7] [--grain 1.0]
                       [--focus 0.55,0.45 --at 0.5,0.48 --zoom 1.3]

Needs Python 3 and Pillow (pip install pillow). Nothing else.
- crops the photo to 4:5 (post, 1080 x 1350) or 9:16 (story, 1080 x 1920), from the centre by default
--focus fx,fy  the main object in the photo, as fractions of its width and height (0..1)
--at ax,ay     where that object should land in the frame, fractions (default 0.5,0.5): the gap in the layout
--zoom z       crop tighter (1.0 = fill the frame, 1.5 = 1.5x closer)
- blurs it hard, a little more sideways than up and down, so only light and colour remain
- lifts colour slightly, then lays a fine monochrome film grain over it
--style soft   (default) the soft blur of the Thanksgiving posts
--style streak lights pulled into horizontal streaks, the "Book your Holiday Party" look
--blur and --grain scale the effect. Default blur 0.7 (since 2 Dec 2026): the room stays recognisable. 1.0 = the heavier blur of the first published posts.
"""
import sys, random
from PIL import Image, ImageFilter, ImageEnhance, ImageChops

def ad_blur(src, out=None, size='post', blur=0.7, grain=1.0, seed=7, style='soft', focus=None, at=(0.5, 0.5), zoom=1.0):
    W, H = (1080, 1350) if size == 'post' else (1080, 1920)
    im = Image.open(src).convert('RGB')
    s = max(W / im.width, H / im.height) * max(1.0, zoom)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    if focus:
        l = round(focus[0] * im.width - at[0] * W); t = round(focus[1] * im.height - at[1] * H)
        l = min(max(l, 0), im.width - W); t = min(max(t, 0), im.height - H)
    else:
        l, t = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((l, t, l + W, t + H))
    if style == 'streak':
        # motion smear: lights pulled into long horizontal streaks (the "Book your Holiday Party" look)
        sq = im.resize((max(8, round(W / (14 * blur))), H), Image.LANCZOS)
        sq = sq.filter(ImageFilter.GaussianBlur(radius=1.2))
        im = sq.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(radius=3 * blur))
    else:
        # soft: blur a horizontally squeezed copy, then stretch it back
        sq = im.resize((W // 2, H), Image.LANCZOS)
        sq = sq.filter(ImageFilter.GaussianBlur(radius=12 * blur))
        im = sq.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(radius=14 * blur))
    im = ImageEnhance.Color(im).enhance(1.12)
    im = ImageEnhance.Contrast(im).enhance(1.0)
    # film grain: monochrome gaussian noise, slightly clumped
    random.seed(seed)
    n = Image.effect_noise((W, H), 20 * grain).filter(ImageFilter.GaussianBlur(0.8))
    n = ImageEnhance.Contrast(n).enhance(1.15)
    g = Image.merge('RGB', (n, n, n))
    im = ImageChops.add(im, g, scale=1.0, offset=-128)
    out = out or src.rsplit('.', 1)[0] + f'-ad-{size}.jpg'
    im.save(out, quality=92)
    return out

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    opts = dict(zip([a[2:] for a in sys.argv[1:] if a.startswith('--')], [None] * 9))
    kw = {}
    argv = sys.argv[1:]
    for i, a in enumerate(argv):
        if a.startswith('--') and i + 1 < len(argv):
            kw[a[2:]] = argv[i + 1]
            if argv[i + 1] in args: args.remove(argv[i + 1])
    print(ad_blur(args[0], args[1] if len(args) > 1 else None, kw.get('size', 'post'),
                  float(kw.get('blur', 0.7)), float(kw.get('grain', 1)), style=kw.get('style', 'soft'),
                  focus=tuple(map(float, kw['focus'].split(','))) if 'focus' in kw else None,
                  at=tuple(map(float, kw.get('at', '0.5,0.5').split(','))), zoom=float(kw.get('zoom', 1))))
