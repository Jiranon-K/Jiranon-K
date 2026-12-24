from cutout import polygon
from motion import PORTERS
from poster import BUTTER, CREAM, INK, NAVY, RUST, TEAL, art, publish, sticker
from rig import Puppet, blinks, group, growing, layer

TITLE = "A trolley of old suitcases with travel stickers: TypeScript, JavaScript, Python, Next.js, Angular, Express, MongoDB, GraphQL, MySQL and Git. One shiba pushes, one sleeps on top."
WORDS = ("TypeScript", "JavaScript", "Python", "Next.js", "Angular", "Express", "MongoDB", "GraphQL", "MySQL", "Git")
PAINT = ((CREAM, "#285a86"), (NAVY, BUTTER), (TEAL, CREAM), (CREAM, INK), (RUST, CREAM), (CREAM, TEAL), (CREAM, "#3f7a4e"), (RUST, CREAM), (BUTTER, NAVY), (CREAM, RUST))


def tags(spots, size, letters, turns):
    drawn = ""
    for index, ((x, y), word) in enumerate(zip(spots, WORDS)):
        paint, ink = PAINT[index]
        small = size if word != "Git" or len(size) == 2 else size
        turn = turns[index % len(turns)]
        drawn += f'<g transform="translate({x} {y}) rotate({turn})">' + group("tag", sticker(word, *small, paint, ink, index + 1, letters, radius=size[1] // 2 - 4 if index % 3 == 1 else None), (0, 0), f"animation-delay:-{10 - index * 0.9:.1f}s") + "</g>"
    return drawn


def wide():
    scene = Puppet(art("luggage").convert("RGBA"))
    picture = scene.image
    sleeper = growing(picture, "swell", [(640, 160), (636, 130), (660, 102), (684, 100), (690, 70), (736, 56), (738, 30), (780, 30), (800, 36), (832, 2), (880, 20), (900, 40), (930, 90), (930, 150), (944, 178), (930, 194), (900, 184), (890, 172), (780, 172), (752, 194), (724, 194), (700, 180)], (800, 190))
    bubble = growing(picture, "blow", [(930, 100), (936, 78), (962, 66), (984, 82), (984, 112), (966, 130), (946, 126)], (926, 110), 1)
    porter = growing(picture, "heave", [(90, 450), (100, 436), (130, 440), (140, 400), (200, 380), (244, 398), (270, 420), (318, 480), (326, 540), (350, 570), (322, 600), (270, 652), (260, 720), (246, 786), (182, 786), (180, 746), (120, 760), (106, 788), (44, 780), (50, 728), (100, 706), (76, 684), (90, 640), (124, 612), (96, 560)], (180, 784))
    drops = "".join(growing(picture, "sweat", box, origin, 1) for box, origin in (([(78, 380), (92, 378), (110, 418), (100, 420), (84, 408)], (108, 420)), ([(40, 408), (60, 406), (84, 432), (80, 440), (56, 436)], (84, 438)), ([(32, 460), (52, 452), (74, 460), (56, 474), (38, 474)], (76, 462))))
    for box in ([(76, 376), (94, 374), (114, 420), (100, 424), (82, 412)], [(36, 404), (62, 402), (90, 434), (84, 444), (54, 440)], [(28, 460), (52, 448), (80, 460), (56, 478), (34, 478)]):
        scene.take(polygon(scene.size, box, 1.5))
    eyes = blinks(scene, ((1573, 536), (1641, 537)), (12, 14))
    spots = [(521, 262), (829, 266), (1121, 262), (524, 444), (829, 444), (1126, 444), (522, 620), (829, 620), (1126, 620)]
    small = f'<g transform="translate(1595 686) scale(.5)">{sticker("Git", 170, 100, CREAM, RUST, 10, 58)}</g>'
    publish("luggage.svg", (1774, 887), TITLE, PORTERS, layer(scene.image, 82) + eyes + sleeper + bubble + porter + drops + tags(spots, (190, 98), 38, (-4, 3, -2, 4, -3, 2, 3, -4, 2)) + small)


def phone():
    scene = Puppet(art("luggage-phone").convert("RGBA"))
    picture = scene.image
    sleeper = growing(picture, "swell", [(352, 180), (354, 66), (420, 66), (440, 74), (490, 12), (540, 40), (580, 66), (660, 62), (724, 112), (766, 180), (752, 246), (620, 252), (590, 266), (470, 256), (440, 274), (400, 262), (372, 230)], (560, 250))
    bubble = growing(picture, "blow", [(328, 200), (336, 172), (360, 168), (384, 180), (386, 206), (366, 226), (342, 222)], (398, 202), 1)
    eyes = blinks(scene, ((108, 1201), (168, 1176)), (14, 17))
    spots = [(428, 368), (700, 358), (424, 588), (700, 596), (424, 820), (706, 812), (430, 1040), (706, 1048), (432, 1262), (708, 1270)]
    publish("luggage-phone.svg", (1024, 1536), TITLE, PORTERS, layer(scene.image, 78) + eyes + sleeper + bubble + tags(spots, (252, 132), 54, (-4, 3, -2, 4, -3, 2)))


wide()
phone()
