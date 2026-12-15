#!/usr/bin/env python3
"""Generates the optimized floor-1 plan (units: cm, y axis points down = south)."""
import math

out = []
def add(s): out.append(s)

WALL = "#3f5a75"
def rect(x1, y1, x2, y2, fill=WALL, stroke="#1b2a3a", sw=1.5, extra=""):
    add(f'<rect x="{x1}" y="{y1}" width="{x2-x1}" height="{y2-y1}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')
def line(x1, y1, x2, y2, sw=1, col="#222", extra=""):
    add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" {extra}/>')
def text(x, y, s, size=16, weight="normal", col="#111", rot=0, anchor="middle"):
    tr = f' transform="rotate({rot} {x} {y})"' if rot else ""
    add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{anchor}"{tr}>{s}</text>')

def gap(x1, y1, x2, y2):
    rect(x1, y1, x2, y2, fill="#fff", stroke="none", sw=0)

def window(x1, y1, x2, y2):
    """window in a wall: erase wall, draw frame + glass lines"""
    gap(x1, y1, x2, y2)
    if (x2 - x1) > (y2 - y1):  # horizontal wall
        ym = (y1 + y2) / 2
        for yy in (y1, ym, y2):
            line(x1, yy, x2, yy, 1.2, "#1b2a3a")
        line(x1, y1, x1, y2, 1.5, "#1b2a3a"); line(x2, y1, x2, y2, 1.5, "#1b2a3a")
    else:
        xm = (x1 + x2) / 2
        for xx in (x1, xm, x2):
            line(xx, y1, xx, y2, 1.2, "#1b2a3a")
        line(x1, y1, x2, y1, 1.5, "#1b2a3a"); line(x1, y2, x2, y2, 1.5, "#1b2a3a")

def door(hx, hy, w, closed, opened, gap_rect=None):
    if gap_rect: gap(*gap_rect)
    cx, cy = closed; ox, oy = opened
    ex, ey = hx + cx * w, hy + cy * w   # closed-leaf end
    lx, ly = hx + ox * w, hy + oy * w   # open-leaf end
    sweep = 1 if (cx * oy - cy * ox) > 0 else 0
    line(hx, hy, lx, ly, 2.2, "#111")
    add(f'<path d="M {ex} {ey} A {w} {w} 0 0 {sweep} {lx} {ly}" fill="none" stroke="#555" stroke-width="1"/>')

def bed(x1, y1, x2, y2, pillow="top"):
    rect(x1, y1, x2, y2, "#fff", "#333", 1.2)
    if pillow == "top":   rect(x1 + 8, y1 + 6, x2 - 8, y1 + 38, "#e9eef3", "#333", 1)
    if pillow == "left":  rect(x1 + 6, y1 + 8, x1 + 38, y2 - 8, "#e9eef3", "#333", 1)
    if pillow == "right": rect(x2 - 38, y1 + 8, x2 - 6, y2 - 8, "#e9eef3", "#333", 1)
    if pillow == "bottom":rect(x1 + 8, y2 - 38, x2 - 8, y2 - 6, "#e9eef3", "#333", 1)

def wardrobe(x1, y1, x2, y2):
    rect(x1, y1, x2, y2, "url(#hatch)", "#333", 1)

def room_label(cx, cy, name, w, h, size=17):
    text(cx, cy - 6, name, size, "bold")
    text(cx, cy + 15, f"\u202a{w}×{h}\u202c · {w*h/10000:.1f} מ״ר", size - 4, "normal", "#333")

# ---------------------------------------------------------------- defs
add('''<defs>
<pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
<rect width="7" height="7" fill="#f6f6f6"/><line x1="0" y1="0" x2="0" y2="7" stroke="#777" stroke-width="1.2"/></pattern>
<pattern id="ext" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
<rect width="8" height="8" fill="#9fb3c8"/><line x1="0" y1="0" x2="0" y2="8" stroke="#1b2a3a" stroke-width="1.4"/></pattern>
<pattern id="deck" width="1000" height="25" patternUnits="userSpaceOnUse">
<rect width="1000" height="25" fill="#f3e9d8"/></pattern>
</defs>''')

# ---------------------------------------------------------------- setback lines (context)
add('<g id="site" fill="none" stroke="#d11" stroke-width="1.6" stroke-dasharray="14 5 3 5">')
line(41, -160, -212, 1156, 1.6, "#d11", 'stroke-dasharray="14 5 3 5"')
line(-212, 1156, 1212, 997, 1.6, "#d11", 'stroke-dasharray="14 5 3 5"')
add('</g>')
text(-150, 640, "קו בניין", 14, "normal", "#d11", rot=-79)

# ---------------------------------------------------------------- terrace (NE)
add('<polygon points="930,25 1080,25 1080,375 930,375" fill="#f3e9d8" stroke="#555" stroke-width="1.2"/>')
for x in range(942, 1080, 22):
    line(x, 29, x, 371, 0.8, "#b7a583")
text(1005, 190, "מרפסת", 18, "bold", "#6b5a3a"); text(1005, 212, "\u202a150×350\u202c", 12, "normal", "#6b5a3a")

# ---------------------------------------------------------------- floor fills
add('<polygon points="25,25 905,25 905,385 1080,385 1080,926 580,926 580,1062 25,1062" fill="#fdfcf8"/>')

# ---------------------------------------------------------------- walls
# exterior (hatched)
EXT = "url(#ext)"
for r in [(0,0,25,1087),(0,0,930,25),(905,0,930,400),(905,375,1105,400),(930,0,1105,25),(1080,0,1105,951),
          (512,926,1105,951),(580,926,605,1087),(0,1062,605,1087)]:
    rect(*r, fill=EXT)
rect(615, 375, 905, 385)
# mamad (fixed)
rect(430, 0, 455, 325, fill=EXT); rect(25, 305, 455, 325, fill=EXT)
# stair shaft walls (fixed)
rect(185, 325, 198, 709); rect(188, 697, 336, 709)
# NE block (laundry / room 4)
rect(615, 25, 625, 375); rect(455, 270, 615, 280)
# wet stack (bath1 / bath2)
rect(25, 575, 185, 585); rect(185, 709, 198, 815); rect(25, 805, 198, 815)
# room 2 north wall (towards the passage)
rect(198, 805, 512, 815)
# room 3
rect(512, 603, 522, 926); rect(512, 603, 1080, 613); rect(800, 613, 810, 926)

# ---------------------------------------------------------------- openings
# windows (no windows on the north wall: shared with neighbour)
window(0, 99, 25, 238)           # mamad - west
window(0, 440, 25, 520)          # bath 1 - west
window(0, 650, 25, 730)          # bath 2 - west
window(0, 870, 25, 1010)         # room 2 - west
window(95, 1062, 235, 1087)      # room 2 - south
window(300, 1062, 440, 1087)     # room 2 - south
window(905, 50, 930, 140)        # room 4 - east
window(1080, 440, 1105, 580)     # family room - east
window(1080, 700, 1105, 840)     # room 6 - east
window(860, 926, 1000, 951)      # room 6 - south
window(621, 926, 758, 951)       # room 3 - south
# sliding door from the family room to the NE terrace
gap(940, 375, 1070, 400)
for yy in (379, 396): line(940, yy, 1070, yy, 1.3, "#1b2a3a")
line(940, 375, 940, 400, 2, "#1b2a3a"); line(1070, 375, 1070, 400, 2, "#1b2a3a"); line(1005, 375, 1005, 400, 1, "#1b2a3a")

# doors
door(365, 305, 80, (-1, 0), (0, -1), (285, 305, 365, 325))            # mamad
door(605, 280, 80, (-1, 0), (0, 1), (525, 270, 605, 280))             # laundry
door(625, 295, 80, (0, 1), (1, 0), (615, 295, 625, 375))              # room 4
door(185, 340, 70, (0, 1), (-1, 0), (185, 340, 198, 410))             # bath 1
door(198, 725, 70, (0, 1), (1, 0), (185, 725, 198, 795))              # bath 2 (opens to passage)
door(500, 815, 80, (-1, 0), (0, 1), (420, 805, 500, 815))             # room 2
door(522, 712, 70, (0, 1), (1, 0), (512, 712, 522, 782))              # room 3
door(905, 200, 80, (0, 1), (-1, 0), (905, 200, 930, 290))             # room 4 -> terrace
door(910, 613, 70, (-1, 0), (0, 1), (840, 603, 910, 613))             # room 6

# ---------------------------------------------------------------- fixed stair block (fixed)
sx1, sy1 = 198, 418
# upper run
rect(293, 418, 512, 512, "#fff", "#222", 1.3)
n = 10
for i in range(1, n):
    line(293 + i * 219 / n, 418, 293 + i * 219 / n, 512, 1)
# landing
rect(293, 512, 407, 598, "#f1f1f1", "#222", 1.3)
# lower run
rect(198, 598, 407, 697, "#fff", "#222", 1.3)
for i in range(1, 10):
    line(198 + i * 209 / 10, 598, 198 + i * 209 / 10, 697, 1)
# arrows
add('<path d="M 330 465 L 490 465 M 478 457 L 490 465 L 478 473" stroke="#222" fill="none" stroke-width="1.4"/>')
add('<path d="M 390 680 L 230 680 M 242 672 L 230 680 L 242 688" stroke="#222" fill="none" stroke-width="1.4"/>')
text(350, 560, "חדר", 13); text(350, 576, "מדרגות", 13)
# railing at the void
line(198, 512, 293, 512, 1.6, "#777", 'stroke-dasharray="6 3"')

# ---------------------------------------------------------------- furniture
# mamad
bed(30, 30, 140, 235, "top")
wardrobe(370, 25, 430, 305)
# laundry
rect(458, 135, 518, 195, "#fff", "#333", 1.2); add('<circle cx="488" cy="165" r="19" fill="none" stroke="#333"/>')
rect(458, 201, 518, 261, "#fff", "#333", 1.2); add('<circle cx="488" cy="231" r="19" fill="none" stroke="#333"/>')
wardrobe(458, 28, 612, 80)
# room 4
bed(715, 28, 905, 118, "right")
wardrobe(720, 313, 902, 375)
# room 3
bed(695, 715, 790, 915, "right")
wardrobe(522, 790, 582, 922)
bed(975, 715, 1075, 915, "right")
wardrobe(812, 690, 872, 920)
# room 2
wardrobe(30, 815, 345, 875)
bed(32, 890, 232, 1050, "left")
wardrobe(512, 955, 580, 1062)            # niche wardrobe
# bath 1: vanity (west wall), toilet, tub (south)
rect(25, 335, 75, 440, "#fff", "#333", 1.2); add('<ellipse cx="50" cy="388" rx="15" ry="22" fill="none" stroke="#333"/>')
rect(28, 455, 80, 500, "#fff", "#333", 1.2); add('<ellipse cx="62" cy="477" rx="15" ry="19" fill="none" stroke="#333"/>')
rect(25, 505, 185, 575, "#fff", "#333", 1.2); add('<rect x="31" y="511" width="148" height="58" rx="22" fill="#eef4fa" stroke="#333"/>')
# bath 2: shower, toilet, sink
rect(25, 725, 105, 805, "#eef4fa", "#333", 1.2); line(25, 725, 105, 805, 0.8, "#777"); line(25, 805, 105, 725, 0.8, "#777")
rect(60, 585, 110, 640, "#fff", "#333", 1.2); add('<ellipse cx="85" cy="623" rx="15" ry="17" fill="none" stroke="#333"/>')
rect(128, 585, 183, 625, "#fff", "#333", 1.2); add('<ellipse cx="155" cy="607" rx="17" ry="12" fill="none" stroke="#333"/>')
# family room: sofa, TV unit, armchairs, coffee table
rect(640, 495, 880, 585, "#fff", "#333", 1.3)
line(720, 495, 720, 585, 1); line(800, 495, 800, 585, 1)
rect(680, 390, 840, 412, "#fff", "#333", 1.2)
rect(740, 440, 800, 480, "#fff", "#333", 1)
rect(925, 430, 1000, 500, "#fff", "#333", 1.2); rect(1005, 430, 1075, 500, "#fff", "#333", 1.2)

# ---------------------------------------------------------------- labels
def small(cx, cy, name, dims, size=14):
    text(cx, cy, name, size, "bold"); text(cx, cy + 15, "\u202a"+dims+"\u202c", 11, "normal", "#333")

room_label(215, 165, "ח׳ 5 · ילדים ממ״ד", 405, 280)
text(215, 205, "(קיים · ללא שינוי)", 11, "normal", "#555")
small(535, 105, "ח. כביסה", "160×245")
room_label(765, 250, "ח׳ 4 · ילדים", 280, 350)
small(105, 380, "", "")
text(135, 545, "", 1)
small(105, 340, "", "")
# bath 1 / bath 2
text(120, 420, "", 1)
small(130, 375, "", "")
# stairs / halls / family
text(255, 372, "מסדרון", 13, "normal", "#444")
text(560, 345, "מבואה", 13, "normal", "#444")
text(990, 545, "ח. משפחה", 20, "bold"); text(990, 567, "\u202a568×218\u202c · כ-12.4 מ״ר", 12, "normal", "#333")
text(425, 760, "מבואה / מעבר", 13, "normal", "#444")
room_label(645, 800, "ח׳ 3 · ילדים", 278, 313, 15)
room_label(938, 790, "ח׳ 6 · ילדים", 270, 313, 15)
room_label(265, 940, "ח׳ 2 · אורחים", 487, 247)
small(105, 440, "", "")
text(105, 545, "אמבטיה", 13, "bold"); text(105, 560, "\u202a160×250\u202c", 10)
text(105, 700, "מקלחת/שירותים", 12, "bold"); text(105, 715, "\u202a160×220\u202c", 10)
text(546, 1008, "ארון", 11)

body = "\n".join(out)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-260 -190 1470 1440" font-family="Arial, Helvetica, FreeSans, sans-serif" direction="rtl">{body}</svg>'
open("/home/user/House-/floor1_v2.svg", "w").write(svg)
