import sys
from pathlib import Path

from PIL import Image

import crew
from cast import sheet
from extras import CREW
from kit import data_uri, save_text, svg_document, text_path
from motion import INK, LIFE, hop
from rig import at, group, tint
from route import carrier

ART = Path(sys.argv[1])
OUT = Path(__file__).parent.parent / "assets"
FONT = ART / "fonts/Yusei.ttf"
STOPS = ("Ticket", "Plan", "Build", "Test", "Merge")
CAST = ((crew.postman, 279, 491), (crew.planner, 292, 461), (crew.builder, 272, 461), (crew.tester, 276, 461), (crew.stamper, 310, 668))
ARRIVALS = [(0.9, 2.1), (3.6, 4.8), (6.8, 8.0), (9.6, 10.8)]
TITLE = "A ticket travels through five stops: Ticket, Plan, Build, Test and Merge"


def hanging_sign():
    return max((part for part in sheet(ART, "props") if part.width > part.height), key=lambda part: part.width if part.height > 300 else 0)


def board(word, x, width, letters):
    sign = hanging_sign()
    height = round(width * sign.height / sign.width)
    picture = f'<use href="#sign" transform="scale({width / sign.width:.4f})"/>'
    label = text_path(word, FONT, letters, width / 2, height * 0.68 + letters * 0.33, anchor="middle", extra=f'fill="{INK}"')
    return at(x - width / 2, -6, group("swing", picture + label, (width / 2, 0), f"animation-delay:-{x / 260:.1f}s"))


def platform():
    picture = Image.open(ART / "train/platform.png").convert("RGB")
    picture.paste(tint(picture.crop((0, 0, 1774, 714)), "#a9cbbd", 1.5), (0, 0))
    return picture


def person(index, x, floor, scale):
    draw, width, height = CAST[index]
    shadow = f'<ellipse cx="{x}" cy="{floor - 6}" rx="{width * 0.36 * scale:.0f}" ry="{15 * scale:.0f}" fill="#3c4a44" opacity=".34"/>'
    return shadow + at(x - width * scale / 2, floor - height * scale, group(f"stop{index}", draw(ART), (width / 2, height)), scale)


def scene(name, size, places, scale, card, letters, sign_width, floors):
    floor_art = platform()
    band = size[1] // floors
    ground = f'<image id="ground" width="{size[0]}" height="{band}" preserveAspectRatio="none" href="{data_uri(floor_art.resize((size[0], band), Image.LANCZOS), 78)}"/>'
    sign = hanging_sign()
    defs = ground + f'<image id="sign" width="{sign.width}" height="{sign.height}" href="{data_uri(sign.resize((sign.width // 2, sign.height // 2), Image.LANCZOS), 84)}"/>'
    body = "".join(f'<use href="#ground" y="{index * band}"/>' for index in range(floors))
    people = "".join(at(0, row * band, board(STOPS[index], x, sign_width, letters)) + at(0, row * band, person(index, x, band * 0.885, scale * grow)) for index, (x, row, grow) in enumerate(places))
    hands = [(x + 4, (row + 0.885) * band - 190 * scale - (40 if index == 4 else 0)) for index, (x, row, _) in enumerate(places)]
    bends = [((a[0] + b[0]) / 2, min(a[1], b[1]) - (330 if floors == 1 else 120)) for a, b in zip(hands, hands[1:])]
    route_style, route_body = carrier(hands, ARRIVALS, bends, card)
    hops = "".join(hop(f"stop{index}", end) for index, (_, end) in enumerate(ARRIVALS, 1))
    save_text(OUT / name, svg_document(*size, TITLE, LIFE + CREW + route_style + hops, body + people + route_body, defs))


if __name__ == "__main__":
    scene("journey.svg", (1774, 860), [(190, 0, 1), (540, 0, 1), (890, 0, 1), (1240, 0, 1), (1586, 0, 0.84)], 0.92, 1.0, 74, 300, 1)
    scene("journey-phone.svg", (800, 1800), [(205, 0, 1), (595, 0, 1), (205, 1, 1), (595, 1, 1), (400, 2, 0.72)], 0.74, 1.0, 66, 262, 3)
