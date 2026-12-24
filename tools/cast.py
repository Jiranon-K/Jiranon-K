from PIL import Image

from cutout import cut_away, lift, oval, pieces, polygon, remove_green, repaint
from kit import data_uri
from motion import drawing
from rig import Puppet, group, layer

SHEETS = {}
FOLIAGE = {"landmarks", "river", "props"}


def sheet(art, name):
    key = (str(art), name)
    if key not in SHEETS:
        found = pieces(remove_green(Image.open(art / f"train/{name}.png"), name in FOLIAGE))
        SHEETS[key] = [image for _, _, image in sorted(found, key=lambda item: item[0])]
    return SHEETS[key]


def blinking(parts, centres, name):
    return "".join(group(name, layer(part), centre) for part, centre in zip(parts, centres))


def man(art):
    body = Puppet(sheet(art, "cast")[0])
    head = body.behead(
        [(0, 0), (271, 0), (271, 205), (246, 208), (232, 222), (214, 238), (188, 249), (160, 253), (128, 251), (100, 243), (80, 226), (56, 226), (32, 206), (0, 190)],
        [(88, 246), (96, 232), (186, 232), (190, 250), (182, 262), (92, 262)],
    )
    pupils = [head.take(oval(head.size, centre, radii, 0, 0.6)) for centre, radii in (((125, 200), (13, 12)), ((201, 199), (12, 12)))]
    lids = [head.take(polygon(head.size, box, 0.6)) for box in ([(95, 182), (146, 182), (146, 192), (95, 192)], [(183, 180), (224, 180), (224, 190), (183, 190)])]
    hand = body.take(oval(body.size, (109, 380), (29, 21), 0, 0.8))
    eyes = blinking(pupils, [(125, 190), (201, 189)], "blink") + "".join(group("lid", layer(part)) for part in lids)
    face = layer(head.image, 88) + eyes
    return group("breathe", layer(body.image, 86) + group("type", layer(hand)) + group("man-head", face, (140, 246)), (136, 480))


def sleepy_dog(art):
    body = Puppet(sheet(art, "cast")[1])
    head = body.behead(
        [(0, 0), (240, 0), (240, 120), (214, 135), (206, 152), (188, 177), (166, 189), (150, 193), (86, 193), (85, 204), (50, 203), (20, 188), (0, 160)],
        [(38, 206), (40, 178), (184, 166), (192, 182), (170, 196), (86, 200)],
    )
    mouth = head.take(oval(head.size, (107, 149), (11, 11), 0, 0.8))
    face = layer(head.image, 86) + group("yawn", layer(mouth), (107, 149))
    return group("breathe late", layer(body.image) + group("nod", face, (112, 196)), (120, 320))


def planning_dog(art):
    body = Puppet(sheet(art, "cast")[2])
    paw = body.take(polygon(body.size, [(66, 180), (80, 176), (92, 186), (126, 228), (129, 249), (116, 246), (100, 232), (98, 240), (84, 250), (68, 246), (61, 232), (61, 218), (70, 206), (88, 206)], 0.8))
    head = body.behead(
        [(0, 0), (270, 0), (270, 130), (250, 135), (236, 168), (215, 188), (190, 201), (150, 209), (110, 208), (75, 199), (45, 185), (22, 158), (0, 140)],
        [(60, 200), (60, 184), (206, 184), (206, 200), (150, 214), (100, 214)],
    )
    head.image = repaint(head.image, [(60, 172), (84, 168), (112, 190), (112, 204), (80, 200), (62, 194)], (120, 184, 180, 196), 2)
    body.image = repaint(body.image, [(56, 204), (100, 200), (98, 236), (58, 246)], (38, 222, 58, 240), 1.6)
    body.image = repaint(body.image, [(100, 202), (134, 206), (134, 233), (94, 234)], (140, 222, 184, 230), 1.6)
    body.image = repaint(body.image, [(70, 236), (182, 238), (188, 252), (238, 250), (250, 289), (50, 289), (62, 250)], (70, 282, 230, 291), 0.7)
    eyes = head.eyes(((125, 154), (10, 12)), ((187, 148), (10, 12)))
    face = layer(head.image, 86) + group("follow", blinking(eyes, [(125, 158), (187, 152)], "blink b2"))
    edge = '<path d="M61 248 69 234H124" fill="none" stroke="#93582f" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round"/>'
    fur = lift(sheet(art, "cast")[2].crop((66, 62, 206, 106)), polygon((140, 44), [(0, 6), (90, 5), (126, 1), (132, 40), (96, 41), (0, 30)], 0.8))
    sleeve = f'<image x="-46" y="206" width="140" height="44" href="{data_uri(fur, 84)}"/><path d="M-10 236Q36 247 70 246" fill="none" stroke="#93582f" stroke-width="4.4"/>'
    clip = '<linearGradient id="fade"><stop offset=".02" stop-color="#000"/><stop offset=".14" stop-color="#fff"/></linearGradient><mask id="shoulder" maskUnits="userSpaceOnUse" x="46" y="190" width="230" height="110"><rect x="46" y="190" width="230" height="110" fill="url(#fade)"/></mask>'
    arm = '<g mask="url(#shoulder)">' + group("sketch", sleeve) + "</g>" + group("sketch", layer(paw))
    return clip + group("breathe slow", layer(body.image) + edge + drawing() + group("tilt", face, (134, 204)) + arm, (134, 325))


def typing_dog(art):
    body = Puppet(sheet(art, "cast")[3])
    paw = body.take(oval(body.size, (83, 240), (21, 21), 0, 0.8))
    ear = lambda points: polygon(body.size, points, 1.2)
    eyes = body.eyes(((100, 143), (10, 11)), ((170, 143), (10, 11)))
    left = body.image.copy()
    left_ear = Puppet(left).take(ear([(24, 70), (26, 0), (70, 0), (104, 34), (88, 52), (40, 76)]))
    body.image = cut_away(body.image, ear([(20, 40), (20, 0), (80, 0), (98, 24), (84, 30), (40, 50)]))
    whole = layer(body.image, 86) + group("ear", layer(left_ear), (62, 60)) + blinking(eyes, [(100, 146), (170, 146)], "blink b3") + group("type quick", layer(paw))
    return group("breathe late", whole, (124, 325))


def checking_dog(art):
    body = Puppet(sheet(art, "cast")[4])
    outline = polygon(body.size, [(78, 150), (82, 124), (100, 109), (124, 108), (145, 120), (154, 142), (152, 162), (138, 180), (112, 184), (104, 200), (108, 216), (100, 232), (80, 240), (62, 232), (56, 212), (68, 194), (88, 192), (94, 178), (82, 168)], 0.8)
    glass = Puppet(body.take(outline))
    pupil = glass.take(oval(glass.size, (129, 151), (9, 10), 0, 0.6))
    glass.image = repaint(glass.image, [(116, 138), (134, 136), (139, 146), (139, 158), (131, 166), (116, 166)], (104, 148, 116, 164), 1.2)
    body.image = repaint(body.image, [(72, 118), (156, 136), (158, 176), (140, 186), (106, 190), (76, 176)], (48, 130, 70, 160), 2)
    body.image = repaint(body.image, [(86, 106), (156, 100), (158, 132), (124, 126), (98, 113)], (90, 96, 114, 106), 2)
    moving = layer(glass.image, 86) + group("peer", layer(pupil))
    return group("breathe slow", layer(body.image) + group("inspect", moving, (82, 216)), (126, 325))


def dreaming_dog(art):
    body = Puppet(sheet(art, "cast")[5])
    head = body.behead(
        [(0, 0), (262, 0), (262, 60), (214, 100), (208, 130), (190, 158), (158, 188), (128, 205), (100, 212), (62, 217), (36, 208), (16, 190), (0, 160)],
        [(50, 220), (60, 200), (150, 172), (168, 178), (150, 200), (110, 216)],
    )
    bubble = '<g class="bubble" style="transform-origin:78px 137px"><circle cx="58" cy="152" r="22" fill="#cfe6e4" fill-opacity=".72" stroke="#5a8f8d" stroke-width="3"/><path d="M46 146q3-8 11-9" fill="none" stroke="#fdf6e6" stroke-width="4" stroke-linecap="round"/></g>'
    return group("breathe", layer(body.image) + group("doze", layer(head.image, 86) + bubble, (120, 205)), (140, 285))
