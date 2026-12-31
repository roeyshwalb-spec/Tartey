"""Illustrated SVG scenes for the picture-riddle game.

Each scene is a self-contained, colorful SVG (viewBox 800x500) drawn in code,
so it ships as text in the repo and loads instantly. SCENES maps scene id ->
SVG markup string.
"""


def _sky(top="#7dd3fc", bottom="#e0f2fe"):
    return (f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/>'
            f'</linearGradient></defs><rect width="800" height="500" fill="url(#sky)"/>')


def _sun(cx=690, cy=80, r=42):
    rays = "".join(
        f'<line x1="{cx}" y1="{cy - r - 26}" x2="{cx}" y2="{cy - r - 8}" stroke="#fbbf24" '
        f'stroke-width="7" stroke-linecap="round" transform="rotate({a} {cx} {cy})"/>'
        for a in range(0, 360, 45))
    return rays + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fde047" stroke="#f59e0b" stroke-width="5"/>'


def _cloud(cx, cy, s=1.0, fill="#ffffff", opacity=0.95):
    return (f'<g fill="{fill}" opacity="{opacity}">'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{58*s}" ry="{30*s}"/>'
            f'<ellipse cx="{cx-42*s}" cy="{cy+10*s}" rx="{40*s}" ry="{22*s}"/>'
            f'<ellipse cx="{cx+44*s}" cy="{cy+10*s}" rx="{42*s}" ry="{23*s}"/></g>')


def _hills():
    return ('<path d="M0 330 Q 180 250 380 320 T 800 300 V500 H0 Z" fill="#86efac"/>'
            '<path d="M0 400 Q 220 330 460 395 T 800 385 V500 H0 Z" fill="#4ade80"/>')


def _flowers(n=14):
    cols = ["#f472b6", "#facc15", "#ffffff", "#fb923c", "#c084fc"]
    out = []
    for i in range(n):
        x = 40 + (i * 53) % 720
        y = 440 + (i * 29) % 45
        c = cols[i % len(cols)]
        out.append(f'<g><line x1="{x}" y1="{y}" x2="{x}" y2="{y-14}" stroke="#16a34a" stroke-width="3"/>'
                   f'<circle cx="{x}" cy="{y-19}" r="7" fill="{c}"/><circle cx="{x}" cy="{y-19}" r="3" fill="#fef08a"/></g>')
    return "".join(out)


def _tree(cx, cy, s=1.0):
    return (f'<g><rect x="{cx-9*s}" y="{cy}" width="{18*s}" height="{70*s}" rx="6" fill="#92400e"/>'
            f'<circle cx="{cx}" cy="{cy-28*s}" r="{52*s}" fill="#22c55e"/>'
            f'<circle cx="{cx-42*s}" cy="{cy-2*s}" r="{36*s}" fill="#16a34a"/>'
            f'<circle cx="{cx+42*s}" cy="{cy-2*s}" r="{36*s}" fill="#4ade80"/></g>')


def _wrap(inner, label):
    return (f'<svg viewBox="0 0 800 500" role="img" aria-label="{label}" '
            f'xmlns="http://www.w3.org/2000/svg">{inner}</svg>')


def sorry_fence():
    signs = [
        (70, 318, "#14b8a6", -6), (185, 300, "#facc15", 4), (300, 322, "#fda4af", -3),
        (415, 302, "#fb923c", 5), (530, 324, "#22c55e", -5), (645, 304, "#a78bfa", 3),
        (128, 392, "#38bdf8", 4), (360, 398, "#f472b6", -4), (585, 396, "#fbbf24", 5),
    ]
    sign_svg = ""
    for x, y, color, rot in signs:
        sign_svg += (
            f'<g transform="rotate({rot} {x+52} {y+26})">'
            f'<line x1="{x+16}" y1="{y-16}" x2="{x+16}" y2="{y+2}" stroke="#78350f" stroke-width="3"/>'
            f'<line x1="{x+88}" y1="{y-16}" x2="{x+88}" y2="{y+2}" stroke="#78350f" stroke-width="3"/>'
            f'<rect x="{x}" y="{y}" width="104" height="52" rx="10" fill="{color}" stroke="#78350f" stroke-width="3"/>'
            f'<text x="{x+52}" y="{y+36}" text-anchor="middle" font-family="Assistant,Arial" '
            f'font-size="27" font-weight="800" fill="#ffffff" stroke="rgba(0,0,0,.18)" stroke-width="0.6">Sorry</text></g>')
    posts = "".join(
        f'<rect x="{x}" y="272" width="20" height="200" rx="7" fill="#a16207" stroke="#713f12" stroke-width="3"/>'
        for x in (36, 196, 356, 516, 676))
    rails = ('<rect x="0" y="292" width="800" height="18" fill="#ca8a04" stroke="#713f12" stroke-width="3"/>'
             '<rect x="0" y="368" width="800" height="18" fill="#ca8a04" stroke="#713f12" stroke-width="3"/>')
    farm = ('<g><rect x="96" y="196" width="120" height="84" fill="#fef3c7" stroke="#b45309" stroke-width="4"/>'
            '<path d="M84 200 L156 148 L228 200 Z" fill="#dc2626" stroke="#991b1b" stroke-width="4"/>'
            '<rect x="140" y="232" width="34" height="48" fill="#92400e"/>'
            '<rect x="106" y="214" width="24" height="24" fill="#bae6fd" stroke="#b45309" stroke-width="3"/>'
            '<rect x="184" y="214" width="24" height="24" fill="#bae6fd" stroke="#b45309" stroke-width="3"/></g>'
            '<g><rect x="560" y="210" width="110" height="70" fill="#fca5a5" stroke="#991b1b" stroke-width="4"/>'
            '<path d="M548 214 L615 168 L682 214 Z" fill="#7f1d1d"/>'
            '<rect x="598" y="238" width="36" height="42" fill="#7f1d1d"/>'
            '<rect x="690" y="176" width="34" height="104" rx="14" fill="#e5e7eb" stroke="#9ca3af" stroke-width="4"/></g>')
    horses = ('<g fill="#92400e"><ellipse cx="330" cy="262" rx="42" ry="20"/>'
              '<path d="M364 250 L388 224 L398 232 L378 258 Z"/><circle cx="392" cy="228" r="11"/>'
              '<rect x="302" y="272" width="9" height="34"/><rect x="352" y="272" width="9" height="34"/>'
              '<path d="M290 252 Q272 272 282 292 L294 268 Z" fill="#451a03"/></g>'
              '<g fill="#f8fafc" stroke="#94a3b8" stroke-width="2"><ellipse cx="478" cy="268" rx="36" ry="17"/>'
              '<path d="M506 258 L526 236 L534 242 L518 264 Z"/><circle cx="530" cy="238" r="9"/>'
              '<rect x="456" y="278" width="8" height="28"/><rect x="496" y="278" width="8" height="28"/></g>')
    inner = (_sky() + _sun() + _cloud(150, 74) + _cloud(430, 56, 0.8) + _hills()
             + farm + _tree(268, 236, 0.8) + horses + rails + posts + sign_svg + _flowers())
    return _wrap(inner, "חווה עם גדר עץ שעליה תלויים הרבה שלטי Sorry צבעוניים")


def _heart_path(cx, cy, s):
    return (f"M{cx} {cy + 95*s} C {cx - 130*s} {cy + 10*s} {cx - 95*s} {cy - 95*s} {cx - 42*s} {cy - 95*s} "
            f"C {cx - 14*s} {cy - 95*s} {cx} {cy - 72*s} {cx} {cy - 52*s} "
            f"C {cx} {cy - 72*s} {cx + 14*s} {cy - 95*s} {cx + 42*s} {cy - 95*s} "
            f"C {cx + 95*s} {cy - 95*s} {cx + 130*s} {cy + 10*s} {cx} {cy + 95*s} Z")


def broken_heart():
    left = (f'<path d="M392 372 C 286 292 318 168 372 168 C 396 168 404 190 398 214 L 372 252 L 402 282 '
            f'L 368 322 L 394 352 Z" fill="#ef4444" stroke="#991b1b" stroke-width="6" stroke-linejoin="round"/>')
    right = (f'<path d="M420 378 C 522 296 492 162 438 162 C 414 162 406 186 412 210 L 384 250 L 414 282 '
             f'L 380 320 L 408 350 Z" fill="#f87171" stroke="#991b1b" stroke-width="6" stroke-linejoin="round" '
             f'transform="rotate(7 450 270)"/>')
    crack = ('<path d="M404 196 L378 248 L408 282 L374 324" fill="none" stroke="#7f1d1d" stroke-width="7" '
             'stroke-linecap="round" stroke-linejoin="round"/>')
    bandage = ('<g transform="rotate(-24 300 220)"><rect x="238" y="202" width="124" height="38" rx="19" '
               'fill="#fde68a" stroke="#d97706" stroke-width="4"/>'
               '<rect x="282" y="202" width="36" height="38" fill="#fef3c7"/>'
               '<circle cx="258" cy="221" r="4" fill="#d97706"/><circle cx="342" cy="221" r="4" fill="#d97706"/></g>')
    tears = "".join(f'<path d="M{x} {y} q10 18 0 28 q-10 -10 0 -28" fill="#38bdf8"/>' for x, y in
                    [(268, 330), (540, 322), (596, 250)])
    inner = (_sky("#fecdd3", "#fff1f2") + _cloud(140, 90, 0.9) + _cloud(650, 110, 0.8)
             + '<ellipse cx="400" cy="440" rx="240" ry="34" fill="#fecdd3"/>'
             + left + right + crack + bandage + tears)
    return _wrap(inner, "לב אדום גדול שנסדק ונשבר לשני חצאים")


def gold_heart():
    sparkles = ""
    for x, y, s in [(250, 150, 16), (560, 140, 20), (610, 300, 14), (200, 310, 13), (400, 92, 15)]:
        sparkles += (f'<path d="M{x} {y-s} L{x+s*0.28} {y-s*0.28} L{x+s} {y} L{x+s*0.28} {y+s*0.28} '
                     f'L{x} {y+s} L{x-s*0.28} {y+s*0.28} L{x-s} {y} L{x-s*0.28} {y-s*0.28} Z" fill="#facc15"/>')
    inner = (_sky("#fef9c3", "#fffbeb") + _cloud(130, 96, 0.85) + _cloud(668, 92, 0.85)
             + '<ellipse cx="400" cy="442" rx="230" ry="32" fill="#fde68a"/>'
             + f'<defs><linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">'
               f'<stop offset="0" stop-color="#fde047"/><stop offset="0.55" stop-color="#f59e0b"/>'
               f'<stop offset="1" stop-color="#facc15"/></linearGradient></defs>'
             + f'<path d="{_heart_path(400, 252, 1.35)}" fill="url(#gold)" stroke="#b45309" stroke-width="7"/>'
             + '<ellipse cx="322" cy="196" rx="46" ry="26" fill="#ffffff" opacity="0.45" transform="rotate(-28 322 196)"/>'
             + sparkles)
    return _wrap(inner, "לב גדול ומבריק עשוי מזהב")


def hand_in_hand():
    def hand(cx, cy, flip, skin, sleeve):
        fingers = "".join(
            f'<rect x="{cx + flip*(26 + i*4)}" y="{cy - 66 + i*30}" width="72" height="24" rx="12" '
            f'fill="{skin}" stroke="#9a3412" stroke-width="3" transform="rotate({flip*(-14 + i*9)} {cx} {cy})"/>'
            for i in range(4))
        return (f'<g><rect x="{cx - flip*210}" y="{cy-58}" width="150" height="116" rx="26" fill="{sleeve}"/>'
                f'<ellipse cx="{cx}" cy="{cy}" rx="72" ry="82" fill="{skin}" stroke="#9a3412" stroke-width="4"/>'
                + fingers +
                f'<ellipse cx="{cx + flip*44}" cy="{cy + 62}" rx="42" ry="20" fill="{skin}" '
                f'stroke="#9a3412" stroke-width="3" transform="rotate({flip*32} {cx + flip*44} {cy + 62})"/></g>')
    inner = (_sky() + _sun(96, 82, 36) + _cloud(620, 84) + _hills() + _tree(92, 300, 0.9) + _tree(706, 300, 0.9)
             + hand(318, 262, 1, "#fbbf24", "#0284c7") + hand(482, 262, -1, "#f59e0b", "#db2777")
             + f'<path d="{_heart_path(400, 128, 0.42)}" fill="#ef4444" stroke="#991b1b" stroke-width="4"/>'
             + _flowers())
    return _wrap(inner, "שתי ידיים אוחזות זו בזו")


def head_clouds():
    face = ('<circle cx="400" cy="252" r="96" fill="#fcd34d" stroke="#b45309" stroke-width="6"/>'
            '<path d="M312 218 Q400 128 488 218 Q452 168 400 176 Q348 168 312 218Z" fill="#92400e"/>'
            '<path d="M348 250 q16 -14 32 0 M420 250 q16 -14 32 0" fill="none" stroke="#78350f" '
            'stroke-width="7" stroke-linecap="round"/>'
            '<path d="M362 302 Q400 334 438 302" fill="none" stroke="#78350f" stroke-width="7" stroke-linecap="round"/>'
            '<circle cx="332" cy="288" r="15" fill="#fda4af" opacity="0.8"/>'
            '<circle cx="468" cy="288" r="15" fill="#fda4af" opacity="0.8"/>')
    birds = "".join(f'<path d="M{x} {y} q12 -12 24 0 q12 -12 24 0" fill="none" stroke="#0369a1" stroke-width="4" stroke-linecap="round"/>'
                    for x, y in [(120, 150), (610, 170), (540, 96)])
    inner = (_sky("#38bdf8", "#e0f2fe") + _sun(104, 84, 38) + birds
             + _cloud(150, 300, 1.25) + _cloud(652, 310, 1.25) + _cloud(400, 392, 1.5)
             + face + _cloud(286, 330, 0.95) + _cloud(516, 330, 0.95) + _cloud(400, 140, 0.8))
    return _wrap(inner, "ראש מחייך מרחף בין עננים בשמיים")


def storm_teacup():
    cup = ('<path d="M250 268 L550 268 L516 428 Q400 462 284 428 Z" fill="#ffffff" stroke="#0369a1" stroke-width="7"/>'
           '<path d="M550 292 Q648 300 630 362 Q614 416 528 404" fill="none" stroke="#0369a1" stroke-width="16"/>'
           '<ellipse cx="400" cy="268" rx="150" ry="26" fill="#92400e"/>'
           '<ellipse cx="400" cy="262" rx="132" ry="20" fill="#b45309"/>'
           '<ellipse cx="400" cy="470" rx="210" ry="24" fill="#bae6fd" stroke="#0369a1" stroke-width="5"/>'
           '<path d="M318 352 q22 -20 44 0 q22 20 44 0 q22 -20 44 0" fill="none" stroke="#38bdf8" stroke-width="8" stroke-linecap="round"/>')
    waves = ('<path d="M292 262 q28 -34 56 0 q28 30 56 -2 q28 -32 56 0 q28 30 52 -2" fill="none" '
             'stroke="#0284c7" stroke-width="11" stroke-linecap="round"/>'
             '<path d="M316 238 q24 -28 48 0 q24 26 48 -2 q24 -28 48 0" fill="none" '
             'stroke="#38bdf8" stroke-width="9" stroke-linecap="round"/>')
    bolt = ('<path d="M428 92 L362 212 L410 212 L372 300 L478 168 L424 168 L472 92 Z" '
            'fill="#facc15" stroke="#d97706" stroke-width="5" stroke-linejoin="round"/>')
    rain = "".join(f'<line x1="{x}" y1="{y}" x2="{x-14}" y2="{y+34}" stroke="#0284c7" stroke-width="6" stroke-linecap="round"/>'
                   for x, y in [(286, 150), (330, 176), (500, 150), (540, 190), (468, 116)])
    inner = (_sky("#cbd5e1", "#f1f5f9") + _cloud(400, 96, 1.7, "#64748b") + _cloud(268, 118, 1.0, "#94a3b8")
             + _cloud(536, 118, 1.0, "#94a3b8") + rain + bolt + waves + cup
             + '<rect x="0" y="470" width="800" height="30" fill="#d6a05a"/>')
    return _wrap(inner, "סערה עם ברק וגלים בתוך כוס תה")


def elephant_room():
    room = ('<rect width="800" height="500" fill="#fef3c7"/>'
            '<rect x="0" y="392" width="800" height="108" fill="#d6a05a"/>'
            '<rect x="56" y="66" width="150" height="170" rx="10" fill="#bae6fd" stroke="#92400e" stroke-width="8"/>'
            '<line x1="131" y1="66" x2="131" y2="236" stroke="#92400e" stroke-width="6"/>'
            '<line x1="56" y1="151" x2="206" y2="151" stroke="#92400e" stroke-width="6"/>'
            '<rect x="612" y="72" width="118" height="92" rx="8" fill="#ffffff" stroke="#92400e" stroke-width="7"/>'
            f'<path d="{_heart_path(671, 112, 0.34)}" fill="#f472b6"/>'
            '<rect x="52" y="330" width="190" height="74" rx="22" fill="#38bdf8"/>'
            '<rect x="52" y="292" width="190" height="58" rx="22" fill="#0284c7"/>'
            '<rect x="560" y="330" width="190" height="74" rx="22" fill="#f472b6"/>'
            '<rect x="560" y="292" width="190" height="58" rx="22" fill="#db2777"/>')
    elephant = ('<g fill="#94a3b8" stroke="#475569" stroke-width="5">'
                '<ellipse cx="400" cy="286" rx="152" ry="112"/>'
                '<circle cx="516" cy="226" r="82"/>'
                '<ellipse cx="462" cy="232" rx="52" ry="68" fill="#cbd5e1"/>'
                '<path d="M578 262 Q640 300 618 392 Q610 424 582 416 Q560 408 572 372 Q588 318 548 292 Z"/>'
                '<rect x="292" y="362" width="46" height="96" rx="18"/>'
                '<rect x="452" y="362" width="46" height="96" rx="18"/>'
                '<path d="M252 244 Q218 300 240 352" fill="none" stroke-width="12" stroke-linecap="round"/></g>'
                '<circle cx="532" cy="208" r="9" fill="#1e293b"/>'
                '<path d="M566 282 Q596 300 606 330" fill="none" stroke="#ffffff" stroke-width="13" stroke-linecap="round"/>')
    people = ('<g><circle cx="146" cy="258" r="24" fill="#fcd34d"/><path d="M146 282 v52" stroke="#0369a1" stroke-width="20" stroke-linecap="round"/>'
              '<path d="M120 306 h52" stroke="#0369a1" stroke-width="10" stroke-linecap="round"/></g>'
              '<g><circle cx="654" cy="258" r="24" fill="#fca5a5"/><path d="M654 282 v52" stroke="#be185d" stroke-width="20" stroke-linecap="round"/>'
              '<path d="M628 306 h52" stroke="#be185d" stroke-width="10" stroke-linecap="round"/></g>')
    inner = room + elephant + people
    return _wrap(inner, "פיל ענק עומד באמצע סלון ושני אנשים מתעלמים ממנו")


def cat_sack():
    sack = ('<path d="M262 210 Q400 160 538 210 L572 452 Q400 492 228 452 Z" fill="#d6a05a" '
            'stroke="#92400e" stroke-width="7"/>'
            '<path d="M262 210 Q400 258 538 210 L528 262 Q400 306 272 262 Z" fill="#b45309"/>'
            '<path d="M300 330 q100 34 200 0 M292 396 q108 36 216 0" fill="none" stroke="#92400e" '
            'stroke-width="5" stroke-dasharray="12 10"/>'
            '<text x="400" y="372" text-anchor="middle" font-size="54">?</text>')
    cat = ('<g><path d="M318 196 L296 112 L366 152 Z" fill="#fb923c" stroke="#9a3412" stroke-width="5"/>'
           '<path d="M482 196 L504 112 L434 152 Z" fill="#fb923c" stroke="#9a3412" stroke-width="5"/>'
           '<path d="M322 178 L310 132 L348 156 Z" fill="#fda4af"/>'
           '<path d="M478 178 L490 132 L452 156 Z" fill="#fda4af"/>'
           '<circle cx="400" cy="216" r="88" fill="#fb923c" stroke="#9a3412" stroke-width="6"/>'
           '<path d="M356 142 v30 M400 134 v32 M444 142 v30" stroke="#9a3412" stroke-width="8" stroke-linecap="round"/>'
           '<circle cx="362" cy="212" r="11" fill="#14532d"/><circle cx="438" cy="212" r="11" fill="#14532d"/>'
           '<path d="M388 244 h24 l-12 14 Z" fill="#db2777"/>'
           '<path d="M400 258 q-8 18 -30 12 M400 258 q8 18 30 12" fill="none" stroke="#9a3412" stroke-width="5" stroke-linecap="round"/>'
           '<path d="M300 238 h-64 M306 262 l-58 16 M500 238 h64 M494 262 l58 16" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>'
           '<ellipse cx="308" cy="292" rx="34" ry="22" fill="#fb923c" stroke="#9a3412" stroke-width="5"/>'
           '<ellipse cx="492" cy="292" rx="34" ry="22" fill="#fb923c" stroke="#9a3412" stroke-width="5"/></g>')
    inner = (_sky() + _sun(104, 84, 38) + _cloud(640, 86) + _hills() + _tree(104, 300) + _tree(700, 300)
             + cat + sack + _flowers())
    return _wrap(inner, "חתול כתום מציץ מתוך שק קשור")


def fish_out():
    sea = ('<path d="M0 300 Q120 268 240 300 T480 300 T800 292 V500 H0 Z" fill="#38bdf8"/>'
           '<path d="M0 348 Q140 318 280 348 T560 348 T800 340" fill="none" stroke="#e0f2fe" stroke-width="9"/>'
           '<path d="M0 430 Q400 380 800 438 V500 H0 Z" fill="#fde68a"/>')
    fish = ('<g transform="rotate(-16 400 392)"><path d="M268 392 Q360 306 492 392 Q360 478 268 392Z" '
            'fill="#fb923c" stroke="#9a3412" stroke-width="6"/>'
            '<path d="M268 392 L196 330 L214 392 L196 454 Z" fill="#f97316" stroke="#9a3412" stroke-width="6"/>'
            '<path d="M352 344 q34 48 0 96 M410 330 q40 62 0 124" fill="none" stroke="#ea580c" stroke-width="9"/>'
            '<circle cx="452" cy="374" r="13" fill="#ffffff"/><circle cx="456" cy="376" r="7" fill="#1e293b"/>'
            '<path d="M492 410 q-24 12 -44 2" fill="none" stroke="#9a3412" stroke-width="6" stroke-linecap="round"/>'
            '<path d="M372 430 q34 34 72 18 q-30 34 -72 -18" fill="#fdba74" stroke="#9a3412" stroke-width="5"/></g>')
    drops = "".join(f'<path d="M{x} {y} q12 20 0 32 q-12 -12 0 -32" fill="#0284c7"/>' for x, y in
                    [(300, 300), (520, 292), (586, 348)])
    inner = (_sky() + _sun() + _cloud(150, 80) + sea + fish + drops
             + '<path d="M96 452 q18 -34 36 0 M648 462 q18 -34 36 0" fill="none" stroke="#16a34a" stroke-width="7" stroke-linecap="round"/>')
    return _wrap(inner, "דג כתום שוכב על החול מחוץ למים")


def break_ice():
    ice = ('<rect x="0" y="330" width="800" height="170" fill="#bae6fd"/>'
           '<path d="M0 330 Q400 306 800 330 V500 H0 Z" fill="#e0f2fe"/>'
           '<path d="M400 356 L300 420 L356 428 L286 478 M400 356 L512 414 L452 430 L540 478 '
           'M400 356 L396 448 M400 356 L250 372 M400 356 L566 366" fill="none" stroke="#0284c7" '
           'stroke-width="7" stroke-linecap="round"/>'
           '<path d="M330 330 L400 356 L478 330 L452 306 L356 304 Z" fill="#ffffff" stroke="#7dd3fc" stroke-width="5"/>')
    hammer = ('<g transform="rotate(38 520 210)"><rect x="502" y="196" width="36" height="196" rx="16" fill="#b45309"/>'
              '<rect x="420" y="128" width="200" height="82" rx="24" fill="#64748b" stroke="#334155" stroke-width="6"/>'
              '<rect x="420" y="128" width="52" height="82" rx="24" fill="#94a3b8"/></g>')
    shards = "".join(f'<path d="M{x} {y} l{dx} {-dy} l{dx} {dy} Z" fill="#e0f2fe" stroke="#38bdf8" stroke-width="4"/>'
                     for x, y, dx, dy in [(300, 330, 22, 34), (500, 322, 26, 40), (408, 300, 18, 30)])
    inner = (_sky("#bae6fd", "#f0f9ff") + _sun(104, 82, 38) + _cloud(620, 84)
             + '<path d="M0 330 L130 238 L250 330 Z" fill="#f8fafc"/><path d="M560 330 L690 224 L800 330 Z" fill="#f1f5f9"/>'
             + ice + shards + hammer)
    return _wrap(inner, "פטיש שובר משטח קרח סדוק")


def salt_wounds():
    arm = ('<path d="M60 392 Q300 300 560 330 L740 356 Q764 402 716 430 L520 452 Q260 470 60 452 Z" '
           'fill="#fcd34d" stroke="#b45309" stroke-width="6"/>'
           '<g transform="rotate(-8 430 386)"><rect x="330" y="356" width="200" height="62" rx="31" '
           'fill="#fde68a" stroke="#d97706" stroke-width="5"/><rect x="398" y="356" width="64" height="62" fill="#fef3c7"/>'
           '<circle cx="362" cy="387" r="5" fill="#d97706"/><circle cx="498" cy="387" r="5" fill="#d97706"/></g>'
           '<path d="M416 344 q14 -22 30 0 q-16 12 -30 0" fill="#ef4444"/>')
    shaker = ('<g transform="rotate(128 470 190)"><rect x="414" y="120" width="112" height="168" rx="26" '
              'fill="#f8fafc" stroke="#64748b" stroke-width="6"/>'
              '<path d="M414 150 h112 v-14 q0 -34 -56 -34 q-56 0 -56 34 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="6"/>'
              '<circle cx="448" cy="126" r="6" fill="#475569"/><circle cx="470" cy="118" r="6" fill="#475569"/>'
              '<circle cx="492" cy="126" r="6" fill="#475569"/>'
              '<text x="470" y="232" text-anchor="middle" font-family="Assistant,Arial" font-size="34" '
              'font-weight="800" fill="#0369a1">מלח</text></g>')
    salt = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
                   for x, y, r in [(428, 286, 7), (452, 306, 6), (408, 312, 6), (440, 330, 7), (470, 322, 5), (420, 268, 5)])
    inner = (_sky("#fef3c7", "#fffbeb") + _cloud(140, 90, 0.9) + _cloud(660, 100, 0.85)
             + '<rect x="0" y="452" width="800" height="48" fill="#fde68a"/>'
             + arm + salt + shaker)
    return _wrap(inner, "מלחייה שופכת מלח על פצע חבוש בפלסטר")


def throw_glove():
    glove = ('<g transform="rotate(-24 400 250)">'
             '<path d="M338 392 V238 q0 -30 30 -30 q28 0 28 30 V196 q0 -30 30 -30 q28 0 28 30 V190 '
             'q0 -30 30 -30 q28 0 28 30 V210 q0 -28 28 -26 q26 2 24 34 V330 q0 62 -52 62 Z" '
             'fill="#dc2626" stroke="#7f1d1d" stroke-width="7" stroke-linejoin="round"/>'
             '<path d="M338 300 Q282 286 268 238 Q260 202 292 196 Q326 192 342 238 Z" '
             'fill="#ef4444" stroke="#7f1d1d" stroke-width="7"/>'
             '<rect x="330" y="384" width="196" height="58" rx="18" fill="#f8fafc" stroke="#94a3b8" stroke-width="6"/>'
             '<path d="M352 396 v34 M392 396 v34 M432 396 v34 M472 396 v34" stroke="#cbd5e1" stroke-width="7"/></g>')
    motion = ('<path d="M120 360 Q250 300 318 330 M96 300 Q230 238 300 262 M150 420 Q260 386 330 398" '
              'fill="none" stroke="#38bdf8" stroke-width="9" stroke-linecap="round" stroke-dasharray="4 18"/>')
    inner = (_sky() + _sun() + _cloud(150, 84) + _cloud(640, 300, 0.9) + _hills() + _tree(96, 306, 0.9)
             + motion + glove + _flowers())
    return _wrap(inner, "כפפה אדומה נזרקת באוויר")


SCENES = {
    "sorry-fence": sorry_fence,
    "broken-heart": broken_heart,
    "gold-heart": gold_heart,
    "hand-in-hand": hand_in_hand,
    "head-clouds": head_clouds,
    "storm-teacup": storm_teacup,
    "elephant-room": elephant_room,
    "cat-sack": cat_sack,
    "fish-out": fish_out,
    "break-ice": break_ice,
    "salt-wounds": salt_wounds,
    "throw-glove": throw_glove,
}
