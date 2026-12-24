from motion import LOOP, frames

CLOCK = (
    ".hour,.minute{transform-origin:300px 485px;animation:turn 24s linear infinite}.minute{animation-duration:4s}@keyframes turn{to{transform:rotate(360deg)}}"
    ".wave{animation:wave 3.4s cubic-bezier(.45,0,.55,1) infinite alternate}@keyframes wave{from{transform:rotate(-5deg)}to{transform:rotate(3deg)}}"
)
HAMMER = f".hammer{{animation:hammer {LOOP}s infinite}}" + frames("hammer", [(0, "transform:none"), (4.9, "transform:none;animation-timing-function:ease-out")] + [
    step for start in (5.0, 5.5, 6.0) for step in ((start + 0.22, "transform:rotate(-13deg);animation-timing-function:ease-in"), (start + 0.36, "transform:rotate(3deg);animation-timing-function:ease-out"), (start + 0.48, "transform:none;animation-timing-function:ease-out"))
] + [(LOOP, "transform:none")])
STAMP = f".stamp{{animation:stamp {LOOP}s infinite}}" + frames("stamp", [(0, "transform:none"), (11.0, "transform:none;animation-timing-function:cubic-bezier(.3,0,.3,1)"), (11.6, "transform:translateY(-24px) rotate(-4deg);animation-timing-function:cubic-bezier(.6,0,.9,.5)"), (11.78, "transform:scale(1.04,.94);animation-timing-function:ease-out"), (12.1, "transform:none"), (LOOP, "transform:none")])
GENTLE = ".gentle{animation-name:gentle}@keyframes gentle{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(4deg)}}"
SWING = ".swing{animation:swing 4.8s cubic-bezier(.45,0,.55,1) infinite alternate}@keyframes swing{from{transform:rotate(-1.1deg)}to{transform:rotate(1.1deg)}}"
CREW = HAMMER + STAMP + GENTLE + SWING
