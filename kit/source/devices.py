#!/usr/bin/env python3
"""Thrillhaven device drawings (2026-12-18). Our own vector drawings, in millimetres (1 unit = 1 mm).

    python3 kit/source/devices.py

Writes, from this one source:
  docs/assets/img/device-steam-deck.svg   handheld, park on screen      (site: Where it runs)
  docs/assets/img/device-mac.svg          thin laptop, park on screen   (site: Where it runs)
  docs/assets/img/device-windows-pc.svg   monitor, keyboard and mouse   (site: Where it runs)
  docs/assets/img/device-steam-deck-launcher.svg  handheld, abstract launcher screen (install step 4)
  kit/source/deck-body.svg                handheld with a blank screen, for the card renders
  kit/source/deck-lines.svg               line drawing of the handheld, for the Controller card

No logos, wordmarks, button letters or brand marks on any device. Screens show only our own drawn park
or an abstract launcher. Proportions follow the published outside dimensions (Steam Deck OLED body about
298 x 117 mm, 7.4 inch 16:10 screen) and generic 14 inch laptop and 24 inch 16:9 monitor sizes; control
positions are drawn from memory of the hardware, not measured.
"""
import math
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
IMG = os.path.join(ROOT, 'docs', 'assets', 'img')
SRC = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- the park scene (320 x 200, 16:10)

def park_scene(uid):
    """A dusk park: sea, island, coaster, drop tower, wheel, tent, trees and lights. Drawn, not captured."""
    bulbs = ''.join(
        f'<circle cx="{238 + 34 * math.cos(a):.1f}" cy="{92 + 34 * math.sin(a):.1f}" r="2.1"/>'
        for a in (i * math.pi / 6 for i in range(12)))
    spokes = ''.join(
        f'<path d="M238 92 L{238 + 34 * math.cos(a):.1f} {92 + 34 * math.sin(a):.1f}"/>'
        for a in (i * math.pi / 6 + math.pi / 12 for i in range(12)))
    trees = ''.join(
        f'<g><path d="M{x} {y} v{r + 3}" stroke="#1c3a26" stroke-width="1.6"/>'
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
        f'<circle cx="{x - r * .3:.1f}" cy="{y - r * .35:.1f}" r="{r * .45:.1f}" fill="#ffffff" opacity=".10"/></g>'
        for x, y, r, c in ((10, 168, 9, '#2f7a46'), (26, 178, 7, '#3c8f52'), (44, 186, 6, '#2f7a46'),
                           (92, 176, 7, '#2f7a46'), (150, 186, 8, '#3c8f52'), (196, 180, 6, '#2f7a46'),
                           (214, 188, 7, '#3c8f52'), (274, 174, 9, '#2f7a46'), (296, 168, 7, '#3c8f52'),
                           (308, 184, 8, '#2f7a46'), (256, 190, 6, '#3c8f52'), (60, 194, 7, '#3c8f52')))
    lamps = ''.join(f'<circle cx="{x}" cy="{y}" r="1.3"/>' for x, y in
                    ((70, 192), (88, 186), (108, 182), (128, 180), (150, 178), (172, 175), (194, 172),
                     (216, 171), (238, 170), (258, 169)))
    stars = ''.join(f'<circle cx="{x}" cy="{y}" r=".8"/>' for x, y in
                    ((24, 18), (62, 10), (110, 26), (148, 8), (196, 20), (300, 14), (276, 30), (86, 40)))
    return f'''<defs>
  <linearGradient id="{uid}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16294a"/><stop offset=".42" stop-color="#3c5486"/><stop offset=".74" stop-color="#c97f7c"/><stop offset="1" stop-color="#f7b674"/></linearGradient>
  <linearGradient id="{uid}sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4f78"/><stop offset="1" stop-color="#132441"/></linearGradient>
  <radialGradient id="{uid}sun"><stop offset="0" stop-color="#ffe2b0" stop-opacity=".75"/><stop offset="1" stop-color="#ffd08a" stop-opacity="0"/></radialGradient>
  <linearGradient id="{uid}hill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d6440"/><stop offset="1" stop-color="#1b4029"/></linearGradient>
  <linearGradient id="{uid}lawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b8550"/><stop offset="1" stop-color="#235a35"/></linearGradient>
</defs>
<rect width="320" height="200" fill="url(#{uid}sky)"/>
<g fill="#ffffff" opacity=".55">{stars}</g>
<g fill="#f6c3a0" opacity=".35"><ellipse cx="70" cy="58" rx="46" ry="5"/><ellipse cx="104" cy="50" rx="30" ry="4"/><ellipse cx="268" cy="44" rx="38" ry="4"/></g>
<circle cx="196" cy="128" r="46" fill="url(#{uid}sun)"/>
<circle cx="196" cy="128" r="11" fill="#ffe0a8"/>
<rect y="128" width="320" height="72" fill="url(#{uid}sea)"/>
<g stroke="#ffd08a" stroke-linecap="round" opacity=".55"><path d="M182 134 h28" stroke-width="1.4"/><path d="M188 140 h16" stroke-width="1.2"/><path d="M191 146 h10" stroke-width="1"/></g>
<path d="M0 150 C40 134 92 132 134 140 C170 147 232 142 320 136 V200 H0 Z" fill="url(#{uid}hill)"/>
<g stroke="#ffd5c8" stroke-width=".8" opacity=".55"><path d="M30 152 V120"/><path d="M52 150 V66"/><path d="M76 150 V90"/><path d="M96 152 V120"/><path d="M118 152 V96"/><path d="M140 152 V98"/></g>
<path d="M6 152 C20 150 34 72 54 66 C72 61 80 104 96 120 C108 132 118 94 134 94 C150 94 154 140 172 150" fill="none" stroke="#a8321c" stroke-width="4.2" stroke-linecap="round"/>
<path d="M6 151 C20 149 34 71 54 65 C72 60 80 103 96 119 C108 131 118 93 134 93 C150 93 154 139 172 149" fill="none" stroke="#ff5b3a" stroke-width="2.4" stroke-linecap="round"/>
<g fill="#ffe0a8"><rect x="38" y="84" width="5" height="3" rx="1" transform="rotate(-62 40 86)"/><rect x="41" y="78" width="5" height="3" rx="1" transform="rotate(-60 43 80)"/></g>
<rect x="176" y="44" width="5" height="114" rx="1" fill="#dfe6f2"/><rect x="172" y="82" width="13" height="7" rx="2" fill="#ff5b3a"/><circle cx="178.5" cy="42" r="1.8" fill="#ff5b3a"/>
<g stroke="#efe2c8" stroke-linecap="round"><path d="M238 92 L222 154 M238 92 L254 154" stroke-width="2.2"/><g stroke-width=".8" opacity=".7">{spokes}</g><circle cx="238" cy="92" r="34" fill="none" stroke-width="2"/></g>
<circle cx="238" cy="92" r="3.2" fill="#efe2c8"/><g fill="#ffd08a">{bulbs}</g>
<path d="M0 170 C60 158 140 162 200 167 C250 171 290 164 320 160 V200 H0 Z" fill="url(#{uid}lawn)"/>
<path d="M58 200 C88 186 150 186 172 178 C196 170 232 172 262 170" fill="none" stroke="#e8d3ad" stroke-width="5" stroke-linecap="round" opacity=".92"/>
<g transform="translate(-36 0)"><rect x="228" y="158" width="22" height="12" fill="#f3e3c6"/><path d="M225 159 h28 l-3 -7 h-22 Z" fill="#ff5b3a"/><path d="M231 152 v7 M237 152 v7 M243 152 v7" stroke="#fff4e4" stroke-width="2.4"/><rect x="232" y="162" width="14" height="5" fill="#ffd08a" opacity=".85"/></g>
<g><path d="M106 166 L124 146 L142 166 Z" fill="#fff4e4"/><path d="M124 146 L112 166 H118 Z M124 146 L130 166 H136 Z" fill="#ff5b3a"/><rect x="108" y="166" width="32" height="8" fill="#f3e3c6"/><circle cx="124" cy="145" r="1.6" fill="#ffd08a"/></g>
{trees}
<g fill="#ffd08a">{lamps}</g>
<g><path d="M292 52 q-2 8 1 16" fill="none" stroke="#ffffff" stroke-width=".6" opacity=".7"/><ellipse cx="292" cy="47" rx="4" ry="5" fill="#ff5b3a"/></g>'''


def launcher_screen():
    """The abstract launcher first screen from the install guide: one ready disc card, one empty drop space."""
    return '''<rect width="320" height="200" fill="#4fa6dc"/>
<rect width="320" height="34" fill="#3d8fc6"/>
<rect x="12" y="11" width="78" height="12" rx="6" fill="#ffffff" opacity=".9"/>
<rect x="234" y="9" width="74" height="16" rx="8" fill="#ffffff" opacity=".85"/>
<rect x="12" y="44" width="142" height="144" rx="9" fill="#fff8e8"/>
<path d="M12 53 a9 9 0 0 1 9 -9 h124 a9 9 0 0 1 9 9 v15 h-142 z" fill="#7cc843"/>
<circle cx="29" cy="86" r="8" fill="#56a52b"/><path d="M25 86 l3 3 l5 -6" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="43" y="81" width="90" height="5" rx="2.5" fill="#3b3f46" opacity=".75"/><rect x="43" y="91" width="66" height="4" rx="2" fill="#3b3f46" opacity=".4"/>
<rect x="24" y="160" width="118" height="18" rx="9" fill="#7cc843"/>
<rect x="166" y="44" width="142" height="144" rx="9" fill="#ffffff" fill-opacity=".14" stroke="#ffffff" stroke-width="2" stroke-dasharray="7 6"/>
<path d="M237 94 v26 M226 110 l11 11 l11 -11" stroke="#ffffff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="207" y="134" width="60" height="5" rx="2.5" fill="#ffffff" opacity=".75"/>'''


def screen(x, y, w, h, content, rx=0.8):
    """Place 320 x 200 content into a screen rectangle, cropped to fill (other aspect ratios crop the edges)."""
    return (f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 320 200" '
            f'preserveAspectRatio="xMidYMid slice" overflow="hidden">{content}</svg>'
            if content else f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="#020305"/>')


def gloss(x, y, w, h, uid):
    """A faint diagonal reflection over a screen's glass."""
    return (f'<linearGradient id="{uid}gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".10"/>'
            f'<stop offset=".34" stop-color="#fff" stop-opacity=".025"/><stop offset=".345" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{uid}gl)"/>')


def floor_shadow(cx, cy, rx, ry, uid, opacity=.32):
    return (f'<radialGradient id="{uid}sh"><stop offset="0" stop-color="#02060e" stop-opacity="{opacity}"/>'
            f'<stop offset="1" stop-color="#02060e" stop-opacity="0"/></radialGradient>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#{uid}sh)"/>')


def svg(viewbox, body, label=None):
    a11y = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    w, h = viewbox.split()[2:]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" width="{w}" height="{h}"{a11y}>\n'
            f'{body}\n</svg>\n')

# ---------------------------------------------------------------- Steam Deck (OLED-era), front view

DECK_W, DECK_H = 298, 117
DECK_GLASS = (63, 3, 172, 106)                     # black glass panel
DECK_ACTIVE = (69.3, 6.2, 159.4, 99.6)             # 7.4 in 16:10 picture area, centred left to right
DECK_VIEWBOX = (-2, -7, 302, 134)

# Outline: straight top, round ends, grip lobes a few mm below the flat edge under the screen.
DECK_BODY = ('M36 0 H262 C282 0 296.5 11 297.5 32 L298 80 C298 102 286 117 266 117 C252 117 243 114.6 236 113.2 '
             'H62 C55 114.6 46 117 32 117 C12 117 0 102 0 80 L0.5 32 C1.5 11 16 0 36 0 Z')


def deck_side(mirror, uid):
    """One side's controls, drawn for the left; the right mirrors positions and swaps the d-pad for face buttons."""
    m = (lambda x: DECK_W - x) if mirror else (lambda x: x)
    out = []
    # thumbstick: well, cap, concave rim
    sx, sy = m(45), 32
    out.append(f'<circle cx="{sx}" cy="{sy}" r="13.4" fill="#0c0e11"/>'
               f'<circle cx="{sx}" cy="{sy}" r="10.6" fill="url(#{uid}cap)"/>'
               f'<circle cx="{sx}" cy="{sy}" r="7.6" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="1"/>')
    # square trackpad under the stick
    tx = m(44) - 16.25
    out.append(f'<rect x="{tx}" y="61.75" width="32.5" height="32.5" rx="4.5" fill="url(#{uid}pad)" '
               f'stroke="#000" stroke-opacity=".45" stroke-width=".6"/>')
    if not mirror:   # d-pad
        cx, cy, a, t = 18.5, 25, 10.6, 3.7
        out.append(f'<path d="M{cx - t} {cy - a} h{2 * t} v{a - t} h{a - t} v{2 * t} h-{a - t} v{a - t} h-{2 * t} '
                   f'v-{a - t} h-{a - t} v-{2 * t} h{a - t} z" fill="#101215" stroke="#ffffff" stroke-opacity=".07" '
                   f'stroke-width=".5" stroke-linejoin="round"/>')
        out.append(f'<rect x="8.5" y="62.5" width="11" height="6.4" rx="2.2" fill="#101215"/>')       # Steam button
        out.append(f'<rect x="53" y="7.6" width="6.2" height="3.8" rx="1.9" fill="#101215"/>')         # View
    else:            # four face buttons, blank caps
        cx, cy, d = m(18.5), 25, 9.3
        for bx, by in ((cx, cy - d), (cx, cy + d), (cx - d, cy), (cx + d, cy)):
            out.append(f'<circle cx="{bx}" cy="{by}" r="4.75" fill="#101215"/>'
                       f'<circle cx="{bx}" cy="{by - .6}" r="3.7" fill="#ffffff" fill-opacity=".05"/>')
        out.append(f'<rect x="{m(8.5) - 8}" y="62.5" width="8" height="6.4" rx="2.2" fill="#101215"/>')  # quick access
        out.append(f'<rect x="{m(53) - 6.2}" y="7.6" width="6.2" height="3.8" rx="1.9" fill="#101215"/>')  # Menu
    return ''.join(out)


def deck_shoulders(uid):
    """Triggers peek above the top edge; bumpers wrap the top corners."""
    left = ('<path d="M13 9 C16 2 23 -4.2 34 -4.6 H57 C59 -4.6 60 -3.6 60 -2 V4 H20 Z" fill="#15181c"/>'
            '<path d="M4.2 21 C6.5 7 17 -1.6 35 -1.6 H59" fill="none" stroke="url(#{u}bump)" stroke-width="3.6" '
            'stroke-linecap="round"/>').format(u=uid)
    return left + f'<g transform="translate({DECK_W} 0) scale(-1 1)">{left}</g>'


def deck(content, uid='d', label=None, shadow=True):
    gx, gy, gw, gh = DECK_GLASS
    ax, ay, aw, ah = DECK_ACTIVE
    defs = (f'<defs><linearGradient id="{uid}body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#30353d"/>'
            f'<stop offset=".5" stop-color="#22262c"/><stop offset="1" stop-color="#191c20"/></linearGradient>'
            f'<radialGradient id="{uid}cap" cx=".42" cy=".36" r=".75"><stop offset="0" stop-color="#454b55"/>'
            f'<stop offset=".75" stop-color="#1a1d22"/></radialGradient>'
            f'<linearGradient id="{uid}pad" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#262a31"/>'
            f'<stop offset="1" stop-color="#1d2025"/></linearGradient>'
            f'<linearGradient id="{uid}bump" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2c3037"/>'
            f'<stop offset="1" stop-color="#3d424b"/></linearGradient>'
            f'<linearGradient id="{uid}grip" x1="0" y1="0" x2="0" y2="1"><stop offset=".55" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity=".28"/></linearGradient>'
            f'<clipPath id="{uid}top"><rect x="-4" y="-8" width="306" height="40"/></clipPath></defs>')
    body = (defs + (floor_shadow(149, 121, 150, 6.5, uid) if shadow else '') + deck_shoulders(uid) +
            f'<path d="{DECK_BODY}" fill="url(#{uid}body)"/>'
            f'<path d="{DECK_BODY}" fill="url(#{uid}grip)"/>'
            f'<path d="{DECK_BODY}" fill="none" stroke="#ffffff" stroke-opacity=".16" stroke-width=".7" clip-path="url(#{uid}top)"/>'
            f'<path d="{DECK_BODY}" fill="none" stroke="#000" stroke-opacity=".5" stroke-width=".5"/>'
            f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="3.6" fill="#050608" stroke="#ffffff" stroke-opacity=".06" stroke-width=".4"/>'
            + screen(ax, ay, aw, ah, content) + gloss(gx, gy, gw, gh, uid)
            + deck_side(False, uid) + deck_side(True, uid))
    vb = ' '.join(str(v) for v in DECK_VIEWBOX)
    return svg(vb, body, label)


def deck_lines():
    """White line drawing of the same handheld for the Controller card: warm arrows over the bumpers,
    a pointer reticle on the screen. Stroke widths are in card pixels (non-scaling)."""
    s = 'vector-effect="non-scaling-stroke"'
    def side(mirror):
        m = (lambda x: DECK_W - x) if mirror else (lambda x: x)
        parts = [f'<circle cx="{m(45)}" cy="32" r="12" {s}/>', f'<circle cx="{m(45)}" cy="32" r="5.4" opacity=".6" {s}/>',
                 f'<rect x="{m(44) - 16.25}" y="61.75" width="32.5" height="32.5" rx="4.5" opacity=".75" {s}/>']
        if mirror:
            cx = m(18.5)
            parts += [f'<circle cx="{bx}" cy="{by}" r="4.1" {s}/>' for bx, by in
                      ((cx, 15.7), (cx, 34.3), (cx - 9.3, 25), (cx + 9.3, 25))]
        else:
            parts.append(f'<path d="M14.8 14.4 h7.4 v6.9 h6.9 v7.4 h-6.9 v6.9 h-7.4 v-6.9 h-6.9 v-7.4 h6.9 z" {s}/>')
        return ''.join(parts)
    arrow_l = (f'<g stroke="#ffd08a"><path d="M14 -12 A 22 22 0 0 1 46 -16" {s}/>'
               f'<path d="M46 -16 l-1.5 -6.5 M46 -16 l-6.6 1.4" {s}/></g>')
    arrow_r = f'<g transform="translate({DECK_W} 0) scale(-1 1)">{arrow_l}</g>'
    ax, ay, aw, ah = DECK_ACTIVE
    cx, cy = ax + aw / 2, ay + ah / 2
    reticle = (f'<g opacity=".9"><circle cx="{cx}" cy="{cy}" r="11" {s}/>'
               f'<path d="M{cx} {cy - 22} v9 M{cx} {cy + 13} v9 M{cx - 22} {cy} h9 M{cx + 13} {cy} h9" {s}/></g>')
    body = (f'<g fill="none" stroke="#ffffff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="{DECK_BODY}" {s}/>'
            f'<path d="M4.2 21 C6.5 7 17 -1.6 35 -1.6 H59" {s}/><path d="M293.8 21 C291.5 7 281 -1.6 263 -1.6 H239" {s}/>'
            f'<rect x="{DECK_GLASS[0]}" y="{DECK_GLASS[1]}" width="{DECK_GLASS[2]}" height="{DECK_GLASS[3]}" rx="3.6" opacity=".85" {s}/>'
            f'{side(False)}{side(True)}{reticle}{arrow_l}{arrow_r}</g>')
    return svg('-6 -30 310 152', body)

# ---------------------------------------------------------------- thin laptop, front view, no logo, no notch

def mac(content, uid='m', label=None):
    W, LID_H = 312, 206
    disp = (8, 8, 296, 189)                         # picture area, about 1.57:1
    defs = (f'<defs><linearGradient id="{uid}al" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e3e6ea"/>'
            f'<stop offset="1" stop-color="#b9bec5"/></linearGradient>'
            f'<linearGradient id="{uid}base" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dfe2e6"/>'
            f'<stop offset=".6" stop-color="#b4b9c0"/><stop offset="1" stop-color="#8f949b"/></linearGradient></defs>')
    body = (defs + floor_shadow(156, 222, 172, 7, uid) +
            # lid: aluminium edge, then the black glass
            f'<path d="M10 0 H{W - 10} Q{W} 0 {W} 10 V{LID_H} H0 V10 Q0 0 10 0 Z" fill="url(#{uid}al)"/>'
            f'<path d="M10.5 1.4 H{W - 10.5} Q{W - 1.4} 1.4 {W - 1.4} 10.5 V{LID_H - .2} H1.4 V10.5 Q1.4 1.4 10.5 1.4 Z" fill="#07080a"/>'
            + screen(*disp, content) + gloss(1.4, 1.4, W - 2.8, LID_H - 1.6, uid) +
            f'<circle cx="{W / 2}" cy="4.6" r=".9" fill="#1d2026"/>'
            # hinge and base, seen edge-on
            f'<rect x="4" y="{LID_H}" width="{W - 8}" height="2.2" fill="#2a2d33"/>'
            f'<path d="M-4 {LID_H + 2.2} H{W + 4} V{LID_H + 9} Q{W + 4} {LID_H + 13} {W} {LID_H + 13} H0 Q-4 {LID_H + 13} -4 {LID_H + 9} Z" fill="url(#{uid}base)"/>'
            f'<path d="M{W / 2 - 32} {LID_H + 2.2} C{W / 2 - 24} {LID_H + 2.2} {W / 2 - 22} {LID_H + 4.6} {W / 2 - 14} {LID_H + 4.6} '
            f'H{W / 2 + 14} C{W / 2 + 22} {LID_H + 4.6} {W / 2 + 24} {LID_H + 2.2} {W / 2 + 32} {LID_H + 2.2} Z" fill="#7d828a"/>'
            f'<path d="M-4 {LID_H + 2.6} H{W + 4}" stroke="#ffffff" stroke-opacity=".6" stroke-width=".6"/>'
            f'<rect x="26" y="{LID_H + 13}" width="18" height="1.4" rx=".7" fill="#4a4e55"/>'
            f'<rect x="{W - 44}" y="{LID_H + 13}" width="18" height="1.4" rx=".7" fill="#4a4e55"/>')
    return svg('-8 -4 328 232', body, label)

# ---------------------------------------------------------------- PC: 24 in monitor, keyboard and mouse, no logo

def pc(content, uid='p', label=None):
    MW, MH = 540, 318
    disp = (6, 6, 528, 297)                         # 16:9 picture area
    keys = []
    rows = 5
    for r in range(rows):                           # keyboard seen from the front and a little above
        y0 = 402 + r * 6.2
        widen = r * 1.6
        x0, x1 = 54 - widen + 6, 396 + widen - 6
        n = 15 if r < 4 else 9
        pitch = (x1 - x0) / n
        for k in range(n):
            w = pitch - 2.2
            if r == 4 and k == 4:
                continue
            if r == 4 and k == 3:
                w = pitch * 2 - 2.2
            keys.append(f'<rect x="{x0 + k * pitch:.1f}" y="{y0:.1f}" width="{w:.1f}" height="4.4" rx="1"/>')
    defs = (f'<defs><linearGradient id="{uid}st" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#23272e"/>'
            f'<stop offset=".5" stop-color="#3a3f48"/><stop offset="1" stop-color="#23272e"/></linearGradient>'
            f'<linearGradient id="{uid}kb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#30353d"/>'
            f'<stop offset="1" stop-color="#1c1f24"/></linearGradient>'
            f'<linearGradient id="{uid}ms" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3f48"/>'
            f'<stop offset="1" stop-color="#1e2126"/></linearGradient></defs>')
    body = (defs + floor_shadow(272, 446, 290, 10, uid) +
            # stand: neck and foot
            f'<path d="M248 {MH - 6} H292 L296 424 H244 Z" fill="url(#{uid}st)"/>'
            f'<path d="M176 420 H364 Q372 420 372 426 V428 Q372 432 364 432 H176 Q168 432 168 428 V426 Q168 420 176 420 Z" fill="#2b2f36"/>'
            # monitor
            f'<rect width="{MW}" height="{MH}" rx="7" fill="#15171b"/>'
            f'<rect x="1" y="1" width="{MW - 2}" height="{MH - 2}" rx="6.5" fill="none" stroke="#ffffff" stroke-opacity=".12" stroke-width=".8"/>'
            f'<rect x="4" y="4" width="{MW - 8}" height="{MH - 19}" rx="3" fill="#050608"/>'
            + screen(*disp, content) + gloss(4, 4, MW - 8, MH - 19, uid) +
            f'<rect x="4" y="{MH - 14}" width="{MW - 8}" height="10" fill="#1d2026"/>'
            f'<circle cx="{MW - 18}" cy="{MH - 9}" r="1.1" fill="#7fb6ff" opacity=".8"/>'
            # keyboard and mouse
            f'<path d="M56 396 H394 Q398 396 399 400 L405 432 Q406 438 400 438 H50 Q44 438 45 432 L51 400 Q52 396 56 396 Z" fill="url(#{uid}kb)"/>'
            f'<path d="M56 396.6 H394" stroke="#ffffff" stroke-opacity=".18" stroke-width=".8"/>'
            f'<g fill="#3c414a">{"".join(keys)}</g>'
            f'<path d="M454 414 C454 404 462 400 470 400 C478 400 486 404 486 414 V426 C486 434 480 438 470 438 C460 438 454 434 454 426 Z" fill="url(#{uid}ms)"/>'
            f'<path d="M470 400 V414 M454 414 H486" stroke="#000" stroke-opacity=".45" stroke-width=".8"/>')
    return svg('-6 -4 552 462', body, label)


def write(path, text):
    with open(path, 'w') as f:
        f.write(text)
    print(f'{os.path.relpath(path, ROOT)}: {len(text.encode())} bytes')


if __name__ == '__main__':
    write(os.path.join(IMG, 'device-steam-deck.svg'), deck(park_scene('dk'), 'd'))
    write(os.path.join(IMG, 'device-mac.svg'), mac(park_scene('mk'), 'm'))
    write(os.path.join(IMG, 'device-windows-pc.svg'), pc(park_scene('pk'), 'p'))
    write(os.path.join(IMG, 'device-steam-deck-launcher.svg'), deck(launcher_screen(), 'l'))
    write(os.path.join(SRC, 'deck-body.svg'), deck(None, 'b', shadow=False))
    write(os.path.join(SRC, 'deck-lines.svg'), deck_lines())
    ax, ay, aw, ah = DECK_ACTIVE
    print('deck viewBox', DECK_VIEWBOX, 'picture area', DECK_ACTIVE)
