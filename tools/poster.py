import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from cutout import pieces, remove_green
from kit import data_uri, save_text, svg_document, text_path, text_width
from rig import tint

ART = Path(sys.argv[1])
OUT = Path(__file__).parent.parent / "assets"
TITLE_FONT = ART / "fonts/Mochiy.ttf"
FONT = ART / "fonts/Yusei.ttf"
MONO = ART / "fonts/JetBrainsMono.ttf"
CREAM, INK, RUST, NAVY, TEAL, BUTTER = "#fbf1dc", "#5a3320", "#c8472a", "#2d3c52", "#5f9086", "#f6bd4f"


def art(name):
    return Image.open(ART / f"poster/{name}.png")


def cutouts(name):
    return sorted(pieces(remove_green(art(name))), key=lambda item: item[0])


def paper(colour, size, strength=1.1, quality=72):
    wall = Image.open(ART / "train/carriage.png").convert("RGB").crop((10, 20, 830, 515))
    sheet = tint(wall, colour, strength).resize((size[0] // 2, size[1] // 2), Image.LANCZOS)
    return f'<image width="{size[0]}" height="{size[1]}" preserveAspectRatio="none" href="{data_uri(sheet, quality)}"/>'


def headline(text, size, x, y, fill=CREAM, shade=INK, anchor="middle", font=TITLE_FONT, depth=0.05):
    drop = size * depth
    under = text_path(text, font, size, x + drop, y + drop, anchor=anchor, extra=f'fill="{shade}" stroke="{shade}" stroke-width="{size * 0.09:.1f}" stroke-linejoin="round"')
    rim = text_path(text, font, size, x, y, anchor=anchor, extra=f'fill="{fill}" stroke="{shade}" stroke-width="{size * 0.09:.1f}" stroke-linejoin="round" paint-order="stroke"')
    return under + rim


def label(text, size, x, y, fill=INK, anchor="start", font=FONT, tracking=0):
    return text_path(text, font, size, x, y, anchor=anchor, tracking=tracking, extra=f'fill="{fill}"')


def rough_edge(width, height, radius, seed):
    source = np.random.default_rng(seed)
    big = Image.new("L", (width * 3, height * 3), 0)
    ImageDraw.Draw(big).rounded_rectangle((9, 9, width * 3 - 9, height * 3 - 9), radius * 3, fill=255)
    noise = Image.fromarray((source.random((height // 5 + 2, width // 5 + 2)) * 255).astype(np.uint8)).resize(big.size, Image.BICUBIC)
    grown = np.asarray(big.resize((width, height), Image.LANCZOS)).astype(float)
    wobble = (np.asarray(noise.resize((width, height), Image.LANCZOS)).astype(float) - 128) * 0.35
    return Image.fromarray(np.clip((grown + wobble - 110) * 6, 0, 255).astype(np.uint8))


def sticker(text, width, height, paint, ink, seed, letters, radius=None, share=0.8, framed=True):
    wall = Image.open(ART / "train/carriage.png").convert("RGB").crop((60 + seed * 23, 40, 60 + seed * 23 + 420, 240))
    base = tint(wall, ink, 0.8).resize((width, height)).convert("RGBA")
    base.putalpha(rough_edge(width, height, radius or height // 4, seed))
    face = tint(wall, paint, 0.9).resize((width - 14, height - 14)).convert("RGBA")
    face.putalpha(rough_edge(width - 14, height - 14, max((radius or height // 4) - 6, 3), seed + 40))
    base.alpha_composite(face, (7, 7))
    rows = text.split("\n")
    size = min(letters, *(letters * (width * share) / text_width(row, TITLE_FONT, letters) for row in rows))
    if len(rows) > 1:
        size = min(size, (height - 30) / 2.15)
    line = f'<rect x="{-width / 2 + 14}" y="{-height / 2 + 14}" width="{width - 28}" height="{height - 28}" rx="{max((radius or height // 4) - 12, 3)}" fill="none" stroke="{ink}" stroke-width="2.4" opacity=".75"/>' if framed else ""
    return f'<image x="{-width / 2}" y="{-height / 2}" width="{width}" height="{height}" href="{data_uri(base, 84)}"/>{line}' + "".join(label(row, size, 0, size * (0.36 + 1.04 * (index - (len(rows) - 1) / 2)), fill=ink, anchor="middle", font=TITLE_FONT) for index, row in enumerate(rows))


def facts(items, centres, y, number, small, fill=INK, accent=RUST):
    return "".join(label(value, number, x, y, fill=accent, anchor="middle", font=TITLE_FONT) + label(word, small, x, y + small * 1.35, fill=fill, anchor="middle") for (value, word), x in zip(items, centres))


def publish(name, size, title, style, body, defs=""):
    save_text(OUT / name, svg_document(*size, title, style, body, defs))
