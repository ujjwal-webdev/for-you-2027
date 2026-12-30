#!/usr/bin/env python3
"""Generate a standalone "I love you" text-portrait image from a photo.

Usage:
    python3 make_mosaic.py <photo> [output.jpg]

Needs:  pip install pillow numpy
Fonts:  Noto Sans family gives every script. On macOS:
            brew install --cask font-noto-sans font-noto-sans-devanagari
        (add more font-noto-sans-* casks for more scripts; any script
        whose font is missing falls back to a default font and may not
        render correctly.)

Note: the website itself already draws the words over the portrait photo
in the browser, so for the site you normally swap in the plain photo with
swap_photo.py. This script is for making a standalone keepsake image.
It works best with a plain, contrasting background behind the person;
the background mask below assumes a dark teal/blue-green backdrop, so
adjust the mask line if her photo has a different background.
"""

import sys
import random
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC = sys.argv[1] if len(sys.argv) > 1 else "portrait.jpg"
OUT = sys.argv[2] if len(sys.argv) > 2 else "text-portrait.jpg"
ZOOM = "text-portrait-zoom.jpg"
W, H = 3600, 4500
random.seed(2027)

FONT_DIRS = [
    "/usr/share/fonts/truetype/noto",
    "/usr/share/fonts/opentype/noto",
    os.path.expanduser("~/Library/Fonts"),
    "/Library/Fonts",
]
def find_font(filename):
    for d in FONT_DIRS:
        p = os.path.join(d, filename)
        if os.path.exists(p):
            return p
    return filename  # missing: get_font falls back to the default font
NOTO = "{}-Bold.ttf"
CJK = find_font("NotoSansCJK-Bold.ttc")

# (phrase, font file)
PHRASES = [
    ("I love you", NOTO.format("NotoSans")),
    ("मैं तुमसे प्यार करता हूँ", NOTO.format("NotoSansDevanagari")),
    ("Ich liebe dich", NOTO.format("NotoSans")),
    ("Je t'aime", NOTO.format("NotoSans")),
    ("Te amo", NOTO.format("NotoSans")),
    ("Ti amo", NOTO.format("NotoSans")),
    ("Eu te amo", NOTO.format("NotoSans")),
    ("Ik hou van je", NOTO.format("NotoSans")),
    ("Jag älskar dig", NOTO.format("NotoSans")),
    ("Jeg elsker dig", NOTO.format("NotoSans")),
    ("Kocham cię", NOTO.format("NotoSans")),
    ("Seni seviyorum", NOTO.format("NotoSans")),
    ("Anh yêu em", NOTO.format("NotoSans")),
    ("Я тебя люблю", NOTO.format("NotoSans")),
    ("Я тебе кохаю", NOTO.format("NotoSans")),
    ("Σ' αγαπώ", NOTO.format("NotoSans")),
    ("আমি তোমাকে ভালোবাসি", NOTO.format("NotoSansBengali")),
    ("நான் உன்னை காதலிக்கிறேன்", NOTO.format("NotoSansTamil")),
    ("నేను నిన్ను ప్రేమిస్తున్నాను", NOTO.format("NotoSansTelugu")),
    ("ഞാൻ നിന്നെ സ്നേഹിക്കുന്നു", NOTO.format("NotoSansMalayalam")),
    ("ನಾನು ನಿನ್ನನ್ನು ಪ್ರೀತಿಸುತ್ತೇನೆ", NOTO.format("NotoSansKannada")),
    ("હું તને પ્રેમ કરું છું", NOTO.format("NotoSansGujarati")),
    ("ਮੈਂ ਤੈਨੂੰ ਪਿਆਰ ਕਰਦਾ ਹਾਂ", NOTO.format("NotoSansGurmukhi")),
    ("أحبك", NOTO.format("NotoSansArabic")),
    ("میں تم سے محبت کرتا ہوں", NOTO.format("NotoSansArabic")),
    ("אני אוהב אותך", NOTO.format("NotoSansHebrew")),
    ("ฉันรักคุณ", NOTO.format("NotoSansThai")),
    ("Ես սիրում եմ քեզ", NOTO.format("NotoSansArmenian")),
    ("მე შენ მიყვარხარ", NOTO.format("NotoSansGeorgian")),
    ("እወድሻለሁ", NOTO.format("NotoSansEthiopic")),
    ("愛してる", CJK),
    ("我爱你", CJK),
    ("사랑해", CJK),
    ("Miluji tě", NOTO.format("NotoSans")),
    ("Szeretlek", NOTO.format("NotoSans")),
    ("Te iubesc", NOTO.format("NotoSans")),
    ("Volim te", NOTO.format("NotoSans")),
    ("Ljubim te", NOTO.format("NotoSans")),
    ("Rakastan sinua", NOTO.format("NotoSans")),
    ("Ég elska þig", NOTO.format("NotoSans")),
]

src = Image.open(SRC).convert("RGB")
big = src.resize((W, H), Image.LANCZOS)
a = np.asarray(big).astype(np.int16)
r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
# Background is dark teal (blue and green well above red); the person is not.
mask = ~((b > r + 18) & (g > r + 10))
mask_img = Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))
mask = np.asarray(mask_img) > 0

# Lift shadows so dark hair still reads against the dark background,
# and push saturation a little.
arr = np.asarray(big).astype(np.float32) / 255.0
arr = np.power(arr, 0.78)
grey = arr.mean(axis=2, keepdims=True)
arr = np.clip(grey + (arr - grey) * 1.45, 0, 1)
sample = (arr * 255).astype(np.uint8)

canvas = Image.new("RGB", (W, H), (7, 24, 34))
draw = ImageDraw.Draw(canvas)

FONT_SIZE = 20
ROW = 22
fonts = {}
def get_font(path):
    if path not in fonts:
        try:
            fonts[path] = ImageFont.truetype(find_font(os.path.basename(path)), FONT_SIZE)
        except Exception:
            fonts[path] = ImageFont.load_default()
    return fonts[path]

order = PHRASES[:]
random.shuffle(order)
idx = 0
y = 6
while y < H - ROW:
    x = -random.randint(0, 60)
    while x < W:
        phrase, font_path = order[idx % len(order)]
        idx += 1
        font = get_font(font_path)
        # Colour word by word so eyes, lips and hairline survive at a distance.
        for word in phrase.split(" "):
            text = word + " "
            tw = draw.textlength(text, font=font)
            x0, x1 = max(0, int(x)), min(W, int(x + tw))
            if x1 > x0:
                region_mask = mask[y:y + ROW, x0:x1]
                coverage = region_mask.mean() if region_mask.size else 0
                if coverage > 0.38:
                    pixels = sample[y:y + ROW, x0:x1][region_mask]
                    if len(pixels):
                        col = tuple(int(v) for v in pixels.mean(axis=0))
                        draw.text((x, y), text, font=font, fill=col, stroke_width=1, stroke_fill=col)
            x += tw
        x += draw.textlength(" ", font=font)
    y += ROW

canvas.save(OUT, quality=92)
# A zoomed crop around the face so the words are readable at a glance.
crop = canvas.crop((int(W * 0.30), int(H * 0.16), int(W * 0.72), int(H * 0.46)))
crop.save(ZOOM, quality=92)
print("saved", OUT, canvas.size, "zoom", crop.size, "phrases placed in rows:", idx)
