from PIL import Image

from cast import sheet
from cutout import cut_away, lift, oval, polygon
from kit import data_uri, text_path
from motion import LIFE
from poster import ART, BUTTER, CREAM, FONT, INK, NAVY, RUST, TEAL, TITLE_FONT, cutouts, label, paper, publish
from rig import Puppet, at, group, layer

TITLE = "Train ticket. Passenger: Jiranon Kuntong. Class: Software Developer. From: Bangkok, Thailand. On GitHub since 2023."
FIELDS = (("PASSENGER", "Jiranon Kuntong"), ("CLASS", "Software Developer"), ("FROM", "Bangkok, Thailand"), ("ON GITHUB SINCE", "2023"))
STYLE = LIFE + """
.hi{animation:hi 5.4s cubic-bezier(.45,0,.55,1) infinite}@keyframes hi{0%,46%,100%{transform:rotate(0)}8%{transform:rotate(-11deg)}16%{transform:rotate(9deg)}24%{transform:rotate(-10deg)}32%{transform:rotate(8deg)}40%{transform:rotate(-4deg)}}
.stampdown{animation:stampdown 9s infinite}@keyframes stampdown{0%,8%{transform:scale(1.9) rotate(-26deg);opacity:0;animation-timing-function:cubic-bezier(.7,0,1,.6)}13%{transform:scale(.94) rotate(-14deg);opacity:1;animation-timing-function:ease-out}16%,92%{transform:scale(1) rotate(-14deg);opacity:1}98%,100%{transform:scale(1) rotate(-14deg);opacity:0}}
.peekout{animation:peekout 6.4s cubic-bezier(.45,0,.55,1) infinite}@keyframes peekout{0%,20%,100%{transform:none}45%,70%{transform:translate(9px,-7px) rotate(3deg)}}
"""


def portrait():
    left, top, image = cutouts("pass-man")[0]
    move = lambda points: [(x - left, y - top) for x, y in points]
    body = Puppet(image)
    hand_mask = polygon(body.size, move([(500, 440), (556, 400), (622, 404), (668, 450), (650, 530), (630, 566), (592, 572), (552, 566), (528, 540)]), 0.7)
    hand = lift(body.image, hand_mask)
    body.image = cut_away(body.image, hand_mask, polygon(body.size, move([(545, 556), (640, 556), (640, 585), (545, 585)]), 1))
    lids = [body.take(polygon(body.size, move(box), 0.6)) for box in ([(770, 319), (856, 319), (856, 341), (770, 341)], [(924, 314), (1000, 314), (1000, 335), (924, 335)])]
    spots = move([(818, 354), (954, 350), (1064, 396), (1130, 436)])
    pupils = [body.take(oval(body.size, spot, (23, 24) if index < 2 else (17, 18), 0, 0.7)) for index, spot in enumerate(spots)]
    mouth_spot = move([(824, 650)])[0]
    mouth = body.take(oval(body.size, mouth_spot, (17, 17), 0, 0.8))
    eyes = "".join(group("blink" if index < 2 else "blink b3", layer(part), (spot[0], spot[1] - (18 if index < 2 else -4))) for index, (part, spot) in enumerate(zip(pupils, spots)))
    whole = layer(body.image, 84) + eyes + "".join(group("lid", layer(part)) for part in lids) + group("yawn", layer(mouth), mouth_spot) + group("hi", layer(hand), move([(592, 566)])[0])
    return body.size, group("breathe slow", whole, (body.size[0] / 2, body.size[1]))


def shape(width, height, notch, cut, across):
    corner = 34
    if across:
        return f"M{corner} 0H{width - corner}A{corner} {corner} 0 0 0 {width} {corner}V{cut - notch}A{notch} {notch} 0 0 0 {width} {cut + notch}V{height - corner}A{corner} {corner} 0 0 0 {width - corner} {height}H{corner}A{corner} {corner} 0 0 0 0 {height - corner}V{cut + notch}A{notch} {notch} 0 0 0 0 {cut - notch}V{corner}A{corner} {corner} 0 0 0 {corner} 0Z"
    return f"M{corner} 0H{cut - notch}A{notch} {notch} 0 0 0 {cut + notch} 0H{width - corner}A{corner} {corner} 0 0 0 {width} {corner}V{height - corner}A{corner} {corner} 0 0 0 {width - corner} {height}H{cut + notch}A{notch} {notch} 0 0 0 {cut - notch} {height}H{corner}A{corner} {corner} 0 0 0 0 {height - corner}V{corner}A{corner} {corner} 0 0 0 {corner} 0Z"


def paw(x, y, scale):
    pads = '<ellipse cx="0" cy="26" rx="42" ry="34"/><ellipse cx="-50" cy="-14" rx="16" ry="22" transform="rotate(-24 -50 -14)"/><ellipse cx="-18" cy="-38" rx="16" ry="23"/><ellipse cx="18" cy="-38" rx="16" ry="23"/><ellipse cx="50" cy="-14" rx="16" ry="22" transform="rotate(24 50 -14)"/>'
    rings = '<circle r="104" fill="none" stroke-width="9"/><circle r="88" fill="none" stroke-width="3.5" stroke-dasharray="13 8"/>'
    return at(x, y, group("stampdown", f'<g fill="{RUST}" stroke="none" opacity=".88">{pads}</g><g stroke="{RUST}" opacity=".88">{rings}</g>'), scale)


def little_train(x, y, length, width):
    train = sheet(ART, "train-side")[0].resize((width, round(238 * width / 1534 * 336 / 238)), Image.LANCZOS)
    line = f'<path d="M{x} {y}h{length}" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-dasharray="2 17"/><circle cx="{x}" cy="{y}" r="11" fill="{BUTTER}" stroke="{INK}" stroke-width="5"/><circle cx="{x + length}" cy="{y}" r="11" fill="{RUST}" stroke="{INK}" stroke-width="5"/>'
    move = f".chug{{animation:chug 13s cubic-bezier(.45,0,.4,1) infinite}}@keyframes chug{{0%,6%{{transform:none}}80%,94%{{transform:translateX({length - width}px)}}94.01%,100%{{transform:none}}}}.fadeout{{animation:fadeout 13s linear infinite}}@keyframes fadeout{{0%{{opacity:0}}4%,89%{{opacity:1}}93%,100%{{opacity:0}}}}"
    return move, line + f'<g class="fadeout"><g class="chug"><image x="{x}" y="{y - train.height + 6}" width="{width}" height="{train.height}" href="{data_uri(train, 84)}"/></g></g>'


def window(x, y, width, height, scale, drop):
    (wide, tall), drawing = portrait()
    beams = "".join(f'<path d="M{width / 2} {height * 0.62}L{width / 2 + 900 * c1:.0f} {height * 0.62 + 900 * s1:.0f} {width / 2 + 900 * c2:.0f} {height * 0.62 + 900 * s2:.0f}Z"/>' for c1, s1, c2, s2 in BEAMS)
    frame = f'<rect width="{width}" height="{height}" rx="26" fill="none" stroke="{INK}" stroke-width="9"/>'
    return at(x, y, f'<clipPath id="photo"><rect width="{width}" height="{height}" rx="26"/></clipPath><g clip-path="url(#photo)">{paper(TEAL, (width, height))}<g fill="{BUTTER}" opacity=".5">{beams}</g>{at(round(width / 2 - wide * scale / 2), round(height - tall * scale + drop), drawing, scale)}</g>{frame}')


def beam_list(count=14):
    from math import cos, pi, sin

    step = 2 * pi / count
    return [(cos(index * step), sin(index * step), cos((index + 0.5) * step), sin((index + 0.5) * step)) for index in range(count)]


BEAMS = beam_list()


def field(name, value, x, y, small, large, fill=NAVY):
    return label(name, small, x, y, fill=RUST, tracking=small * 0.12) + label(value, large, x, y + large * 1.12, fill=fill, font=TITLE_FONT)


def base(width, height, notch, cut, across):
    outline = shape(width, height, notch, cut, across)
    fold = f"M44 {cut}H{width - 44}" if across else f"M{cut} 44V{height - 44}"
    inside = f'<clipPath id="ticket"><path d="{outline}"/></clipPath><g clip-path="url(#ticket)">{paper("#f7e8c9", (width, height))}'
    edge = f'</g><path d="{outline}" fill="none" stroke="{INK}" stroke-width="10"/><path d="{fold}" stroke="{INK}" stroke-width="6" stroke-dasharray="4 18" stroke-linecap="round"/>'
    return inside, edge


def wide():
    width, height, cut = 1774, 800, 1440
    inside, edge = base(width, height, 40, cut, False)
    band = f'<clipPath id="band"><rect width="{width}" height="112"/></clipPath><g clip-path="url(#band)">{paper(RUST, (width, 130))}</g><path d="M0 112H{width}" stroke="{INK}" stroke-width="7"/>'
    head = label("BANGKOK EXPRESS", 52, 66, 76, fill=CREAM, font=TITLE_FONT, tracking=5)
    rows = field(*FIELDS[0], 610, 190, 28, 84) + field(*FIELDS[1], 610, 346, 28, 66) + field(*FIELDS[2], 610, 488, 28, 46) + field(*FIELDS[3], 1130, 488, 28, 46)
    move, train = little_train(626, 726, 750, 360)
    stub = f'<g transform="translate({cut + 92} 744) rotate(-90)">{label("SOFTWARE DEVELOPER", 26, 0, 0, fill=RUST, tracking=3)}{label("J. Kuntong", 60, 0, 76, fill=NAVY, font=TITLE_FONT)}</g>'
    publish("ticket.svg", (width, height), TITLE, STYLE + move, inside + band + head + window(60, 158, 492, 584, 0.66, 8) + rows + train + stub + edge + paw(1612, 246, 0.98))


def phone():
    width, height, cut = 800, 1530, 1300
    inside, edge = base(width, height, 32, cut, True)
    band = f'<clipPath id="band"><rect width="{width}" height="106"/></clipPath><g clip-path="url(#band)">{paper(RUST, (width, 130))}</g><path d="M0 106H{width}" stroke="{INK}" stroke-width="7"/>'
    head = label("BANGKOK EXPRESS", 50, width / 2, 72, fill=CREAM, font=TITLE_FONT, anchor="middle", tracking=3)
    rows = "".join(field(*FIELDS[index], 54, y, 32, large) for index, y, large in ((0, 716, 73), (1, 862, 58), (2, 994, 58), (3, 1126, 58)))
    move, train = little_train(70, 1466, 420, 230)
    publish("ticket-phone.svg", (width, height), TITLE, STYLE + move, inside + band + head + window(54, 150, 692, 500, 0.62, 30) + rows + train + edge + paw(640, 1410, 0.78))


wide()
phone()
