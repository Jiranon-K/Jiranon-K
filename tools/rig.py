import cv2
import numpy as np
from PIL import Image

from cutout import cut_away, heal, lift, oval, polygon
from kit import data_uri


def layer(image, quality=84, extra=""):
    box = image.getchannel("A").point(lambda value: 255 if value > 8 else 0).getbbox()
    left, top, right, bottom = box
    crop = image.crop(box)
    return f'<image x="{left}" y="{top}" width="{right - left}" height="{bottom - top}" href="{data_uri(crop, quality)}" {extra}/>'


class Puppet:
    def __init__(self, image):
        self.image = image
        self.size = image.size

    def take(self, mask):
        part = lift(self.image, mask)
        self.image = heal(self.image, mask)
        return part

    def behead(self, outline, collar):
        mask = polygon(self.size, outline, 0.8)
        head = Puppet(lift(self.image, mask))
        self.image = cut_away(self.image, mask, polygon(self.size, collar, 0.8))
        return head

    def eyes(self, *ovals):
        return [self.take(oval(self.size, centre, radii, 0, 0.8)) for centre, radii in ovals]


def group(name, body, origin=None, style=""):
    place = f"transform-origin:{origin[0]}px {origin[1]}px;" if origin else ""
    return f'<g class="{name}" style="{place}{style}">{body}</g>'


def at(x, y, body, scale=1):
    size = f" scale({scale})" if scale != 1 else ""
    return f'<g transform="translate({x} {y}){size}">{body}</g>'


def tint(image, colour, strength=1.0):
    pixels = np.asarray(image.convert("RGB")).astype(np.float32)
    grey = cv2.cvtColor(pixels.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
    texture = (grey - cv2.GaussianBlur(grey, (0, 0), 40)) * strength
    target = np.array([int(colour[index:index + 2], 16) for index in (1, 3, 5)], np.float32)
    return Image.fromarray(np.clip(target + texture[..., None], 0, 255).astype(np.uint8), "RGB")


def growing(picture, name, outline, origin, feather=1.6):
    return group(name, layer(lift(picture, polygon(picture.size, outline, feather)), 84), origin)


def blinks(scene, eyes, radii):
    pupils = [scene.take(oval(scene.size, spot, radii, 0, 0.6)) for spot in eyes]
    return "".join(group("blink b2", layer(part), (spot[0], spot[1] + 2)) for part, spot in zip(pupils, eyes))
