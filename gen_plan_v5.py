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


# ---------------------------------------------------------------- context
add('<polygon points="0,0 1105,0 1105,950 605,950 605,1085 0,1085" fill="#f1f1ee" stroke="#999" stroke-width="1.2" stroke-dasharray="8 5"/>')
text(780, 800, "גג קומת הקרקע (ללא בנייה)", 14, "bold", "#999")
text(300, 1045, "קונטור קומת הקרקע (מתחת)", 12, "normal", "#999")
line(41, -160, -212, 1156, 1.6, "#d11", 'stroke-dasharray="14 5 3 5"')
line(-212, 1156, 1212, 997, 1.6, "#d11", 'stroke-dasharray="14 5 3 5"')
text(-150, 640, "קו בניין", 14, "normal", "#d11", rot=-79)

# ---------------------------------------------------------------- floor fill
add('<polygon points="26,21 905,21 905,719 570,719 570,995 26,995" fill="#fdfcf8"/>')

# ---------------------------------------------------------------- walls
EXT = "url(#ext)"
for r in [(0,0,26,1020),(0,0,930,21),(905,0,930,744),(595,719,930,744),(570,709,595,1020),(0,995,595,1020)]:
    rect(*r, fill=EXT)
# mamad: exact original walls (west 26, top 21, east 21, bottom 21), door opening x 287..365
rect(434, 0, 455, 322, fill=EXT); rect(26, 301, 455, 322, fill=EXT)
# stair shaft (fixed)
rect(185, 325, 198, 709); rect(188, 697, 336, 709)
# NE: laundry (open, no door) | room 4 ; room 4 / room 3 wall
rect(595, 21, 605, 371)
rect(605, 371, 905, 381)
# room 3 west wall
rect(630, 381, 640, 719); rect(512, 609, 522, 709); rect(522, 609, 630, 619)
# band north wall (bath1 + closet above, parents' unit below)
rect(26, 575, 185, 585); rect(26, 709, 630, 719)
# parents' unit partitions: bedroom | lobby+ensuite ; lobby | ensuite
rect(400, 719, 410, 995); rect(410, 795, 570, 805)

# ---------------------------------------------------------------- windows & doors
window(0, 99, 26, 238)           # mamad W
window(0, 440, 26, 520)          # bath W
window(0, 790, 26, 920)          # parents W
window(80, 995, 210, 1020)       # parents S
window(240, 995, 370, 1020)      # parents S
window(440, 995, 540, 1020)      # ensuite S
window(905, 143, 930, 285)       # room 4 E
window(905, 430, 930, 570)       # room 3 E
window(700, 719, 840, 744)       # room 3 S

door(365, 301, 80, (-1, 0), (0, -1), (287, 301, 365, 322))     # mamad (opens inward, as original)
door(185, 340, 70, (0, 1), (-1, 0), (185, 340, 198, 410))      # bath 1
door(605, 290, 80, (0, 1), (1, 0), (595, 290, 605, 371))       # room 4
door(640, 425, 70, (0, 1), (1, 0), (630, 425, 640, 495))       # room 3
bed(815, 440, 903, 640, "right")
wardrobe(650, 659, 800, 719); rect(650, 385, 730, 435, "#fff", "#333", 1.2)
# vestibule: bench + shared storage
rect(545, 470, 625, 580, "#fff", "#333", 1.2)
wardrobe(524, 621, 628, 707)
# bath 1
door(605, 290, 80, (0, 1), (1, 0), (595, 290, 605, 371))       # room 4
door(640, 425, 70, (0, 1), (1, 0), (630, 425, 640, 495))       # room 3
door(500, 719, 75, (-1, 0), (0, 1), (425, 709, 500, 719))      # parents lobby (from spine)
door(410, 725, 70, (0, 1), (-1, 0), (400, 725, 410, 795))      # bedroom <-> lobby
door(435, 805, 70, (1, 0), (0, 1), (435, 795, 505, 805))       # ensuite
gap(535, 609, 620, 619)
for xx in (535, 577, 620): line(xx, 609, xx, 619, 1.3, "#1b2a3a")   # storage sliding door
# walk-in closet: sliding door in the band north wall
gap(60, 709, 140, 719)
for xx in (60, 100, 140): line(xx, 709, xx, 719, 1.3, "#1b2a3a")
line(60, 714, 140, 714, 1, "#1b2a3a")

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
bed(31, 28, 131, 228, "top"); wardrobe(373, 21, 434, 301)                       # mamad (as original)
# laundry (open): machines + counter, dashed open edge
rect(465, 135, 525, 195, "#fff", "#333", 1.2); add('<circle cx="495" cy="165" r="19" fill="none" stroke="#333"/>')
rect(465, 201, 525, 261, "#fff", "#333", 1.2); add('<circle cx="495" cy="231" r="19" fill="none" stroke="#333"/>')
wardrobe(458, 24, 592, 76)
line(455, 280, 595, 280, 1.4, "#777", 'stroke-dasharray="7 4"')
# room 4
bed(715, 24, 903, 114, "right"); wardrobe(700, 311, 902, 371)
# room 3
bed(815, 450, 903, 650-0, "right") if False else bed(815, 440, 903, 640, "right")
wardrobe(650, 659, 800, 719); rect(650, 385, 730, 435, "#fff", "#333", 1.2)
# vestibule seating
rect(545, 470, 625, 600, "#fff", "#333", 1.2)
# bath 1
rect(26, 335, 76, 440, "#fff", "#333", 1.2); add('<ellipse cx="51" cy="388" rx="15" ry="22" fill="none" stroke="#333"/>')
rect(28, 455, 80, 500, "#fff", "#333", 1.2); add('<ellipse cx="62" cy="477" rx="15" ry="19" fill="none" stroke="#333"/>')
rect(26, 510, 185, 575, "#fff", "#333", 1.2); add('<rect x="32" y="516" width="147" height="53" rx="22" fill="#eef4fa" stroke="#333"/>')
# walk-in closet: hanging rails both sides + shelves
wardrobe(26, 590, 86, 705); wardrobe(125, 590, 185, 705)
# parents' bedroom: bed (head west under window), wardrobes
bed(30, 790, 230, 950, "left"); wardrobe(340, 810, 400, 985); wardrobe(200, 719, 380, 779)
# ensuite
rect(535, 810, 570, 860, "#fff", "#333", 1.2); add('<ellipse cx="552" cy="835" rx="10" ry="16" fill="none" stroke="#333"/>')
rect(528, 880, 570, 940, "#fff", "#333", 1.2); add('<ellipse cx="548" cy="910" rx="14" ry="19" fill="none" stroke="#333"/>')
rect(410, 905, 495, 995, "#eef4fa", "#333", 1.2); line(410, 905, 495, 995, 0.8, "#777"); line(410, 995, 495, 905, 0.8, "#777")

# ---------------------------------------------------------------- labels
def small(cx, cy, name, dims, size=14):
    text(cx, cy, name, size, "bold"); text(cx, cy + 15, "‪"+dims+"‬", 11, "normal", "#333")
room_label(215, 165, "ח׳ 5 · ילדים ממ״ד", 405, 280)
text(215, 205, "(קיים · קירות ללא שינוי)", 11, "normal", "#555")
small(525, 110, "כביסה", "140×259 · פתוח, ללא דלת")
text(525, 300, "", 1)
room_label(755, 215, "ח׳ 4 · ילדים", 300, 350)
room_label(765, 510, "ח׳ 3 · ילדים", 265, 338, 15)
text(575, 440, "מבואה", 13, "normal", "#444")
text(575, 600, "אחסון", 11, "normal", "#444")
text(300, 372, "מסדרון", 13, "normal", "#444")
small(105, 540, "אמבטיה", "159×250")
small(105, 655, "ארון בגדים (הורים)", "159×124", 12)
room_label(220, 880, "ח׳ 2 · יחידת הורים", 374, 276, 15)
small(490, 755, "מבואת יחידה", "160×76", 11)
small(490, 835, "מקלחת", "160×190", 12)

text(465, -50, "שטח ברוטו (קונטור חיצוני): 85.6 מ״ר", 20, "bold", "#1b2a3a")
add('<g transform="translate(-130,120) rotate(-10)"><circle r="30" fill="#fff" stroke="#333"/><path d="M0,-26 L8,8 L0,2 L-8,8 Z" fill="#222"/></g>')
text(-130, 175, "צפון (בקירוב)", 12, "normal", "#333")
body = "\n".join(out)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-260 -90 1470 1190" font-family="Arial, Helvetica, FreeSans, sans-serif" direction="rtl">{body}</svg>'
open("/home/user/House-/floor1_v5.svg", "w").write(svg)
def poly_area(p):
    return abs(sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p))))/2
print("gross m2:", poly_area([(0,0),(930,0),(930,744),(595,744),(595,1020),(0,1020)])/1e4)
