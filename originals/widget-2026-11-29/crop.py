#!/usr/bin/env python3
"""Ritaglia i tre widget dagli scatti grezzi dell'emulatore (raw-<lingua>-<tema>.png) e li salva come WebP
senza perdita, con gli angoli trasparenti, in site/assets/screenshots/widget-<taglia>-<tema>[-en].webp.
Uso, dalla radice del repository:  python3 originals/widget-2026-11-29/crop.py

Gli angoli: il launcher ritaglia il widget senza antialiasing e il fondale dell'emulatore sbava sul bordo.
Qui si tengono i pixel interni del widget (dentro il bordo) e il bordo si ridisegna con la sua geometria
vera, quella di widget_light.xml / widget_dark.xml: raggio 16dp e bordo 1dp, cioe' 32 e 2 px a 2x."""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'site', 'assets', 'screenshots')
BOUNDS = {'medium': (38, 314, 682, 495), 'small': (38, 523, 346, 704), 'large': (38, 732, 682, 1122)}  # px dell'emulatore, 2x
RADIUS = 32  # 16dp a 2x
STROKE = 2   # 1dp a 2x
SS = 8       # sovracampionamento per la maschera


def mask(w, h, inset, radius):
    big = Image.new('L', (w * SS, h * SS), 0)
    ImageDraw.Draw(big).rounded_rectangle(
        (inset * SS, inset * SS, (w - inset) * SS - 1, (h - inset) * SS - 1), radius=radius * SS, fill=255)
    return big.resize((w, h), Image.LANCZOS)


for lang in ('it', 'en'):
    for theme in ('light', 'dark'):
        raw = Image.open(os.path.join(HERE, f'raw-{lang}-{theme}.png')).convert('RGB')
        for size, box in BOUNDS.items():
            content = raw.crop(box)
            w, h = content.size
            # il colore del bordo e' quello dei pixel sul lato sinistro, a meta' altezza
            stroke = Image.new('RGB', (w, h), content.getpixel((0, h // 2)))
            inner = mask(w, h, STROKE, RADIUS - STROKE)          # dentro il bordo: i pixel veri del widget
            im = Image.composite(content, stroke, inner).convert('RGBA')
            im.putalpha(mask(w, h, 0, RADIUS))                     # fuori dalla curva: trasparente
            name = f'widget-{size}-{theme}' + ('-en' if lang == 'en' else '') + '.webp'
            im.save(os.path.join(OUT, name), format='WEBP', lossless=True, quality=100, method=6, exact=True)
