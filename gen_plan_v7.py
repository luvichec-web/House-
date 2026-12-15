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


# ---------------------------------------------------------------- site lines
line(41, -160, -212, 1156, 1.6, "#d11", 'stroke-dasharray="14 5 3 5"')
line(-212, 1156, 1212, 997, 1.6, "#d11", 'stroke-dasharray="14 5 3 5"')
text(-150, 640, "קו בניין", 14, "normal", "#d11", rot=-79)
# terrace (original, on the roof of the ground floor)
add('<polygon points="932,25 1077,25 1077,926 878,926 878,400 932,400" fill="#f3e9d8" stroke="#555" stroke-width="1.2"/>')
for x in range(890, 1077, 22):
    y0 = 25 if x >= 932 else 400
    line(x, y0 + 4, x, 922, 0.8, "#b7a583")
text(1000, 470, "מרפסת (ללא שינוי)", 15, "bold", "#6b5a3a")

# ---------------------------------------------------------------- floor fill
add('<polygon points="26,21 905,21 905,399 853,399 853,926 580,926 580,1062 26,1062" fill="#fdfcf8"/>')

# ---------------------------------------------------------------- walls
EXT = "url(#ext)"
for r in [(0,0,26,1087),(0,0,930,21),(905,0,930,399),(853,374,930,399),(853,399,878,951),
          (510,926,878,951),(580,926,605,1087),(0,1062,605,1087)]:
    rect(*r, fill=EXT)
# mamad: original walls (west 26, top 21, east 21, bottom 21), door opening x 287..365
rect(434, 0, 455, 322, fill=EXT); rect(26, 302, 455, 322, fill=EXT)
# stair shaft (fixed) = bath 1 east wall
rect(185, 322, 198, 709); rect(188, 697, 336, 709)
# NE: laundry (open) | room 4 (+20 cm): wall moved from x=617 to x=597
rect(597, 21, 607, 374); rect(597, 374, 853, 384)
# bath 1 south wall
rect(26, 634, 185, 644)
# room 3
rect(510, 633, 520, 951); rect(510, 633, 853, 643)
# room 2 east wall (towards the hall / lobby / bath 2)
rect(328, 709, 338, 1062)
# bath 2 north wall (original position) ; walk-in closet partitions inside room 2
rect(338, 862, 520, 873); rect(185, 709, 195, 810); rect(26, 800, 195, 810)

# ---------------------------------------------------------------- windows & doors
window(0, 99, 26, 238)            # mamad W
window(0, 483, 26, 564)           # bath 1 W
window(0, 826, 26, 967)           # room 2 W
window(117, 1062, 258, 1087)      # room 2 S
window(412, 1062, 497, 1087)      # bath 2 S
window(905, 143, 930, 285)        # room 4 E
window(853, 412, 878, 571)        # family room E
window(853, 692, 878, 825)        # room 3 E
window(621, 926, 758, 951)        # room 3 S

door(365, 302, 80, (-1, 0), (0, -1), (287, 302, 365, 322))     # mamad (as original)
door(185, 340, 70, (0, 1), (-1, 0), (185, 335, 198, 405))      # bath 1
door(607, 270, 80, (0, -1), (1, 0), (597, 190, 607, 270))      # room 4 (moved north)
door(520, 664, 74, (0, 1), (1, 0), (510, 664, 520, 738))       # room 3
door(328, 717, 76, (0, 1), (-1, 0), (328, 717, 338, 793))      # parents' entrance (original position)
# walk-in closet: sliding door from the bedroom
gap(60, 800, 140, 810)
for xx in (60, 100, 140): line(xx, 800, xx, 810, 1.3, "#1b2a3a")
line(60, 805, 140, 805, 1, "#1b2a3a")
door(338, 1057, 65, (0, -1), (1, 0), (328, 992, 338, 1057))    # bedroom -> bath 2

# ---------------------------------------------------------------- stairs (fixed, as original)
rect(293, 418, 512, 512, "#fff", "#222", 1.3)
for i in range(1, 10):
    line(293 + i * 219 / 10, 418, 293 + i * 219 / 10, 512, 1)
rect(293, 512, 407, 598, "#f1f1f1", "#222", 1.3)
rect(198, 598, 407, 697, "#fff", "#222", 1.3)
for i in range(1, 10):
    line(198 + i * 209 / 10, 598, 198 + i * 209 / 10, 697, 1)
add('<path d="M 330 465 L 490 465 M 478 457 L 490 465 L 478 473" stroke="#222" fill="none" stroke-width="1.4"/>')
add('<path d="M 390 680 L 230 680 M 242 672 L 230 680 L 242 688" stroke="#222" fill="none" stroke-width="1.4"/>')
text(350, 560, "חדר", 13); text(350, 576, "מדרגות", 13)
line(198, 512, 293, 512, 1.6, "#777", 'stroke-dasharray="6 3"')

# ---------------------------------------------------------------- furniture
bed(31, 28, 131, 228, "top"); wardrobe(373, 21, 434, 301)                    # mamad
# laundry (open, no door)
rect(465, 135, 525, 195, "#fff", "#333", 1.2); add('<circle cx="495" cy="165" r="19" fill="none" stroke="#333"/>')
rect(465, 201, 525, 261, "#fff", "#333", 1.2); add('<circle cx="495" cy="231" r="19" fill="none" stroke="#333"/>')
wardrobe(458, 24, 594, 76)
line(455, 282, 597, 282, 1.4, "#777", 'stroke-dasharray="7 4"')
# room 4: bed + wardrobe along the whole south wall
bed(715, 24, 903, 114, "right"); wardrobe(607, 314, 905, 374)
# family room
rect(610, 540, 850, 632, "#fff", "#333", 1.3); line(690, 540, 690, 632, 1); line(770, 540, 770, 632, 1)
rect(640, 395, 800, 418, "#fff", "#333", 1.2)
# room 3
wardrobe(520, 753, 580, 925); bed(752, 735, 850, 925, "right")
# bath 1 (original)
rect(26, 332, 76, 440, "#fff", "#333", 1.2); add('<ellipse cx="51" cy="386" rx="15" ry="22" fill="none" stroke="#333"/>')
rect(28, 495, 100, 560, "#fff", "#333", 1.2); add('<ellipse cx="66" cy="528" rx="17" ry="22" fill="none" stroke="#333"/>')
rect(26, 570, 185, 634, "#fff", "#333", 1.2); add('<rect x="32" y="576" width="147" height="52" rx="22" fill="#eef4fa" stroke="#333"/>')
# room 2 (parents): original wardrobe + wardrobe along the stair wall + bed
# walk-in closet: hanging rails on north + west walls
wardrobe(26, 644, 185, 704); wardrobe(26, 704, 86, 798)
bed(32, 830, 232, 990, "left"); wardrobe(268, 835, 328, 960)
# hall closet (the original 170 strip, doors on the hall side)
wardrobe(338, 809, 510, 862)
for xx in (395, 453): line(xx, 809, xx, 862, 1.2, '#333')
# bath 2 (with shower)
rect(345, 880, 395, 925, "#fff", "#333", 1.2); add('<ellipse cx="370" cy="902" rx="17" ry="12" fill="none" stroke="#333"/>')
rect(440, 878, 482, 936, "#fff", "#333", 1.2); add('<ellipse cx="461" cy="908" rx="14" ry="19" fill="none" stroke="#333"/>')
rect(460, 985, 580, 1062, "#eef4fa", "#333", 1.2); line(460, 985, 580, 1062, 0.8, "#777"); line(460, 1062, 580, 985, 0.8, "#777")

# ---------------------------------------------------------------- labels
def small(cx, cy, name, dims, size=14):
    text(cx, cy, name, size, "bold"); text(cx, cy + 15, "‪"+dims+"‬", 11, "normal", "#333")
room_label(215, 165, "ח׳ 5 · ילדים ממ״ד", 405, 280)
text(215, 205, "(קיים · קירות ללא שינוי)", 11, "normal", "#555")
small(525, 110, "כביסה", "142×260 · פתוח, ללא דלת")
room_label(755, 215, "ח׳ 4 · ילדים", 300, 350)
text(740, 500, "ח. משפחה", 20, "bold")
room_label(690, 770, "ח׳ 3 · ילדים", 333, 283, 15)
text(420, 372, "מסדרון", 13, "normal", "#444")
text(425, 760, "מעבר", 12, "normal", "#444")
text(105, 500, "", 1)
small(105, 405, "אמבטיה", "159×312")
text(255, 905, "ח׳ 2 · יחידת הורים", 15, "bold"); text(255, 925, "\u202a302×252 + 133×101\u202c · 8.9 מ״ר", 11, "normal", "#333")
text(105, 752, "ארון הליכה", 13, "bold"); text(140, 770, "\u202a159×156\u202c · 2.5 מ״ר", 11, "normal", "#333")
text(424, 842, "ארון מסדרון", 11, "bold")
small(400, 1000, "מקלחת צמודה", "172×189 + 70×111", 12)

text(465, -50, "קונטור מקורי · 86 מ״ר לפי התוכנית", 20, "bold", "#1b2a3a")
add('<g transform="translate(-130,120) rotate(-10)"><circle r="30" fill="#fff" stroke="#333"/><path d="M0,-26 L8,8 L0,2 L-8,8 Z" fill="#222"/></g>')
text(-130, 175, "צפון (בקירוב)", 12, "normal", "#333")
body = "\n".join(out)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-260 -90 1470 1240" font-family="Arial, Helvetica, FreeSans, sans-serif" direction="rtl">{body}</svg>'
open("/home/user/House-/floor1_v7.svg", "w").write(svg)
