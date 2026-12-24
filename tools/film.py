import numpy as np
from PIL import Image

from cutout import oval, polygon
from kit import data_uri
from motion import LIFE
from poster import ART, BUTTER, CREAM, INK, RUST, cutouts, facts, headline, paper, publish
from rig import Puppet, at, group, layer, tint

FACTS = (("23", "skills"), ("14", "agents"), ("33", "test files"))
TITLE = "agent-skills. A film poster: the developer strides in front with a giant wooden stamp, four shiba dogs march beside him, and a train comes up behind. 23 skills, 14 agents, 33 test files."
STYLE = LIFE + """
.sun{animation:sun 90s linear infinite}@keyframes sun{to{transform:rotate(360deg)}}
.engine{animation:engine 1.3s ease-in-out infinite alternate}@keyframes engine{from{transform:translateY(0) scale(1)}to{transform:translateY(-5px) scale(1.008)}}
.lamp{animation:lamp 2.6s ease-in-out infinite alternate}@keyframes lamp{from{opacity:.25}to{opacity:.7}}
.march{animation:march .92s cubic-bezier(.37,0,.63,1) infinite alternate}@keyframes march{from{transform:translateY(5px) rotate(-1.3deg) scale(1.008,.99)}to{transform:translateY(-13px) rotate(1.3deg) scale(.995,1.008)}}
.step2{animation-delay:-.92s}.step3{animation-delay:-.4s}.step4{animation-delay:-1.3s}
.steam{animation:steam 9s linear infinite}@keyframes steam{0%{transform:translate(0,30px) scale(.7);opacity:0}15%{opacity:1}80%{opacity:1}100%{transform:translate(var(--go),-34px) scale(1.25);opacity:0}}
.puff{animation:puff .92s ease-out infinite}@keyframes puff{0%{transform:scale(.5);opacity:.9}100%{transform:scale(1.5) translateY(-8px);opacity:0}}
"""


def rays(size, count=26):
    axis = (np.arange(size) - size / 2 + 0.5)
    x, y = np.meshgrid(axis, axis)
    turn = (np.arctan2(y, x) / (2 * np.pi) + 1) * count
    edge = np.clip((np.abs(turn % 1 - 0.5) - 0.25) * np.hypot(x, y) * 2 * np.pi / count + 0.5, 0, 1)
    wall = Image.open(ART / "train/carriage.png").convert("RGB").crop((20, 20, 520, 520)).resize((size, size), Image.LANCZOS)
    colours = [np.asarray(tint(wall, colour, 1.2)).astype(float) for colour in ("#d4502d", "#f3a640")]
    return Image.fromarray((colours[0] * (1 - edge[..., None]) + colours[1] * edge[..., None]).astype(np.uint8))


def walkers():
    found = cutouts("crew-people")
    eyes = {0: ((214, 436), (292, 436)), 1: ((515, 462), (581, 461)), 2: ((888, 285), (963, 285)), 3: ((1251, 471), (1323, 473))}
    drawn = []
    for index, (left, top, image) in enumerate(found):
        body = Puppet(image)
        place = lambda x, y: (x - left, y - top)
        extra = ""
        if index == 2:
            lids = [body.take(polygon(body.size, [place(x - 25, 266), place(x + 23, 266), place(x + 23, 277), place(x - 25, 277)], 0.6)) for x in (886, 963)]
            pupils = [body.take(oval(body.size, place(*spot), (13, 13), 0, 0.6)) for spot in eyes[2]]
            extra = "".join(group("blink", layer(part), place(spot[0], 277)) for part, spot in zip(pupils, eyes[2])) + "".join(group("lid", layer(part)) for part in lids)
        elif index in eyes:
            pupils = [body.take(oval(body.size, place(*spot), (14, 16), 0, 0.6)) for spot in eyes[index]]
            extra = "".join(group(f"blink b{index + 1}", layer(part), place(spot[0], spot[1] + 4)) for part, spot in zip(pupils, eyes[index]))
        drawn.append((image.size, layer(body.image, 86) + extra))
    return drawn


def cloud(x, y, scale, go, delay):
    return f'<g transform="translate({x} {y}) scale({scale})"><g class="steam" style="--go:{go}px;animation-delay:-{delay}s"><path d="M-120 40C-160 40-160-10-112-12C-104-58-40-66-18-32C12-62 72-46 74-8C122-10 126 40 84 40Z" fill="#f7e3bd" stroke="#c98d55" stroke-width="5"/></g></g>'


def stage(name, size, sun, train, places, title, horizon, band):
    width, height = size
    reach = round(2 * max(np.hypot(sun[0] - x, sun[1] - y) for x in (0, width) for y in (0, horizon)) + 40)
    sky = f'<g transform="translate({sun[0]} {sun[1]})"><g class="sun"><image x="{-reach / 2}" y="{-reach / 2}" width="{reach}" height="{reach}" href="{data_uri(rays(900), 58)}"/></g></g>'
    left, top, engine = cutouts("crew-train")[0]
    scale, lift, middle, bottom = train
    lamp = f'<circle class="lamp" cx="{938 - left}" cy="{137 - top}" r="62" fill="#fff0c0"/>'
    drawn_train = f'<g transform="translate({middle - (938 - left) * scale:.0f} {bottom - engine.height * lift:.0f}) scale({scale} {lift})">' + group("engine", layer(engine, 80) + lamp, (938 - left, engine.height)) + "</g>"
    ground = f'<g transform="translate(0 {horizon - 34})"><clipPath id="floor"><path d="M0 34Q{width / 2} -34 {width} 34V{height}H0Z"/></clipPath><g clip-path="url(#floor)">{paper("#7d3a24", (width, height - horizon + 40))}</g></g>'
    steam = "".join(cloud(width * share, bottom + rise, puff, go, delay) for share, rise, puff, go, delay in ((0.1, 0, 1.2, -160, 0), (0.27, 14, 0.95, -120, 3.4), (0.42, 20, 0.8, -60, 6), (0.6, 18, 0.85, 70, 1.8), (0.76, 10, 1, 130, 5), (0.92, 0, 1.2, 170, 7.4)))
    crew = walkers()
    people = ""
    for index, x, floor, grow, step in places:
        (wide, tall), drawing = crew[index]
        people += f'<ellipse cx="{x}" cy="{floor - 4}" rx="{wide * grow * 0.38:.0f}" ry="{15 * grow:.0f}" fill="#3a160c" opacity=".45"/>'
        people += at(round(x - wide * grow / 2), round(floor - tall * grow), group(f"march step{step}", drawing, (wide / 2, tall)), grow)
    line, letters, baseline = band
    strip = f'<g transform="translate(0 {line})">{paper("#f6e6c6", (width, height - line))}<path d="M0 3H{width}" stroke="{INK}" stroke-width="6"/></g>'
    centres = [width * share for share in (0.2, 0.5, 0.8)]
    dots = "".join(f'<circle cx="{width * share}" cy="{baseline - letters * 0.05:.0f}" r="7" fill="{BUTTER}" stroke="{INK}" stroke-width="3"/>' for share in (0.35, 0.65))
    words = headline("agent-skills", title[0], width / 2, title[1])
    publish(name, size, TITLE, STYLE, sky + drawn_train + steam + ground + people + words + strip + dots + facts(FACTS, centres, baseline, letters, letters * 0.52))


stage("agent-skills.svg", (1774, 1250), (887, 700), (1.06, 0.9, 887, 930), [(0, 250, 1052, 1, 1), (1, 548, 1076, 0.96, 2), (3, 1240, 1076, 0.98, 3), (4, 1532, 1052, 0.96, 4), (2, 890, 1094, 1.06, 1)], (196, 200), 910, (1110, 66, 1186))
stage("agent-skills-phone.svg", (800, 1240), (400, 640), (0.66, 0.66, 400, 800), [(0, 128, 948, 0.66, 1), (4, 676, 948, 0.66, 4), (1, 212, 1050, 0.72, 2), (3, 610, 1050, 0.72, 3), (2, 410, 1060, 0.86, 1)], (106, 180), 790, (1074, 70, 1160))
