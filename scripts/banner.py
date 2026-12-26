"""Builds assets/banner.svg. Usage: python banner.py PROJECTS_DIR [PYLIB_DIR]
Lettering is converted to paths because GitHub blocks web fonts inside SVGs.
Needs fonttools and brotli."""
import sys
P = sys.argv[1]
if len(sys.argv) > 2: sys.path.insert(0, sys.argv[2])
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

F = {w: instantiateVariableFont(TTFont(P + "/cushlabs/public/fonts/manrope-latin-v1.woff2"), {"wght": w}) for w in (600, 800)}

def text(s, x, y, size, w, fill, track=0):
    f = F[w]; gs = f.getGlyphSet(); cm = f.getBestCmap(); k = size / f["head"].unitsPerEm; d = ""
    for c in s:
        g = gs[cm[ord(c)]]
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y))); d += pen.getCommands(); x += g.width * k + track
    return f'<path fill="{fill}" d="{d}"/>', x

W, H, T = 1200, 440, 16
O, INK = "#FF6A3D", "#0A0A0A"
L, R = 640, 1150   # chat column
css, chat = [], []

def row(i, at, body):
    p = at / T * 100
    css.append(f"@keyframes r{i}{{0%,{p:.1f}%{{opacity:0;transform:translateY(12px)}}{p+2.5:.1f}%,95%{{opacity:1;transform:none}}98%,100%{{opacity:0;transform:none}}}}.r{i}{{animation:r{i} {T}s ease-out infinite}}")
    chat.append(f'<g class="r{i}">{body}</g>')

def bubble(s, y, mine):
    size, pad, h = 27, 22, 54
    w = text(s, 0, 0, size, 600, "#000")[1] + pad * 2
    x = R - w if mine else L
    return (f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="18" fill="{O if mine else "#262626"}"/>'
            + text(s, x + pad, y + 36, size, 600, INK if mine else "#FFFFFF")[0])

def check(s, y, ok):
    c = "#5BD48A" if ok else "#FFC24B"
    mark = "M-7 0l5 6l10 -12" if ok else "M0 -8v9M0 6v1"
    size = 21; w = text(s, 0, 0, size, 600, "#000")[1]; x = R - w
    return (f'<path transform="translate({x-20:.0f} {y})" d="{mark}" fill="none" stroke="{c}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
            + text(s, x, y + 7, size, 600, c)[0])

row(0, 0.4, bubble("Are you open on Sunday?", 34, False))
row(1, 1.8, check("Found in approved facts", 113, True))
row(2, 2.8, bubble("Yes, from 10 to 4.", 138, True))
row(3, 5.0, bubble("Can you match a lower price?", 224, False))
row(4, 6.6, check("Not in approved facts", 303, False))
row(5, 7.6, bubble("Let me get a person for you.", 328, True))
css.append("@media (prefers-reduced-motion:reduce){*{animation:none!important}}")

t = ['<g transform="translate(50 38) scale(.056)"><path fill="#FD4C00" d="M600 90L1003 326L1003 490.6L600 254.6L340 406.8L340 789.2L600 941.4L1003 705.4L1003 870L600 1106L198 870L198 326Z"/><path fill="#F9F9F9" d="M619 336L1006 598L619 860L619 739.2L827.6 598L619 456.8Z"/></g>',
     text("CushLabs AI Services", 126, 81, 25, 600, "#CCCCCC")[0], text("Robert", 60, 190, 88, 800, "#FFFFFF", -2)[0]]
a, x = text("Cushman", 60, 280, 88, 800, "#FFFFFF", -2); t += [a, text(".", x, 280, 88, 800, O)[0]]
t += [text("AI assistants that know", 62, 336, 31, 600, "#CCCCCC")[0], text("when to ask a person.", 62, 376, 31, 600, "#CCCCCC")[0]]
label = "Robert Cushman, CushLabs AI Services. AI assistants that know when to ask a person."
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{label}"><style>{"".join(css)}</style>'
       f'<rect width="{W}" height="{H}" rx="20" fill="{INK}"/><path stroke="#262626" stroke-width="2" d="M590 44V396"/>{"".join(t)}{"".join(chat)}</svg>')
open(P + "/RCushmaniii/assets/banner.svg", "w", encoding="utf-8", newline="\n").write(svg)
print(len(svg), "bytes")
