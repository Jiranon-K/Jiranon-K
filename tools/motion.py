import math

LOOP = 14


def percent(seconds, loop=LOOP):
    return f"{seconds / loop * 100:.2f}%"


def frames(name, steps, loop=LOOP):
    return f"@keyframes {name}{{" + "".join(f"{percent(moment, loop)}{{{rule}}}" for moment, rule in steps) + "}"


LIFE = """
.breathe{animation:breathe 3.8s cubic-bezier(.45,0,.55,1) infinite alternate}.late{animation-delay:-1.7s}.slow{animation-duration:4.6s;animation-delay:-3s}
@keyframes breathe{from{transform:scale(1,1)}to{transform:scale(.994,1.016)}}
.blink{animation:blink 5.2s cubic-bezier(.4,0,.6,1) infinite}.b2{animation-duration:6.1s;animation-delay:-2.2s}.b3{animation-duration:4.4s;animation-delay:-3.1s}
@keyframes blink{0%,93%{transform:scaleY(1)}96%{transform:scaleY(.06)}100%{transform:scaleY(1)}}
.lid{animation:lid 5.2s cubic-bezier(.4,0,.6,1) infinite}@keyframes lid{0%,93%{transform:none}96%{transform:translateY(9px)}100%{transform:none}}
.type{animation:type 1.7s ease-in-out infinite}.quick{animation-duration:1.1s}
@keyframes type{0%,44%,100%{transform:none}8%{transform:translate(1px,-4px)}16%{transform:translate(2px,0)}24%{transform:translate(0,-4px)}32%{transform:translate(-1px,0)}38%{transform:translate(1px,-3px)}}
.man-head{animation:look 14s cubic-bezier(.45,0,.55,1) infinite}
@keyframes look{0%,12%{transform:rotate(-.6deg)}24%,42%{transform:rotate(2deg)}56%,86%{transform:rotate(-1.2deg)}90%{transform:translateY(5px) rotate(.5deg)}93%{transform:translateY(0) rotate(0)}96%{transform:translateY(4px) rotate(.3deg)}100%{transform:rotate(-.6deg)}}
.nod{animation:nod 5.6s infinite}
@keyframes nod{0%{transform:rotate(0);animation-timing-function:cubic-bezier(.5,0,.8,.6)}58%{transform:rotate(7deg) translateY(3px);animation-timing-function:cubic-bezier(.2,.8,.3,1)}66%{transform:rotate(-2.5deg) translateY(-3px);animation-timing-function:ease-in-out}76%,100%{transform:rotate(0)}}
.yawn{animation:yawn 5.6s ease-in-out infinite}@keyframes yawn{0%,20%,70%,100%{transform:scale(1)}50%{transform:scale(1.25,1.5)}}
.doze{animation:doze 4.2s cubic-bezier(.45,0,.55,1) infinite alternate}@keyframes doze{from{transform:rotate(-1.2deg)}to{transform:rotate(1.8deg) translateY(2px)}}
.bubble{animation:bubble 4.2s cubic-bezier(.45,0,.55,1) infinite alternate}@keyframes bubble{from{transform:scale(.35)}to{transform:scale(1.12)}}
.ear{animation:ear 7s ease-in-out infinite}@keyframes ear{0%,60%,72%,100%{transform:none}63%{transform:rotate(-7deg)}66%{transform:rotate(3deg)}69%{transform:rotate(-5deg)}}
.inspect{animation:inspect 7s cubic-bezier(.45,0,.55,1) infinite}@keyframes inspect{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(7deg)}}
.peer{animation:peer 7s cubic-bezier(.45,0,.55,1) infinite}@keyframes peer{0%,100%{transform:translate(2px,1px)}50%{transform:translate(-20px,-3px)}}
.tilt{animation:tilt 7s cubic-bezier(.45,0,.55,1) infinite}@keyframes tilt{0%,100%{transform:rotate(-1.6deg)}50%{transform:rotate(1.8deg)}}
"""

PORTERS = LIFE + """
.tag{animation:tag 10s cubic-bezier(.45,0,.55,1) infinite}@keyframes tag{0%,12%,100%{transform:none}3%{transform:rotate(-4deg) scale(1.09)}7%{transform:rotate(3deg) scale(1.04)}}
.swell{animation:swell 3.4s cubic-bezier(.45,0,.55,1) infinite alternate}@keyframes swell{from{transform:none}to{transform:scale(1.012,1.035)}}
.blow{animation:blow 3.4s cubic-bezier(.45,0,.55,1) infinite alternate}@keyframes blow{from{transform:none}to{transform:scale(1.34)}}
.sweat{animation:sweat 1.15s ease-out infinite}@keyframes sweat{0%{transform:scale(.7);opacity:0}30%{opacity:1}100%{transform:translate(-16px,-14px) scale(1.15);opacity:0}}
.heave{animation:heave 1.15s cubic-bezier(.45,0,.55,1) infinite alternate}@keyframes heave{from{transform:none}to{transform:scale(1.022,1.016) rotate(.5deg)}}
"""

INK = "#7b4629"
TIP = (126, 244)
SKETCHES = (
    ((2.2, 3.2), [(88, 257), (110, 258), (109, 279), (87, 278), (88, 257)]),
    ((3.5, 4.4), [(129, 256), (142, 279), (117, 279), (129, 256)]),
    ((4.7, 5.6), [(160 + round(12 * math.sin(step * math.pi / 6)), 268 - round(11 * math.cos(step * math.pi / 6))) for step in range(13)]),
)


def outline(points):
    return "M" + "L".join(f"{x} {y}" for x, y in points) + "Z"


def drawing():
    paths = "".join(f'<path class="draw d{index}" pathLength="100" d="{outline(points)}"/>' for index, (_, points) in enumerate(SKETCHES, 1))
    return f'<g fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{paths}</g>'


def pen_rule(x, y, ease="linear"):
    return f"transform:translate({x - TIP[0]}px,{y - TIP[1]}px);animation-timing-function:{ease}"


def pen_steps():
    glide = "cubic-bezier(.45,0,.55,1)"
    steps = [(0, pen_rule(*TIP, glide)), (1.6, pen_rule(*TIP, glide))]
    for (start, end), points in SKETCHES:
        spans = [math.dist(a, b) for a, b in zip(points, points[1:])]
        steps.append((start, pen_rule(*points[0])))
        for index in range(1, len(points)):
            rule = pen_rule(*points[index], "linear" if index < len(spans) else glide)
            steps.append((start + (end - start) * sum(spans[:index]) / sum(spans), rule))
    return steps + [(6.4, pen_rule(*TIP)), (LOOP, pen_rule(*TIP))]


def draw_rules():
    rules = ".draw{stroke-dasharray:100 200}"
    for index, ((start, end), _) in enumerate(SKETCHES, 1):
        steps = [(0, "stroke-dashoffset:101;opacity:0"), (start - 0.01, "stroke-dashoffset:101;opacity:0"), (start, "stroke-dashoffset:100;opacity:1"), (end, "stroke-dashoffset:0;opacity:1"), (13.2, "stroke-dashoffset:0;opacity:1"), (13.8, "stroke-dashoffset:0;opacity:0"), (LOOP, "stroke-dashoffset:0;opacity:0")]
        rules += f".d{index}{{animation:draw{index} {LOOP}s linear infinite}}" + frames(f"draw{index}", steps)
    return rules


DRAWING = (
    draw_rules()
    + f".sketch{{animation:sketch {LOOP}s infinite}}" + frames("sketch", pen_steps())
    + f".follow{{animation:follow {LOOP}s ease-in-out infinite}}"
    + frames("follow", [(0, "transform:none"), (2.1, "transform:translate(-3px,3px)"), (3.4, "transform:translate(0,3px)"), (4.4, "transform:translate(5px,3px)"), (6.2, "transform:none"), (LOOP, "transform:none")])
)


def hop(name, moment, loop=LOOP):
    return f".{name}{{animation:{name} {loop}s infinite}}" + frames(
        name,
        [(0, "transform:none"), (moment - 0.08, "transform:none;animation-timing-function:ease-out"), (moment + 0.12, "transform:scale(1.035,.955);animation-timing-function:ease-out"), (moment + 0.42, "transform:translateY(-10px) scale(.985,1.02);animation-timing-function:ease-in"), (moment + 0.72, "transform:scale(1.015,.985)"), (moment + 0.95, "transform:none"), (loop, "transform:none")],
        loop,
    )
