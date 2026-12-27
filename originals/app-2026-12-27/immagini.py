"""Dalle catture (schermate/ e widget/) scrive i WebP della pagina in site/assets/screenshots/.

Con --importa prende prima gli scatti nuovi da hi/ e li salva in schermate/ come WebP senza perdita.
"""
import sys
from pathlib import Path

from PIL import Image

QUI = Path(__file__).resolve().parent
RAW = QUI / 'schermate'
OUT = QUI.parents[1] / 'site' / 'assets' / 'screenshots'
SERIE = {'it2': ('light', ''), 'it2dk': ('dark', ''), 'eu': ('light', '-en'), 'eudk': ('dark', '-en')}
SCHERMI = {'month': 'mese', 'year': 'anno', 'goals': 'obiettivi'}
# nome: (cattura, riquadro sulla cattura 2160 x 4800, larghezza finale)
RITAGLI = {
    'z-left': ('mese', (72, 619, 1460, 1076), 900),
    'z-categories': ('anno', (72, 1231, 2088, 2320), 900),
    'z-goal': ('obiettivi', (72, 1040, 2088, 1830), 900),
    'z-ritmo': ('ritmo', (100, 1545, 1770, 2570), 880),
    'z-import': ('import', (56, 857, 2104, 2021), 900),
}
# pagina dei badge: (riga, colonna); in inglese un nome va a capo e sposta la terza riga
RIGHE = {'': (1007, 1827, 2647), '-en': (1007, 1827, 2716)}
SCELTE = (((1, 0), (1, 1), (1, 2), (1, 3)), ((1, 4), (2, 0), (2, 1), (2, 2)))


def salva(im, nome, larghezza):
    im = im.resize((larghezza, round(larghezza * im.height / im.width)), Image.LANCZOS)
    im.save(OUT / f'{nome}.webp', lossless=True, method=6)
    if (OUT / f'{nome}.webp').stat().st_size > 100_000:
        im.save(OUT / f'{nome}.webp', quality=88, method=6)


def cattura(nome, serie):
    return Image.open(RAW / f'{nome}-{serie}.webp').convert('RGB')


def badge(serie, lingua):
    im = cattura('badge', serie)
    fondo = im.getpixel((round(141 + 25), RIGHE[lingua][1]))
    foglio = Image.new('RGB', (4 * 326 + 80, 2 * 274 + 60), fondo)
    for r, riga in enumerate(SCELTE):
        for i, (f, c) in enumerate(riga):
            x, y = round(141 + c * 375.6) + 25, RIGHE[lingua][f]
            foglio.paste(im.crop((x, y, x + 326, y + 274)), (40 + i * 326, 30 + r * 274))
    return foglio


if __name__ == '__main__':
    if '--importa' in sys.argv:
        RAW.mkdir(exist_ok=True)
        for serie in SERIE:
            for nome in ('mese', 'ritmo', 'badge', 'obiettivi', 'anno', 'import'):
                Image.open(QUI / 'hi' / f'{nome}-{serie}.png').convert('RGB').save(
                    RAW / f'{nome}-{serie}.webp', lossless=True, method=6)
    for serie, (tema, lingua) in SERIE.items():
        for nome, origine in SCHERMI.items():
            salva(cattura(origine, serie), f'{nome}-{tema}{lingua}', 720)
        for nome, (origine, riquadro, larghezza) in RITAGLI.items():
            salva(cattura(origine, serie).crop(riquadro), f'{nome}-{tema}{lingua}', larghezza)
        salva(badge(serie, lingua), f'z-badges-{tema}{lingua}', 760)
        salva(Image.open(QUI / 'widget' / f'large-{serie}.png').convert('RGBA'), f'widget-large-{tema}{lingua}', 644)
