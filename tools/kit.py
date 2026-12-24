import base64
import io
from pathlib import Path

import numpy as np
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image, ImageFilter

FONT_CACHE = {}


def key_out_green(image):
    pixels = np.asarray(image.convert("RGB")).astype(float)
    ceiling = np.maximum(pixels[..., 0], pixels[..., 2])
    spill = pixels[..., 1] - ceiling
    ground = Image.fromarray(((spill > 140) * 255).astype("uint8"))
    near_ground = np.asarray(ground.filter(ImageFilter.MaxFilter(9))) > 0
    alpha = np.where(near_ground, 1 - np.clip((spill - 12) / 200, 0, 1), 1)
    clean = pixels / np.maximum(alpha, 0.35)[..., None]
    clean[..., 1] = np.where(near_ground, np.minimum(clean[..., 1], np.maximum(clean[..., 0], clean[..., 2])), clean[..., 1])
    alpha = np.where(alpha < 0.06, 0, alpha)
    return Image.fromarray(np.dstack([np.clip(clean, 0, 255), alpha * 255]).astype("uint8"))


def trim(image, pad=2):
    box = image.getchannel("A").point(lambda value: 255 if value > 20 else 0).getbbox()
    return image.crop((max(box[0] - pad, 0), max(box[1] - pad, 0), min(box[2] + pad, image.width), min(box[3] + pad, image.height)))


def fit_width(image, width):
    return image.resize((round(width), round(image.height * width / image.width)), Image.LANCZOS)


def data_uri(image, quality=84):
    buffer = io.BytesIO()
    image.save(buffer, "WEBP", quality=quality, method=6, alpha_quality=90)
    return "data:image/webp;base64," + base64.b64encode(buffer.getvalue()).decode()


def image_tag(image, x, y, width, quality=84, extra=""):
    height = image.height * width / image.width
    return f'<image x="{x:g}" y="{y:g}" width="{width:g}" height="{height:.1f}" href="{data_uri(image, quality)}" {extra}/>'


def load_font(path):
    if path not in FONT_CACHE:
        font = TTFont(path)
        FONT_CACHE[path] = (font, font.getGlyphSet(), font.getBestCmap())
    return FONT_CACHE[path]


def text_width(text, path, size, tracking=0):
    font, glyphs, cmap = load_font(path)
    scale = size / font["head"].unitsPerEm
    return sum(glyphs[cmap[ord(letter)]].width * scale + tracking for letter in text) - tracking


def text_path(text, path, size, x, y, anchor="start", tracking=0, extra="", squash=1):
    font, glyphs, cmap = load_font(path)
    scale = size / font["head"].unitsPerEm
    width = text_width(text, path, size, tracking) * squash
    cursor = x - {"start": 0, "middle": width / 2, "end": width}[anchor]
    commands = []
    for letter in text:
        glyph = glyphs[cmap[ord(letter)]]
        pen = SVGPathPen(glyphs, ntos=lambda value: f"{value:.1f}".rstrip("0").rstrip("."))
        glyph.draw(TransformPen(pen, (scale * squash, 0, 0, -scale, cursor, y)))
        commands.append(pen.getCommands())
        cursor += (glyph.width * scale + tracking) * squash
    return f'<path d="{"".join(commands)}" {extra}/>'


def svg_document(width, height, title, style, body, defs=""):
    corner = f'<clipPath id="card-edge"><rect width="{width}" height="{height}" rx="{round(width * 0.018)}"/></clipPath>'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{title}">'
        f'<title>{title}</title><style>{style}</style><defs>{corner}{defs}</defs><g clip-path="url(#card-edge)">{body}</g></svg>'
    )


def save_text(path, text):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(text)
    print(path, round(len(text.encode()) / 1024), "KB")
