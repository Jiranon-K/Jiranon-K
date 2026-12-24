from cast import blinking, sheet
from cutout import cut_away, lift, oval, polygon, repaint
from rig import Puppet, group, layer


def simple(image, eyes, rhythm, blink):
    body = Puppet(image)
    pupils = body.eyes(*eyes)
    centres = [(centre[0], centre[1] + 3) for centre, _ in eyes]
    return group(f"breathe {rhythm}", layer(body.image) + blinking(pupils, centres, f"blink {blink}"), (body.size[0] // 2, body.size[1]))


def postman(art):
    return simple(sheet(art, "crew")[0], (((123, 188), (14, 17)), ((206, 187), (14, 17))), "", "")


def planner(art):
    return simple(sheet(art, "crew")[1], (((112, 162), (16, 19)), ((190, 162), (16, 19))), "late", "b2")


def builder(art):
    body = Puppet(sheet(art, "crew")[2])
    hammer = body.take(polygon(body.size, [(72, 206), (92, 187), (146, 238), (128, 259), (108, 248), (101, 262), (96, 284), (72, 297), (54, 316), (40, 300), (62, 284), (42, 270), (46, 246), (74, 234), (86, 238), (98, 226)], 0.8))
    body.image = repaint(body.image, [(64, 226), (104, 232), (108, 257), (150, 257), (150, 284), (104, 284), (74, 312), (54, 306)], (120, 268, 180, 282), 1.2)
    body.image = repaint(body.image, [(24, 234), (70, 232), (98, 252), (98, 288), (62, 298), (28, 290)], (18, 250, 38, 282), 2)
    body.image = repaint(body.image, [(106, 232), (150, 232), (150, 255), (108, 255)], (146, 242, 186, 254), 1)
    body.image = repaint(body.image, [(68, 194), (96, 184), (124, 200), (148, 216), (148, 230), (110, 228), (76, 218)], (150, 200, 210, 218), 1.4)
    eyes = body.eyes(((118, 167), (13, 15)), ((192, 167), (13, 15)))
    seams = '<path d="M106 234 104 257H150M100 246Q104 284 62 299" fill="none" stroke="#4b2a1b" stroke-width="4.6" stroke-linecap="round"/>'
    whole = layer(body.image) + seams + blinking(eyes, [(118, 170), (192, 170)], "blink b3") + group("hammer", layer(hammer), (50, 262))
    return group("breathe slow", whole, (136, 461))


def tester(art):
    body = Puppet(sheet(art, "crew")[3])
    glass = body.take(polygon(body.size, [(68, 166), (74, 143), (90, 128), (111, 123), (134, 129), (150, 146), (154, 167), (146, 189), (128, 204), (106, 208), (100, 222), (106, 240), (98, 262), (80, 272), (56, 268), (44, 246), (46, 226), (62, 212), (84, 214), (92, 202), (76, 190)], 0.8))
    body.image = repaint(body.image, [(60, 150), (90, 136), (158, 150), (158, 204), (110, 216), (60, 210)], (20, 160, 60, 196), 2)
    body.image = repaint(body.image, [(74, 122), (150, 118), (158, 152), (124, 146), (90, 134)], (80, 104, 116, 120), 2)
    body.image = repaint(body.image, [(40, 220), (90, 216), (108, 232), (100, 268), (60, 276), (40, 262)], (24, 240, 42, 270), 2)
    return group("breathe late", layer(body.image) + group("inspect gentle", layer(glass), (74, 244)), (138, 461))


def stamper(art):
    body = Puppet(sheet(art, "crew")[4])
    head = body.behead(
        [(0, 0), (310, 0), (310, 196), (282, 222), (262, 250), (236, 268), (180, 277), (124, 268), (94, 254), (78, 252), (46, 232), (38, 205), (0, 196)],
        [(106, 262), (112, 246), (232, 246), (222, 276), (180, 286), (124, 280)],
    )
    lids = [head.take(polygon(head.size, box, 0.6)) for box in ([(115, 194), (169, 194), (169, 205), (115, 205)], [(212, 191), (257, 191), (257, 203), (212, 203)])]
    pupils = [head.take(oval(head.size, centre, (13, 13), 0, 0.6)) for centre in ((146, 215), (231, 213))]
    stamp = body.take(polygon(body.size, [(161, 346), (166, 326), (190, 316), (214, 325), (221, 344), (208, 366), (212, 394), (217, 402), (212, 415), (170, 415), (164, 405), (140, 411), (124, 392), (124, 370), (144, 350)], 0.8))
    body.image = repaint(body.image, [(122, 312), (224, 312), (224, 402), (122, 402)], (230, 330, 262, 372), 3)
    body.image = repaint(body.image, [(134, 406), (226, 402), (232, 416), (160, 426), (134, 418)], (180, 416, 250, 424), 1)
    face = layer(head.image, 86) + blinking(pupils, [(146, 200), (231, 199)], "blink") + "".join(group("lid", layer(part)) for part in lids)
    return group("breathe slow", layer(body.image, 84) + group("stamp", layer(stamp), (190, 414)) + group("man-head", face, (176, 270)), (155, 668))


def conductor(art):
    body = Puppet(sheet(art, "peek")[0])
    mask = polygon(body.size, [(0, 286), (160, 248), (176, 262), (188, 344), (158, 356), (164, 392), (150, 440), (120, 464), (84, 462), (58, 432), (54, 392), (74, 372), (22, 386)], 0.8)
    ticket = lift(body.image, mask)
    body.image = cut_away(body.image, mask, polygon(body.size, [(74, 258), (200, 244), (200, 404), (160, 404), (112, 370), (84, 322), (74, 284)], 1.5))
    body.image = repaint(body.image, [(82, 272), (178, 258), (204, 262), (204, 396), (162, 398), (116, 368), (90, 322)], (190, 330, 240, 390), 3)
    eyes = body.eyes(((252, 302), (20, 22)), ((385, 311), (19, 21)))
    whole = layer(body.image, 84) + blinking(eyes, [(252, 306), (385, 315)], "blink b2") + group("wave", layer(ticket), (110, 440))
    return group("breathe", whole, (256, 627))


def knight(art):
    body = Puppet(sheet(art, "peek")[1])
    head = body.behead(
        [(60, 0), (548, 0), (548, 240), (506, 250), (486, 300), (452, 344), (400, 368), (322, 381), (240, 374), (182, 358), (146, 347), (112, 324), (82, 298), (64, 262), (60, 236)],
        [(160, 330), (476, 326), (462, 352), (400, 386), (322, 396), (236, 388), (168, 362)],
    )
    eyes = head.eyes(((253, 266), (20, 22)), ((384, 262), (20, 22)))
    face = layer(head.image, 84) + blinking(eyes, [(253, 270), (384, 266)], "blink b3")
    return group("breathe late", layer(body.image, 84) + group("tilt", face, (320, 370)), (274, 600))


def ringer(art):
    body = Puppet(sheet(art, "peek")[2])
    mouth = body.take(oval(body.size, (248, 304), (21, 24), 0, 0.8))
    body.image = repaint(body.image, [(252, 450), (344, 434), (352, 446), (320, 496), (284, 498)], (262, 500, 340, 540), 1.5)
    hands = (
        '<g fill="none" stroke="#6b4327" stroke-width="10" stroke-linecap="round"><path class="hour" d="M300 485V449"/><path class="minute" d="M300 485V436"/></g>'
        '<circle cx="300" cy="485" r="10" fill="#f0a93d" stroke="#6b4327" stroke-width="6"/>'
    )
    return group("breathe slow", layer(body.image, 84) + group("yawn", layer(mouth), (248, 304)) + hands, (242, 598))
