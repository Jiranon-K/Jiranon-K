import math

import numpy as np
from PIL import Image

from cutout import polygon, repaint
from motion import PORTERS
from poster import BUTTER, CREAM, INK, NAVY, RUST, TEAL, art, publish, sticker
from rig import Puppet, blinks, group, growing, layer

BLUE, GREEN = "#285a86", "#3f7a4e"
SHELF = (
    ("React", CREAM, BLUE), ("Go", TEAL, CREAM), ("Rust", RUST, CREAM), ("FastAPI", CREAM, NAVY), ("Tailwind\nCSS", BUTTER, NAVY),
    ("PostgreSQL", CREAM, BLUE), ("TiDB", CREAM, RUST), ("Redis", RUST, CREAM), ("Docker", NAVY, CREAM), ("Playwright", CREAM, GREEN),
    ("Claude\nCode", RUST, CREAM), ("Codex", CREAM, INK), ("Vitest", TEAL, CREAM), ("GitLab\nCI", NAVY, BUTTER), ("GitHub\nActions", CREAM, INK),
)
TITLE = "A railway baggage car with its side open. Every suitcase on the shelves has a sticker: " + ", ".join(word.replace("\n", " ") for word, _, _ in SHELF) + ". The developer and two shibas carry in three more: MCP, Bash and Bun."
STYLE = PORTERS + """
.lift{animation:lift 3.8s cubic-bezier(.45,0,.55,1) infinite alternate}@keyframes lift{0%,12%{transform:none}100%{transform:scale(1.006,1.014)}}
.reach{animation:reach 3.8s cubic-bezier(.45,0,.55,1) infinite alternate}@keyframes reach{0%,12%{transform:none}100%{transform:scale(1.022)}}
.shut{animation:shut 5.6s cubic-bezier(.4,0,.6,1) infinite;animation-delay:-1.4s}@keyframes shut{0%,93%,100%{transform:none}96%{transform:scaleY(.08)}}
"""


def placed(x, y, turn, body):
    return f'<g transform="translate({x} {y}) rotate({turn})">{body}</g>'


def shelf_sticker(word, paint, ink, seed, size, slim, letters):
    if len(word) > 8 and "\n" not in word:
        return sticker(word, *slim, paint, ink, seed, letters, share=0.84)
    pill = word in ("Go", "Redis", "Codex")
    return sticker(word, *size, paint, ink, seed, letters, size[1] // 2 - 4 if pill else None, share=0.72)


def shelf_stickers(columns, rows, size, slim, letters):
    turns = (-4, 3, -2, 4, -3, 2, 3)
    drawn = ""
    for index, (word, paint, ink) in enumerate(SHELF):
        row, column = divmod(index, len(columns))
        turn = turns[index % 7] / (2 if len(word) == 10 else 1)
        body = shelf_sticker(word, paint, ink, index + 1, size, slim, letters)
        drawn += placed(columns[column], rows[row], turn, group("tag", body, (0, 0), f"animation-delay:-{10 - (row + column) * 0.55:.2f}s"))
    return drawn


def small(word, paint, ink, seed, size, letters, spot, turn=0):
    doubled = sticker(word, size[0] * 2, size[1] * 2, paint, ink, seed, letters * 2, share=0.86, framed=False)
    return placed(*spot, turn, f'<g transform="scale(.5)">{doubled}</g>')


def blinking(scene, eyes, radii):
    whites = [(x + 9, y - 3, x + 12, y + 3) for x, y in eyes]
    original = scene.image
    pupils = blinks(scene, eyes, radii)
    for (x, y), white in zip(eyes, whites):
        ring = [(x + 11 * math.cos(step * math.pi / 8), y + 12 * math.sin(step * math.pi / 8)) for step in range(16)]
        clean = repaint(original, ring, white)
        patch = polygon(scene.size, ring, 1)
        scene.image = Image.composite(clean, scene.image, Image.fromarray(patch))
    return pupils


def extend_rails(image, outline):
    pixels = np.asarray(image).copy()
    rows = np.arange(440, 560)
    pixels[rows] = pixels[606 - (rows - 440) % 44]
    kept = polygon(image.size, outline, 1)
    return Image.composite(Image.fromarray(pixels), image, Image.fromarray(kept))


def wide():
    scene = Puppet(art("rack").convert("RGBA"))
    pupils = blinking(scene, ((1452, 322), (1492, 337)), (10, 11))
    picture = scene.image
    sleeper = growing(picture, "swell", [(688, 122), (700, 84), (728, 74), (734, 46), (784, 42), (786, 26), (832, 38), (858, 34), (878, 4), (900, 10), (914, 42), (946, 84), (946, 118), (960, 146), (938, 162), (914, 152), (806, 150), (784, 162), (756, 150), (712, 146)], (826, 156))
    bubble = growing(picture, "blow", [(934, 106), (946, 76), (968, 60), (994, 78), (992, 104), (970, 118), (946, 116)], (930, 112), 1)
    porter = growing(picture, "heave", [(52, 508), (88, 504), (98, 474), (148, 459), (194, 480), (222, 508), (244, 552), (246, 566), (276, 576), (272, 672), (282, 690), (276, 712), (208, 724), (200, 752), (216, 770), (208, 792), (180, 802), (150, 760), (100, 748), (84, 790), (54, 798), (34, 776), (48, 736), (68, 724), (54, 690), (70, 656), (78, 644), (56, 606), (56, 560)], (130, 796)).replace("</g>", small("MCP", NAVY, CREAM, 3, (92, 42), 27, (207, 611), -2) + small("Bash", CREAM, INK, 6, (82, 46), 27, (208, 681), 2) + "</g>")
    reacher = growing(picture, "reach", [(1392, 300), (1416, 262), (1430, 226), (1456, 232), (1472, 254), (1498, 262), (1536, 254), (1540, 290), (1532, 336), (1516, 360), (1526, 390), (1504, 404), (1482, 392), (1464, 376), (1464, 408), (1446, 418), (1424, 398), (1396, 376), (1398, 340)], (1440, 390)).replace("</g>", pupils + "</g>")
    man = growing(picture, "lift", [(1446, 440), (1474, 424), (1474, 408), (1516, 394), (1534, 408), (1560, 406), (1564, 396), (1576, 380), (1602, 350), (1660, 334), (1728, 334), (1760, 384), (1773, 436), (1766, 498), (1724, 532), (1684, 536), (1668, 560), (1670, 632), (1730, 744), (1728, 770), (1694, 806), (1664, 798), (1640, 720), (1638, 806), (1560, 808), (1560, 788), (1582, 764), (1574, 590), (1518, 546), (1464, 520), (1454, 480)], (1640, 806)).replace("</g>", small("Bun", CREAM, RUST, 9, (94, 56), 34, (1508, 458), -11) + "</g>")
    ground = extend_rails(picture, [(1440, 497), (1530, 497), (1530, 548), (1440, 548)])
    ground = repaint(ground, [(1548, 404), (1580, 390), (1606, 356), (1660, 338), (1724, 338), (1756, 388), (1770, 436), (1762, 494), (1720, 528), (1690, 540), (1548, 540)], (1560, 270, 1740, 330))
    ground = repaint(ground, [(56, 510), (92, 508), (102, 478), (148, 464), (190, 484), (218, 512), (240, 556), (240, 640), (56, 640)], (40, 300, 230, 440))
    publish("rack.svg", (1774, 887), TITLE, STYLE, layer(ground, 82) + sleeper + bubble + porter + reacher + man + shelf_stickers((463, 670, 874, 1076, 1271), (297, 455, 610), (166, 94), (186, 72), 38))


def phone():
    scene = Puppet(art("rack-phone").convert("RGBA"))
    pupils = blinking(scene, ((485, 1264), (540, 1264)), (10, 11))
    picture = scene.image
    sleeper = growing(picture, "swell", [(342, 130), (356, 100), (384, 92), (390, 66), (440, 56), (446, 30), (496, 42), (524, 36), (544, 8), (566, 14), (580, 44), (612, 88), (612, 130), (634, 152), (620, 174), (592, 172), (578, 160), (466, 160), (452, 176), (424, 172), (410, 158), (364, 160)], (490, 170))
    bubble = growing(picture, "blow", [(600, 112), (612, 80), (636, 64), (664, 80), (664, 106), (642, 122), (616, 120)], (596, 112), 1)
    porter = growing(picture, "heave", [(192, 1188), (212, 1180), (222, 1150), (268, 1136), (304, 1148), (320, 1166), (340, 1190), (366, 1238), (366, 1262), (396, 1268), (404, 1318), (410, 1390), (330, 1412), (344, 1444), (326, 1466), (298, 1462), (268, 1424), (222, 1418), (216, 1456), (190, 1464), (174, 1440), (190, 1406), (206, 1394), (192, 1370), (210, 1326), (232, 1306), (198, 1270)], (260, 1462)).replace("</g>", small("MCP", NAVY, CREAM, 3, (96, 42), 30, (344, 1301), -9) + small("Bash", CREAM, INK, 6, (94, 52), 33, (351, 1371), -8) + "</g>")
    reader = growing(picture, "lift", [(432, 1258), (448, 1210), (456, 1170), (482, 1168), (504, 1190), (530, 1190), (556, 1166), (576, 1176), (582, 1212), (600, 1250), (594, 1296), (572, 1316), (596, 1336), (598, 1386), (570, 1410), (566, 1464), (516, 1464), (514, 1420), (508, 1464), (464, 1464), (462, 1408), (432, 1384), (434, 1334), (456, 1314), (438, 1292)], (515, 1464)).replace("</g>", pupils + "</g>")
    man = growing(picture, "lift", [(620, 1200), (642, 1186), (650, 1170), (690, 1164), (716, 1182), (718, 1146), (750, 1124), (752, 1096), (800, 1096), (856, 1100), (878, 1130), (896, 1166), (876, 1220), (850, 1256), (816, 1262), (820, 1352), (836, 1430), (848, 1462), (790, 1472), (766, 1400), (752, 1470), (688, 1470), (690, 1450), (716, 1424), (714, 1318), (666, 1286), (632, 1274)], (768, 1470)).replace("</g>", small("Bun", CREAM, RUST, 9, (86, 58), 38, (672, 1222), -9) + "</g>")
    publish("rack-phone.svg", (1024, 1536), TITLE, STYLE, layer(picture, 78) + sleeper + bubble + porter + reader + man + shelf_stickers((239, 514, 791), (318, 492, 658, 821, 984), (214, 106), (246, 82), 52))


wide()
phone()
