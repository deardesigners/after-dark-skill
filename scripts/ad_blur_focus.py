"""After Dark blur with a sharp window: the main object keeps its detail while
everything around it stays the soft, smeared ground.

    python3 ad_blur_focus.py photo.jpg [out.jpg] [--size post|story]
                             [--blur 0.8] [--sharp 0.16] [--grain 1.0]
                             [--focus 0.45,0.88 --at 0.42,0.80 --zoom 1.35]
                             [--window 0.40,0.64,0.32,0.46] [--feather 190]

Same device as ad_blur.py — sideways smear, lifted colour, monochrome grain.
The only difference: the blur radius is not one number for the whole frame.
A soft-edged oval keeps the hero (the drip, the glass, the hands) readable, so
the frame reads as dense and warm instead of flat. Use it when a uniform blur
leaves the picture looking pale: without one sharp detail the eye has nothing
to hold on to.

--blur    the ground, as in ad_blur.py (0.8 suits most frames here)
--sharp   inside the window; 0.16 keeps the object, 0 is the untouched photo
--window  cx,cy,rx,ry as fractions of the frame: where the detail is kept
--feather how softly the window fades, in pixels (190 on a 1080-wide frame)

Crop arguments (--focus, --at, --zoom) work exactly as in ad_blur.py: put the
object where the layout leaves a gap, then put the window on the same spot.
"""
import sys, random
from PIL import Image, ImageFilter, ImageEnhance, ImageChops, ImageDraw


def smear(im, W, H, blur):
    sq = im.resize((W // 2, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(12 * blur))
    return sq.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14 * blur))


def ad_blur_focus(src, out=None, size='post', blur=0.8, sharp=0.16, grain=1.0, seed=7,
                  focus=None, at=(0.5, 0.5), zoom=1.0,
                  window=(0.40, 0.64, 0.32, 0.46), feather=190):
    W, H = (1080, 1350) if size == 'post' else (1080, 1920)
    im = Image.open(src).convert('RGB')
    s = max(W / im.width, H / im.height) * max(1.0, zoom)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    if focus:
        l = round(focus[0] * im.width - at[0] * W)
        t = round(focus[1] * im.height - at[1] * H)
        l = min(max(l, 0), im.width - W)
        t = min(max(t, 0), im.height - H)
    else:
        l, t = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((l, t, l + W, t + H))

    cx, cy, rx, ry = window
    mask = Image.new('L', (W, H), 0)
    ImageDraw.Draw(mask).ellipse(
        (cx * W - rx * W, cy * H - ry * H, cx * W + rx * W, cy * H + ry * H), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(feather))
    im = Image.composite(smear(im, W, H, sharp) if sharp > 0.02 else im,
                         smear(im, W, H, blur), mask)

    im = ImageEnhance.Color(im).enhance(1.12)
    random.seed(seed)
    n = Image.effect_noise((W, H), 20 * grain).filter(ImageFilter.GaussianBlur(0.8))
    n = ImageEnhance.Contrast(n).enhance(1.15)
    im = ImageChops.add(im, Image.merge('RGB', (n, n, n)), scale=1.0, offset=-128)

    out = out or src.rsplit('.', 1)[0] + f'-ad-focus-{size}.jpg'
    im.save(out, quality=92)
    return out


if __name__ == '__main__':
    argv = sys.argv[1:]
    args = [a for a in argv if not a.startswith('--')]
    kw = {}
    for i, a in enumerate(argv):
        if a.startswith('--') and i + 1 < len(argv):
            kw[a[2:]] = argv[i + 1]
            if argv[i + 1] in args:
                args.remove(argv[i + 1])
    pair = lambda s: tuple(map(float, s.split(',')))
    print(ad_blur_focus(
        args[0], args[1] if len(args) > 1 else None,
        kw.get('size', 'post'),
        float(kw.get('blur', 0.8)), float(kw.get('sharp', 0.16)), float(kw.get('grain', 1)),
        focus=pair(kw['focus']) if 'focus' in kw else None,
        at=pair(kw.get('at', '0.5,0.5')), zoom=float(kw.get('zoom', 1)),
        window=pair(kw.get('window', '0.40,0.64,0.32,0.46')),
        feather=float(kw.get('feather', 190))))
