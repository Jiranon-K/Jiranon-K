import math

from motion import INK, LOOP, frames, percent

CREAM = "#FBF1DC"


def carrier(stops, arrivals, bends, size=1.0):
    path = f"M{stops[0][0]} {stops[0][1]}" + "".join(f"Q{bend[0]} {bend[1]} {b[0]} {b[1]}" for b, bend in zip(stops[1:], bends))
    lengths = [0]
    for a, b, bend in zip(stops, stops[1:], bends):
        points = [tuple((1 - t) ** 2 * a[axis] + 2 * t * (1 - t) * bend[axis] + t * t * b[axis] for axis in (0, 1)) for t in [step / 200 for step in range(201)]]
        lengths.append(lengths[-1] + sum(math.dist(p, q) for p, q in zip(points, points[1:])))
    keys, times, splines = ["0"], ["0"], []
    for index, (start, end) in enumerate(arrivals, 1):
        keys += [f"{lengths[index - 1] / lengths[-1]:.4f}", f"{lengths[index] / lengths[-1]:.4f}"]
        times += [f"{start / LOOP:.4f}", f"{end / LOOP:.4f}"]
        splines += ["0 0 1 1", ".42 0 .4 1"]
    keys.append("1")
    times.append("1")
    splines.append("0 0 1 1")
    pop = [(0, "transform:scale(0)")]
    for start, end in arrivals:
        pop += [(start - 0.3, "transform:scale(0) rotate(-20deg);animation-timing-function:cubic-bezier(.3,1.5,.5,1)"), (start + 0.1, "transform:scale(1) rotate(-6deg);animation-timing-function:ease-in-out"), (end - 0.15, "transform:scale(1) rotate(8deg);animation-timing-function:ease-in"), (end + 0.15, "transform:scale(0) rotate(14deg)")]
    pop.append((LOOP, "transform:scale(0)"))
    planned, checked = arrivals[1][0] - 0.3, arrivals[-1][0] - 0.3
    style = (
        f".card{{animation:card {LOOP}s infinite}}" + frames("card", pop)
        + f".plan{{animation:plan {LOOP}s step-end infinite}}@keyframes plan{{0%{{opacity:0}}{percent(planned)}{{opacity:1}}}}"
        + f".pass{{animation:pass {LOOP}s step-end infinite}}@keyframes pass{{0%{{opacity:0}}{percent(checked)}{{opacity:1}}}}"
    )
    body = (
        f'<g><animateMotion dur="{LOOP}s" repeatCount="indefinite" calcMode="spline" path="{path}" keyPoints="{";".join(keys)}" keyTimes="{";".join(times)}" keySplines="{";".join(splines)}"/>'
        f'<g transform="scale({size})"><g class="card"><path d="M-37-25 36-27 38 24-35 27Z" fill="#fde8c8" stroke="{INK}" stroke-width="5.5" stroke-linejoin="round"/>'
        f'<path d="M-21-9 20-10" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
        f'<path class="plan" d="M-20 4 8 3" stroke="{INK}" stroke-width="5" stroke-linecap="round" fill="none"/>'
        f'<g class="pass"><circle cx="30" cy="20" r="19" fill="#3f8076" stroke="{INK}" stroke-width="4"/><path d="M21 20l7 7 12-14" fill="none" stroke="{CREAM}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/></g></g></g></g>'
    )
    return style, body
