from poster import BUTTER, CREAM, INK, RUST, TEAL, TITLE_FONT, label, paper, publish

NOTCH = 17
OUTLINE = f"M18 6H602Q614 6 614 18V{75 - NOTCH}A{NOTCH} {NOTCH} 0 0 0 614 {75 + NOTCH}V132Q614 144 602 144H18Q6 144 6 132V{75 + NOTCH}A{NOTCH} {NOTCH} 0 0 0 6 {75 - NOTCH}V18Q6 6 18 6Z"
STYLE = ".shine{animation:shine 6s ease-in-out infinite}@keyframes shine{0%,60%{transform:translateX(-260px)}85%,100%{transform:translateX(760px)}}"


def button(name, words, colour):
    body = f'<clipPath id="edge"><path d="{OUTLINE}"/></clipPath><g clip-path="url(#edge)">{paper(colour, (620, 150))}<path class="shine" d="M60 0H130L70 150H0Z" fill="{CREAM}" opacity=".22"/></g>'
    body += f'<path d="{OUTLINE}" fill="none" stroke="{INK}" stroke-width="9"/><path d="M92 22V128M528 22V128" stroke="{CREAM}" stroke-width="5" stroke-dasharray="3 14" stroke-linecap="round"/>'
    publish(name, (620, 150), words, STYLE, body + label(words, 54, 310, 94, fill=CREAM, anchor="middle", font=TITLE_FONT))


button("button-agent-skills.svg", "agent-skills", RUST)
button("button-email.svg", "Email", TEAL)
