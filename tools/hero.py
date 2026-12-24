import sys
from pathlib import Path

from PIL import Image

import cast
from cutout import remove_green
from kit import data_uri, svg_document, text_path
from motion import DRAWING, LIFE, hop
from rig import at, group
from room import framed_room
from route import CREAM, carrier
from view import day_view

ART = Path(sys.argv[1])
OUT = Path(__file__).parent.parent / "assets"
FONT = ART / "fonts/Yusei.ttf"
TITLE = "Jiranon Kuntong, Software Developer"


def shade(x, width, y=812):
    return f'<ellipse cx="{x}" cy="{y}" rx="{width}" ry="13" fill="#6d1f12" opacity=".34"/>'


def seat(name, x, y, drawing, centre, wide):
    return shade(x + centre, wide) + at(x, y, group(name, drawing, (centre, 330)))


def rolling(body):
    return f'<g class="ride">{body}</g>'


RIDE = ".ride{animation:ride 7s ease-in-out infinite}@keyframes ride{0%,30%,46%,80%,100%{transform:none}33%{transform:translateY(-3px)}36%{transform:translateY(1px)}39%{transform:translateY(-2px)}42%{transform:none}88%{transform:translateY(-2px)}92%{transform:none}}"


def passing_shadow(size, hole):
    width, height = size
    left, top, right, bottom = hole
    turn = 110
    window = f"M{left + turn} {top}H{right - turn}Q{right} {top} {right} {top + turn}V{bottom - turn}Q{right} {bottom} {right - turn} {bottom}H{left + turn}Q{left} {bottom} {left} {bottom - turn}V{top + turn}Q{left} {top} {left + turn} {top}Z"
    style = f".dusk{{animation:dusk 7s linear infinite}}@keyframes dusk{{0%,84%{{transform:translateX({width + 200}px)}}97%,100%{{transform:translateX(-700px)}}}}"
    clip = f'<clipPath id="inside"><path clip-rule="evenodd" d="M0 0H{width}V{height}H0Z{window}"/></clipPath>'
    return style, f'{clip}<g clip-path="url(#inside)"><path class="dusk" d="M160 0H420L260 {height}H0Z" fill="#12333a" opacity=".13"/></g>'


def compose(name, size, hole, view, carriage, seats, route, words):
    defs, scenery_style, scenery = view
    route_style, route_body = route
    dusk_style, dusk = passing_shadow(size, hole)
    style = LIFE + DRAWING + RIDE + scenery_style + route_style + dusk_style + "".join(rule for rule, _ in seats)
    body = scenery + carriage + rolling("".join(drawing for _, drawing in seats) + route_body) + dusk + words
    target = OUT / name
    target.parent.mkdir(exist_ok=True)
    target.write_text(svg_document(size[0], size[1], TITLE, style, body, defs))
    print(name, target.stat().st_size // 1024, "KB")


def words(x, y, size, role):
    return text_path("Jiranon Kuntong", FONT, size, x, y, extra=f'fill="{CREAM}"') + text_path("Software Developer", FONT, role, x + 4, y + role * 1.8, extra=f'fill="{CREAM}"')


def wide():
    room = remove_green(Image.open(ART / "train/carriage.png"))
    carriage = f'<image width="1774" height="887" href="{data_uri(room, 82)}"/>'
    seats = [
        ("", seat("man-hop", 88, 338, cast.man(ART), 136, 118)),
        (hop("man-hop", 12.8), seat("still", 330, 487, cast.sleepy_dog(ART), 120, 98)),
        (hop("hop2", 2.0), seat("hop2", 640, 480, cast.planning_dog(ART), 134, 112)),
        (hop("hop3", 7.6), seat("hop3", 948, 482, cast.typing_dog(ART), 124, 104)),
        (hop("hop4", 9.6), seat("hop4", 1226, 483, cast.checking_dog(ART), 126, 104)),
        ("", seat("still", 1490, 526, cast.dreaming_dog(ART), 140, 104)),
    ]
    stops = [(452, 700), (780, 742), (1110, 706), (1420, 715), (240, 715)]
    route = carrier(stops, [(0.8, 2.0), (6.6, 7.6), (8.6, 9.6), (11.0, 12.8)], [(620, 250), (945, 250), (1265, 250), (420, -120)])
    compose("hero.svg", (1774, 887), (933, 22, 1768, 470), day_view(ART, (925, 22, 849, 500)), carriage, seats, route, words(66, 165, 94, 48))


def phone():
    small = 0.8
    place = lambda name, x, y, drawing, centre, wide: shade(x + centre * small, wide * small, 1003) + at(x, y, group(name, drawing, (centre, 330)), small)
    seats = [
        (hop("man-hop", 12.8), place("man-hop", 6, 640, cast.man(ART), 136, 118)),
        (hop("hop2", 2.0), place("hop2", 206, 738, cast.planning_dog(ART), 134, 108)),
        (hop("hop3", 7.6), place("hop3", 404, 740, cast.typing_dog(ART), 124, 104)),
        (hop("hop4", 9.6), place("hop4", 592, 740, cast.checking_dog(ART), 126, 104)),
    ]
    stops = [(196, 940), (330, 940), (530, 930), (730, 930), (150, 930)]
    route = carrier(stops, [(0.8, 2.0), (6.6, 7.6), (8.6, 9.6), (11.2, 12.8)], [(262, 700), (430, 560), (630, 560), (260, 330)], 0.9)
    compose("hero-phone.svg", (800, 1080), (45, 296, 756, 578), day_view(ART, (28, 270, 744, 334), size=0.74), framed_room(ART, (800, 1080), (18, 262, 764, 350), 733), seats, route, words(44, 128, 90, 54))


wide()
phone()
