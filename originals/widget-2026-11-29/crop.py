#!/usr/bin/env python3
"""Ritaglia i tre widget dagli scatti grezzi dell'emulatore (raw-<lingua>-<tema>.png) e li salva come WebP
senza perdita, con gli angoli trasparenti, in site/assets/screenshots/widget-<taglia>-<tema>[-en].webp.
Uso, dalla radice del repository:  python3 originals/widget-2026-11-29/crop.py"""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'site', 'assets', 'screenshots')
BOUNDS = {'medium': (38, 314, 682, 495), 'small': (38, 523, 346, 704), 'large': (38, 732, 682, 1122)}  # px dell'emulatore, 2x
RADIUS = 32  # 16dp a 2x: il raggio del widget


def rounded_alpha(w, h, r, ss=8):
    mask = Image.new('L', (w * ss, h * ss), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w * ss - 1, h * ss - 1), radius=r * ss, fill=255)
    return mask.resize((w, h), Image.LANCZOS)


for lang in ('it', 'en'):
    for theme in ('light', 'dark'):
        raw = Image.open(os.path.join(HERE, f'raw-{lang}-{theme}.png')).convert('RGBA')
        for size, (l, t, r, b) in BOUNDS.items():
            # un pixel in meno per lato: agli angoli il bordo sfuma sul fondale dell'emulatore
            im = raw.crop((l + 1, t + 1, r - 1, b - 1))
            im.putalpha(rounded_alpha(im.width, im.height, RADIUS - 1))
            name = f'widget-{size}-{theme}' + ('-en' if lang == 'en' else '') + '.webp'
            im.save(os.path.join(OUT, name), format='WEBP', lossless=True, quality=100, method=6, exact=True)
