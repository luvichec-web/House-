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


# ---------------------------------------------------------------- context: ground-floor outline + setback lines
add('<polygon points="0,0 1105,0 1105,950 605,950 605,1085 0,1085" fill="#f1f1ee" stroke="#999" stroke-width="1.2" stroke-dasharray="8 5"/>')
text(980, 500, "גג קומת הקרקע", 16, "bold", "#999"); text(980, 522, "(ללא בנייה)", 13, "normal", "#999")
text(300, 1050, "קונטור קומת הקרקע (מתחת)", 12, "normal", "#999")
line(41, -160, -212, 1156, 1.6, "#d11", 'stroke-dasharray="14 5 3 5"')
line(-212, 1156, 1212, 997, 1.6, "#d11", 'stroke-dasharray="14 5 3 5"')
text(-150, 640, "קו בניין", 14, "normal", "#d11", rot=-79)

# ---------------------------------------------------------------- floor fill
add('<polygon points="25,25 775,25 775,925 580,925 580,975 25,975" fill="#fdfcf8"/>')

# ---------------------------------------------------------------- walls
EXT = "url(#ext)"
for r in [(0,0,25,1000),(0,0,800,25),(775,0,800,950),(580,925,800,950),(580,925,605,1000),(0,975,605,1000)]:
    rect(*r, fill=EXT)
# mamad (fixed)
rect(430, 0, 455, 325, fill=EXT); rect(25, 305, 455, 325, fill=EXT)
# stair shaft walls (fixed)
rect(185, 325, 198, 709); rect(188, 697, 336, 709)
# K1 south wall
rect(455, 375, 775, 385)
# band north wall (towards the stairs spine) = bath1 south wall / parents' north wall
rect(25, 705, 512, 715)
# ensuite / closet partitions
rect(175, 715, 185, 975); rect(25, 905, 175, 915)
# K2
rect(512, 600, 522, 925); rect(512, 600, 775, 610)

# ---------------------------------------------------------------- windows & doors
window(0, 99, 25, 238)           # mamad W
window(0, 440, 25, 520)          # bath W
window(0, 760, 25, 840)          # ensuite W
window(215, 975, 335, 1000)      # parents S
window(365, 975, 485, 1000)      # parents S
window(775, 120, 800, 260)       # K1 E
window(775, 420, 800, 560)       # hub E
window(775, 690, 800, 830)       # K2 E
window(560, 925, 700, 950)       # K2 S

door(365, 305, 80, (-1, 0), (0, -1), (285, 305, 365, 325))     # mamad
door(185, 340, 70, (0, 1), (-1, 0), (185, 340, 198, 410))      # bath
door(670, 385, 70, (-1, 0), (0, -1), (600, 375, 670, 385))     # K1
door(610, 610, 70, (-1, 0), (0, 1), (540, 600, 610, 610))      # K2
door(500, 715, 80, (-1, 0), (0, 1), (420, 705, 500, 715))      # parents
door(185, 725, 70, (0, 1), (1, 0), (175, 725, 185, 795))      # ensuite (opens into bedroom)
gap(175, 920, 185, 970)
for yy in (920, 945, 970): line(175, yy, 185, yy, 1, "#1b2a3a")   # closet sliding doors

# ---------------------------------------------------------------- stairs (fixed)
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
text(405, 400, "מסדרון", 12, "normal", "#444")
text(465, 640, "מעבר", 12, "normal", "#444")

# ---------------------------------------------------------------- furniture
bed(30, 30, 140, 235, "top"); wardrobe(370, 25, 430, 305)                    # mamad
bed(680, 30, 770, 230, "top"); wardrobe(458, 90, 518, 370); rect(540, 28, 650, 80, "#fff", "#333", 1.2)   # K1
bed(675, 690, 765, 890, "right"); wardrobe(522, 700, 582, 920)             # K2
rect(600, 500, 760, 592, "#fff", "#333", 1.3); line(653, 500, 653, 592, 1); line(707, 500, 707, 592, 1)  # sofa
rect(640, 389, 760, 411, "#fff", "#333", 1.2)                               # TV unit
# bath 1: vanity, toilet, tub, washer + dryer
rect(25, 335, 75, 440, "#fff", "#333", 1.2); add('<ellipse cx="50" cy="388" rx="15" ry="22" fill="none" stroke="#333"/>')
rect(28, 455, 80, 500, "#fff", "#333", 1.2); add('<ellipse cx="62" cy="477" rx="15" ry="19" fill="none" stroke="#333"/>')
rect(25, 510, 185, 580, "#fff", "#333", 1.2); add('<rect x="31" y="516" width="148" height="58" rx="22" fill="#eef4fa" stroke="#333"/>')
rect(30, 640, 90, 700, "#fff", "#333", 1.2); add('<circle cx="60" cy="670" r="19" fill="none" stroke="#333"/>')
rect(100, 640, 160, 700, "#fff", "#333", 1.2); add('<circle cx="130" cy="670" r="19" fill="none" stroke="#333"/>')
# ensuite: shower, toilet, sink
rect(25, 825, 115, 905, "#eef4fa", "#333", 1.2); line(25, 825, 115, 905, 0.8, "#777"); line(25, 905, 115, 825, 0.8, "#777")
rect(45, 715, 95, 770, "#fff", "#333", 1.2); add('<ellipse cx="70" cy="753" rx="15" ry="17" fill="none" stroke="#333"/>')
rect(115, 715, 172, 755, "#fff", "#333", 1.2); add('<ellipse cx="143" cy="735" rx="17" ry="12" fill="none" stroke="#333"/>')
wardrobe(25, 920, 172, 975)                                                  # closet
# parents' bedroom
bed(262, 722, 418, 925, "top"); wardrobe(452, 800, 512, 975)

# ---------------------------------------------------------------- labels
def small(cx, cy, name, dims, size=14):
    text(cx, cy, name, size, "bold"); text(cx, cy + 15, "‪"+dims+"‬", 11, "normal", "#333")
room_label(215, 165, "ח׳ 1 · ילדים ממ״ד", 405, 280)
text(215, 205, "(קיים · ללא שינוי)", 11, "normal", "#555")
room_label(590, 210, "ח׳ 2 · ילדים", 320, 350)
room_label(630, 780, "ח׳ 3 · ילדים", 253, 315, 13)
text(625, 455, "ח. משפחה / מבואה", 15, "bold"); text(625, 473, "‪263×215‬ · 5.7 מ״ר", 11, "normal", "#333")
room_label(345, 860, "ח׳ 4 · יחידת הורים", 327, 260, 16)
text(105, 612, "אמבטיה + כביסה", 12, "bold"); text(105, 626, "‪160×380‬ · 6.1 מ״ר", 10)
text(142, 790, "מקלחת צמודה", 11, "bold"); text(142, 803, "‪150×190‬", 10)
text(100, 950, "ארון", 11)

# north arrow (approx.: up, slightly to the west)
add('<g transform="translate(-130,120) rotate(-10)"><circle r="30" fill="#fff" stroke="#333"/><path d="M0,-26 L8,8 L0,2 L-8,8 Z" fill="#222"/></g>')
text(-130, 175, "צפון (בקירוב)", 12, "normal", "#333")
# gross area annotation
text(400, -50, "שטח ברוטו (קונטור חיצוני): 79.0 מ״ר", 20, "bold", "#1b2a3a")
body = "\n".join(out)
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-260 -90 1470 1190" font-family="Arial, Helvetica, FreeSans, sans-serif" direction="rtl">{body}</svg>'
open("/home/user/House-/floor1_v3.svg", "w").write(svg)

# area check
def poly_area(p):
    return abs(sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p))))/2
print("gross m2:", poly_area([(0,0),(800,0),(800,950),(605,950),(605,1000),(0,1000)])/1e4)
