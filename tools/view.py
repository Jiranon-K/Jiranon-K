import random

from PIL import Image

from cast import sheet
from cutout import remove_green
from kit import data_uri
from rig import tint

CREAM = "#fdf0d9"


def scaled(image, scale):
    return image.resize((round(image.width * scale), round(image.height * scale)), Image.LANCZOS)


def picture(name, image, quality=80):
    return f'<image id="{name}" width="{image.width}" height="{image.height}" href="{data_uri(image, quality)}"/>'


def day_view(art, box, prefix="v", size=1.0, night=False):
    left, top, width, height = box
    ground = top + height * 0.73
    trees, prang, palms, temple, city, shops, stupa = sheet(art, "landmarks")
    river = sheet(art, "river")
    ferry, longtail, cloud_big, cloud_mid, pole = river[0], river[1], river[2], river[3], river[7]
    wall = Image.open(art / "train/carriage.png").convert("RGB").crop((20, 40, 820, 500))
    sky = tint(wall, "#24405a" if night else "#8fc6cd", 0.55).resize((round(width / 2), round(height / 2)))
    water = tint(wall, "#1d3550" if night else "#5f9fae", 0.7).resize((round(width / 2), round(height * 0.27 / 2)))
    if night:
        shade = lambda image: Image.merge("RGBA", [channel.point(lambda value, ratio=ratio: round(value * ratio + 8)) for channel, ratio in zip(image.split()[:3], (0.36, 0.44, 0.6))] + [image.getchannel("A")])
        trees, prang, palms, temple, city, shops, stupa, ferry, longtail, cloud_big, cloud_mid, pole = map(shade, (trees, prang, palms, temple, city, shops, stupa, ferry, longtail, cloud_big, cloud_mid, pole))
    stock = {
        "trees": scaled(trees, 0.8 * size), "prang": scaled(prang, 0.62 * size), "palms": scaled(palms, 0.88 * size), "temple": scaled(temple, 0.58 * size),
        "city": scaled(city, 0.72 * size), "shops": scaled(shops, 0.56 * size), "stupa": scaled(stupa, 0.8 * size), "ferry": scaled(ferry, 0.36 * size),
        "boat": scaled(longtail, 0.34 * size), "cloud": scaled(cloud_big, 0.62 * size), "puff": scaled(cloud_mid, 0.56 * size), "pole": scaled(pole, 0.95 * size),
    }
    defs = "".join(picture(prefix + key, image) for key, image in stock.items())
    stand = lambda key, x, sink=0: f'<use href="#{prefix}{key}" x="{x * size:.0f}" y="{ground - stock[key].height + sink:.0f}"/>'
    bank = "".join(stand(key, x, sink) for key, x, sink in (("palms", -40, 3), ("prang", 150, 3), ("trees", 420, 4), ("temple", 800, 3), ("palms", 1090, 4), ("shops", 1370, 3), ("trees", 1700, 4), ("stupa", 2060, 3), ("palms", 2360, 4), ("trees", 2560, 4)))
    far = "".join(stand(key, x, 2) for key, x in (("city", 20), ("city", 470), ("city", 900)))
    sky_line = f'<use href="#{prefix}cloud" x="{60 * size:.0f}" y="{top + height * 0.12:.0f}"/><use href="#{prefix}puff" x="{560 * size:.0f}" y="{top + height * 0.3:.0f}"/><use href="#{prefix}puff" x="{960 * size:.0f}" y="{top + height * 0.08:.0f}"/>'
    source = random.Random(5)
    ripples = lambda count, low, high, wide: "".join(f"M{source.uniform(0, 1200) * size:.0f} {ground + height * source.uniform(low, high):.0f}h{source.uniform(20, wide) * size:.0f}" for _ in range(count))
    foam = "#8fb4c4" if night else CREAM
    near_foam = ripples(22, 0.13, 0.25, 90)
    far_foam = ripples(20, 0.03, 0.12, 50)

    def belt(name, body, length, seconds):
        length = round(length * size)
        style = f".{prefix}{name}{{animation:{prefix}{name} {seconds}s linear infinite}}@keyframes {prefix}{name}{{to{{transform:translateX(-{length}px)}}}}"
        return style, f'<g class="{prefix}{name}"><g id="{prefix}{name}t">{body}</g><use href="#{prefix}{name}t" x="{length}"/></g>'

    stroke = lambda path, thick, alpha: f'<path d="{path}" stroke="{foam}" stroke-width="{thick}" stroke-linecap="round" fill="none" opacity="{alpha}"/>'
    belts = [belt("sky", sky_line, 1400, 120), belt("far", far, 1350, 74), belt("bank", bank, 2920, 56), belt("ripple", stroke(far_foam, 3, 0.55), 1200, 19), belt("wave", stroke(near_foam, 4.5, 0.75), 1200, 11)]
    wide = round(width + 420 * size)
    style = "".join(item[0] for item in belts) + (
        f".{prefix}ferry{{animation:{prefix}ferry 31s linear infinite}}@keyframes {prefix}ferry{{from{{transform:translateX({wide}px)}}to{{transform:translateX(-{round(420 * size)}px)}}}}"
        f".{prefix}boat{{animation:{prefix}ferry 23s linear -9s infinite}}.{prefix}bob{{animation:{prefix}bob 2.6s ease-in-out infinite alternate}}@keyframes {prefix}bob{{from{{transform:translateY(-2px)}}to{{transform:translateY(3px)}}}}"
        f".{prefix}pole{{animation:{prefix}pole 7s linear infinite}}@keyframes {prefix}pole{{0%,84%{{transform:translateX({wide}px)}}97%,100%{{transform:translateX(-{round(420 * size)}px)}}}}"
    )
    boats = (
        f'<g class="{prefix}ferry"><g class="{prefix}bob"><use href="#{prefix}ferry" y="{ground + height * 0.115 - stock["ferry"].height:.0f}"/></g></g>'
        f'<g class="{prefix}boat"><g class="{prefix}bob" style="animation-delay:-1.4s"><use href="#{prefix}boat" y="{ground + height * 0.2 - stock["boat"].height:.0f}"/></g></g>'
    )
    lights = ""
    if night:
        lights = "".join(f'<rect x="{source.uniform(0, 1340) * size:.0f}" y="{ground - source.uniform(16, 120) * size:.0f}" width="5" height="7" fill="#f3c565"/>' for _ in range(46))
        belts[1] = belt("far", far + lights, 1350, 74)
    body = (
        f'<image x="{left}" y="{top}" width="{width}" height="{height}" preserveAspectRatio="none" href="{data_uri(sky, 72)}"/>'
        f'<g transform="translate({left} 0)">{belts[0][1]}{belts[1][1]}{belts[2][1]}</g>'
        f'<image x="{left}" y="{ground:.0f}" width="{width}" height="{top + height - ground:.0f}" preserveAspectRatio="none" href="{data_uri(water, 72)}"/>'
        f'<path d="M{left} {ground + 1:.0f}h{width}" stroke="{"#4a5a5c" if night else "#e3cfa6"}" stroke-width="{9 * size:.1f}"/><path d="M{left} {ground + 6 * size:.0f}h{width}" stroke="{"#16283c" if night else "#7d5a3c"}" stroke-width="{4 * size:.1f}" opacity=".75"/>'
        f'<g transform="translate({left} 0)">{belts[3][1]}{boats}{belts[4][1]}<g class="{prefix}pole"><use href="#{prefix}pole" y="{top - 30 * size:.0f}"/></g></g>'
    )
    return defs, style, body
