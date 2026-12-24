import sys
from pathlib import Path

from PIL import Image

from cast import sheet
from cutout import oval, polygon, lift, remove_green
from kit import data_uri, save_text, svg_document
from motion import LIFE
from rig import at, group, layer
from view import day_view

ART = Path(sys.argv[1])
OUT = Path(__file__).parent.parent / "assets"
TITLE = "The night train home: the developer and the dogs asleep on the bench while the river goes by"
HEADS = (
    ([(74, 380), (110, 310), (180, 280), (235, 240), (280, 246), (300, 310), (326, 360), (330, 440), (308, 496), (240, 512), (160, 500), (100, 450)], (250, 510), 0),
    ([(322, 300), (345, 256), (392, 268), (430, 230), (480, 240), (520, 300), (572, 350), (576, 420), (540, 470), (470, 496), (390, 486), (332, 440)], (440, 496), 1.1),
    ([(848, 330), (868, 286), (920, 294), (960, 244), (1010, 240), (1040, 296), (1100, 340), (1108, 420), (1060, 480), (980, 506), (912, 492), (908, 440), (890, 400)], (1000, 506), 2.0),
    ([(1112, 380), (1128, 270), (1180, 264), (1230, 296), (1320, 320), (1358, 390), (1340, 460), (1280, 510), (1200, 526), (1120, 490)], (1210, 524), 0.6),
    ([(622, 410), (690, 358), (800, 384), (880, 410), (910, 470), (880, 526), (660, 524), (630, 470)], (770, 528), 1.6),
)


def sleepers():
    group_art = sheet(ART, "asleep")[0]
    body = layer(group_art, 86)
    for outline, origin, delay in HEADS:
        head = lift(group_art, polygon(group_art.size, outline, 2.5))
        body += group("dream", layer(head, 84), origin, f"animation-delay:-{delay}s")
    mouth = lift(group_art, oval(group_art.size, (231, 446), (14, 14), 0, 1))
    body += group("yawn", layer(mouth), (231, 446))
    bubble = '<circle cx="952" cy="436" r="24" fill="#cfe6e4" fill-opacity=".72" stroke="#5a8f8d" stroke-width="3"/><path d="M940 430q3-8 11-9" fill="none" stroke="#fdf6e6" stroke-width="4" stroke-linecap="round"/>'
    return body + group("bubble", bubble, (970, 424))


def night_sky():
    stars = "".join(f'<circle class="star" style="animation-delay:-{index * 0.7:.1f}s" cx="{x}" cy="{y}" r="{radius}"/>' for index, (x, y, radius) in enumerate(((360, 110, 3), (470, 160, 2.4), (590, 96, 3.4), (700, 190, 2.4), (820, 120, 3), (930, 90, 2.2), (1040, 170, 3), (1370, 110, 2.6), (1440, 200, 3), (660, 130, 2))))
    return f'<g fill="#f7e2ae">{stars}<circle cx="1230" cy="140" r="38"/><circle cx="1246" cy="128" r="34" fill="#29455f"/></g>'


def scene(name, size, crop, people):
    room = remove_green(Image.open(ART / "train/carriage-night.png"))
    defs, view_style, view = day_view(ART, (262, 56, 1254, 426), prefix="n", size=1.0, night=True)
    where = view.index("<g transform=")
    view = view[:where] + night_sky() + view[where:]
    x, y, scale = people
    shadow = f'<ellipse cx="{x + 731 * scale:.0f}" cy="824" rx="{690 * scale:.0f}" ry="14" fill="#3f120c" opacity=".4"/>'
    carriage = f'<image width="1774" height="887" href="{data_uri(room, 80)}"/>'
    style = LIFE + view_style + ".dream{animation:dream 3.6s cubic-bezier(.45,0,.55,1) infinite alternate}@keyframes dream{from{transform:none}to{transform:scale(1.012,1.028)}}.star{animation:star 3.2s ease-in-out infinite alternate}@keyframes star{from{opacity:.35}to{opacity:1}}"
    body = f'<g transform="translate({-crop[0]} {-crop[1]})">{view}{carriage}{shadow}{at(x, y, sleepers(), scale)}</g>'
    save_text(OUT / name, svg_document(*size, TITLE, style, body, defs))


scene("night.svg", (1774, 887), (0, 0), (340, 338, 0.74))
scene("night-phone.svg", (1080, 887), (347, 0), (375, 372, 0.7))
