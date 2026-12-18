# Elevations of the house (E / W / S), cm units, z up. Assumptions are listed in the HTML notes.
GR = -300          # west yard grade: terrain steps down 3 m west of the basement east wall
F1, F2 = 315, 585  # top of ground-floor slab level / roof of upper floor (relative to ground floor = 0)
PAR = 40           # roof parapet
BSM = -270
WALL, WALL2, STONE, CAP = "url(#pl)", "url(#pl2)", "#a8947c", "#bda47f"

def mk(width, xmin, xmax, zmin, zmax, body, title, labelx):
    pad = 120; TOP = 430
    vw, vh = xmax - xmin + 2*pad + 140, zmax - zmin + pad + TOP + 80
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{xmin-pad-60} {-zmax-TOP} {vw} {vh}" style="width:100%;border:1px solid #ccd" font-family="Arial">'
    s += f'<defs><linearGradient id="pl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0c9a6"/><stop offset="1" stop-color="#d3b890"/></linearGradient><linearGradient id="pl2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfb48c"/><stop offset="1" stop-color="#c2a67d"/></linearGradient><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe3f1"/><stop offset="1" stop-color="#f4efe4"/></linearGradient><linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#bcd3e2"/><stop offset="1" stop-color="#7e9db3"/></linearGradient></defs>'
    s += f'<rect x="{xmin-pad-60}" y="{-zmax-TOP}" width="{vw}" height="{vh}" fill="url(#sky)"/>' + body + f'<text x="{(xmin+xmax)/2}" y="{-zmax-TOP+70}" font-size="46" font-weight="bold" text-anchor="middle" fill="#1b2a3a">{title}</text><text x="{(xmin+xmax)/2}" y="{-zmax-TOP+120}" font-size="30" text-anchor="middle" fill="#556">{labelx}</text></svg>'
    return s

class Elev:
    def __init__(self, mapx): self.m = mapx; self.o = []
    def rect(self, a, b, z1, z2, fill, stroke="#9a8460", sw=2, extra="", rx=0):
        x1, x2 = sorted((self.m(a), self.m(b)))
        self.o.append(f'<rect x="{x1}" y="{-z2}" width="{x2-x1}" height="{z2-z1}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" rx="{rx}" {extra}/>')
    def win(self, a, b, z1, z2, shutter=False, door=False):
        self._lbl = (a, b, z1, z2)
        self.rect(a, b, z1, z2, "url(#gl)", "#4a3a2a", 5, rx=0)
        x1, x2 = sorted((self.m(a), self.m(b)))
        mid = (x1+x2)/2
        self.o.append(f'<line x1="{mid}" y1="{-z2}" x2="{mid}" y2="{-z1}" stroke="#4a3a2a" stroke-width="3"/>')
        if not door: self.o.append(f'<line x1="{x1}" y1="{-(z1+z2)/2}" x2="{x2}" y2="{-(z1+z2)/2}" stroke="#4a3a2a" stroke-width="2"/>')
        self.lbl()
        if shutter:
            for i in range(1, 9):
                zz = z1 + (z2-z1)*i/9
                self.o.append(f'<line x1="{x1}" y1="{-zz}" x2="{x2}" y2="{-zz}" stroke="#667" stroke-width="2"/>')
    def lbl(self):
        a, b, z1, z2 = self._lbl
        base = max(l for l in (BSM, 0, F1) if l <= z1 + 20)
        sill = z1 - base if z1 - base > 10 else 0
        x1, x2 = sorted((self.m(a), self.m(b))); mid = (x1+x2)/2
        zc = (z1+z2)/2
        self.o.append(f'<text x="{mid}" y="{-zc-4}" font-size="21" text-anchor="middle" fill="#10202e" font-weight="bold">\u202a{abs(b-a)}×{z2-z1}\u202c</text>')
        self.o.append(f'<text x="{mid}" y="{-zc+20}" font-size="19" text-anchor="middle" fill="#10202e">סף {sill}</text>')
    def hdim(self, a, b, z, txt, col="#0b5d8a"):
        x1, x2 = sorted((self.m(a), self.m(b))); y = -z
        self.o.append(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{col}" stroke-width="2.5"/>')
        for x in (x1, x2): self.o.append(f'<line x1="{x}" y1="{y-14}" x2="{x}" y2="{y+14}" stroke="{col}" stroke-width="2.5"/><line x1="{x-8}" y1="{y+8}" x2="{x+8}" y2="{y-8}" stroke="{col}" stroke-width="2.5"/>')
        self.o.append(f'<text x="{(x1+x2)/2}" y="{y-10}" font-size="27" text-anchor="middle" fill="{col}">\u202a{txt}\u202c</text>')
    def vdim(self, xs, z1, z2, txt, col="#0b5d8a"):
        self.o.append(f'<line x1="{xs}" y1="{-z1}" x2="{xs}" y2="{-z2}" stroke="{col}" stroke-width="2.5"/>')
        for z in (z1, z2): self.o.append(f'<line x1="{xs-14}" y1="{-z}" x2="{xs+14}" y2="{-z}" stroke="{col}" stroke-width="2.5"/><line x1="{xs-8}" y1="{-z-8}" x2="{xs+8}" y2="{-z+8}" stroke="{col}" stroke-width="2.5"/>')
        self.o.append(f'<text x="{xs-14}" y="{-(z1+z2)/2}" font-size="27" text-anchor="middle" fill="{col}" transform="rotate(-90 {xs-14} {-(z1+z2)/2})">\u202a{txt}\u202c</text>')
    def line(self, a, b, z, col="#444", sw=3): 
        self.o.append(f'<line x1="{self.m(a)}" y1="{-z}" x2="{self.m(b)}" y2="{-z}" stroke="{col}" stroke-width="{sw}"/>')
    def railing(self, a, b, z1, z2):
        x1, x2 = sorted((self.m(a), self.m(b)))
        self.o.append(f'<rect x="{x1}" y="{-z2}" width="{x2-x1}" height="{z2-z1}" fill="#dfeaf2" fill-opacity=".55" stroke="#445" stroke-width="3"/>')
        n = int((x2-x1)//60)
        for i in range(n+1): self.o.append(f'<line x1="{x1+i*(x2-x1)/max(n,1)}" y1="{-z2}" x2="{x1+i*(x2-x1)/max(n,1)}" y2="{-z1}" stroke="#445" stroke-width="2"/>')
    def text(self, x, z, t, size=30, col="#1b2a3a", anchor="start"):
        self.o.append(f'<text x="{x}" y="{-z}" font-size="{size}" fill="{col}" text-anchor="{anchor}">{t}</text>')

def levels(e, xl, xr, bsm=True):
    for z, t in ((BSM, "מפלס מרתף −2.70"), (0, "מפלס קרקע ±0.00"), (F1, "מפלס עליון +3.15"), (F2, "גג +5.85")):
        if z == BSM and not bsm: continue
        e.o.append(f'<line x1="{xl-40}" y1="{-z}" x2="{xr+40}" y2="{-z}" stroke="#a33" stroke-width="1.5" stroke-dasharray="14 10"/>')
        e.text(xr+50, z-8, t, 30, "#a33")

def ground_and_soil(e, xl, xr, gz):
    e.o.append(f'<rect x="{xl-250}" y="{-gz}" width="{xr-xl+500}" height="{130}" fill="#a58f6c"/>')
    e.o.append(f'<line x1="{xl-250}" y1="{-gz}" x2="{xr+250}" y2="{-gz}" stroke="#3f6b3a" stroke-width="10"/>')

# ---------------------------------------------------------------- WEST (viewer faces east, north on the left): sx = y
def west():
    e = Elev(lambda y: y)
    ground_and_soil(e, 0, 1424, GR)
    e.rect(0, 1424, GR, 0, STONE, rx=0)                   # exposed basement
    for a, b in ((99,238),(333,472),(607,745),(850,988)): e.win(a, b, -180, -60)      # basement windows (re-measured from the plan)
    for a, b in ((509,587),(1094,1167)): e.win(a, b, -285, -60, door=True)             # basement doors (west exits)
    e.rect(0, 1087, 0, F1, WALL, rx=0); e.rect(0, 1087, F1, F2, WALL, rx=0)
    e.rect(0, 1087, F2, F2+PAR, CAP, sw=2, rx=0)
    for a, b, z1, z2 in ((80,300,90,240),(527,600,150,240),(717,1003,90,240)): e.win(a, b, z1, z2)
    e.win(99, 238, F1+90, F1+210, shutter=True); e.win(483, 564, F1+150, F1+240); e.win(826, 967, F1+90, F1+220)
    e.line(0, 1087, F1, "#9a8460", 5)
    e.vdim(-80, 0, F1, "315"); e.vdim(-80, F1, F2, "270"); e.vdim(-80, F2, F2+PAR, "40"); e.vdim(-80, BSM, 0, "270")
    e.hdim(0, 1087, F2+PAR+60, "1087 (קומות עליונות)"); e.hdim(0, 1424, F2+PAR+140, "1424 (מרתף)")
    levels(e, 0, 1424)
    pass
    return mk(0, 0, 1424, GR, F2+PAR, "".join(e.o), "חזית מערב", "מבט ממערב · החזית פונה למערב-דרום-מערב (WSW), בקירוב")

# ---------------------------------------------------------------- SOUTH (viewer faces north, west left): sx = x
def south():
    e = Elev(lambda x: x)
    ground_and_soil(e, 0, 1105, 0)
    # far -> near
    e.rect(878, 930, F1, F2, WALL2, rx=0); e.rect(878, 930, F2, F2+PAR, CAP, rx=0)
    e.rect(600, 1105, 0, F1, WALL2, rx=0)
    e.rect(605, 878, F1, F2, WALL2, rx=0); e.rect(605, 878, F2, F2+PAR, CAP, rx=0)
    e.win(659, 777, 0, 210, door=True); e.win(840, 1030, 100, 220)
    e.win(621, 758, F1+90, F1+220)
    e.railing(878, 1105, F1, F1+110)
    e.rect(0, 600, 0, F1, WALL, rx=0); e.rect(0, 605, F1, F2, WALL, rx=0); e.rect(0, 605, F2, F2+PAR, CAP, sw=2, rx=0)
    e.win(89, 279, 100, 220)
    e.win(412, 497, F1+150, F1+240); e.win(515, 575, F1+150, F1+240)
    e.line(0, 1105, F1, "#9a8460", 5)
    e.vdim(-80, 0, F1, "315"); e.vdim(-80, F1, F2, "270"); e.vdim(-80, F2, F2+PAR, "40")
    e.hdim(0, 605, F2+PAR+60, "605"); e.hdim(605, 878, F2+PAR+60, "273"); e.hdim(878, 930, F2+PAR+60, "52")
    e.hdim(0, 600, F2+PAR+130, "600"); e.hdim(600, 1105, F2+PAR+130, "505"); e.hdim(0, 1105, F2+PAR+200, "1105 (רוחב כולל קומת קרקע)")
    levels(e, 0, 1105, False)
    pass
    return mk(0, 0, 1105, -120, F2+PAR, "".join(e.o), "חזית דרום", "מבט מדרום · החזית פונה לדרום-דרום-מזרח (SSE), בקירוב")

# ---------------------------------------------------------------- EAST (viewer faces west, north on the right): sx = 1424 - y
def east():
    Y = 1424
    e = Elev(lambda y: Y - y)
    ground_and_soil(e, 0, Y, 0)
    # far -> near
    e.rect(943, 1087, 0, F1, WALL2, rx=0)
    e.rect(951, 1087, F1, F2, WALL2, rx=0); e.rect(951, 1087, F2, F2+PAR, CAP, rx=0)
    e.rect(399, 951, F1, F2, WALL, rx=0); e.rect(399, 951, F2, F2+PAR, CAP, sw=2, rx=0)
    e.rect(0, 399, F1, F2, WALL2, rx=0); e.rect(0, 399, F2, F2+PAR, CAP, rx=0)
    e.rect(0, 943, 0, F1, WALL, rx=0)
    e.win(100, 380, 5, 260, door=True); e.win(527, 807, 5, 260, door=True)
    e.win(143, 285, F1+90, F1+220); e.win(412, 571, F1+5, F1+240, door=True); e.win(692, 825, F1+90, F1+220)
    e.railing(25, 926, F1, F1+110)
    e.line(0, 1087, F1, "#9a8460", 5)
    vx = e.m(1087) - 80
    e.vdim(vx, 0, F1, "315"); e.vdim(vx, F1, F2, "270"); e.vdim(vx, F2, F2+PAR, "40")
    e.hdim(0, 399, F2+PAR+60, "399"); e.hdim(399, 951, F2+PAR+60, "552"); e.hdim(951, 1087, F2+PAR+60, "136")
    e.hdim(0, 943, F2+PAR+130, "943"); e.hdim(943, 1087, F2+PAR+130, "144"); e.hdim(0, 1087, F2+PAR+200, "1087 (עומק כולל)")
    levels(e, 0, Y, False)
    pass
    return mk(0, 0, Y, -120, F2+PAR, "".join(e.o), "חזית מזרח", "מבט ממזרח · החזית פונה למזרח-צפון-מזרח (ENE), בקירוב")

notes = """<div class="card"><h2>הנחות שעליהן מבוססת ההדמיה (נא לתקן)</h2><ul>
<li><b>גבהים (לפי הנחיותייך):</b> קומת קרקע 3.15 מ', קומה עליונה 2.70 מ', מרתף 2.70 מ', מעקה גג 0.40 מ'.</li>
<li><b>כיווני שמיים:</b> לפי הנחיית התוכנית ("למטה זה דרום עם מעט מזרח"), הבית מסובב קלות: החזית הדרומית פונה לדרום-דרום-מזרח, המזרחית למזרח-צפון-מזרח והמערבית למערב-דרום-מערב. הזווית המדויקת לא ידועה, והציון הוא בקירוב.</li>
<li><b>מידות:</b> בס"מ. מידות החלונות הן רוחב×גובה, ו"סף" הוא גובה הסף מהרצפה. המידות הכוללות נגזרו מהתוכניות לפי המידות הכתובות עליהן.</li>
<li><b>סגנון:</b> ים-תיכוני: טיח חלק בגוון חום בהיר, פינות ישרות (בוטלו הפינות המעוגלות), מסגרות חלונות בגוון חום כהה.</li>
<li><b>מפלס קרקע:</b> המגרש מדורג: מדרגה של 3 מ' בקו הקיר המזרחי של המרתף. ממזרח ומדרום לקו הזה הקרקע במפלס קומת הקרקע, ולכן המרתף אינו נראה בחזיתות מזרח ודרום. בחזית המערבית הקרקע נמוכה ב-3 מ' והמרתף נראה במלואו.</li>
<li><b>חלונות:</b> המיקומים והרוחבים נגזרו מהתוכניות (קנה מידה לפי המידות הכתובות). גובה הסף והמשקוף הם הנחה סטנדרטית (סף 0.9 מ' בחדרים, 1.5 מ' בחדרי רחצה, זיגוג מרצפה עד תקרה בחזית המזרחית של קומת הקרקע).</li>
<li>הקומה העליונה נסוגה ממזרח, והגג של קומת הקרקע משמש כמרפסת עם מעקה זכוכית (לפי התוכנית).</li>
<li>אין חזית צפונית, כי הקיר משותף עם השכן. בחזית הדרומית, חלון חדר השינה של ההורים בוטל, וחלון המקלחון נוסף לפי שינויי התכנון.</li>
<li>בחזית המערבית: 4 חלונות מרתף ושתי דלתות יציאה (אחת ליד המטבח ואחת לקליניקה), לפי מדידה מחודשת של התוכנית. מדרגות חיצוניות וחומרי גמר לא מוצגים. הצבעים הם להמחשה בלבד.</li></ul></div>"""
html = '<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>חזיתות הבית</title><style>body{font-family:Arial,sans-serif;max-width:1300px;margin:16px auto;padding:0 12px;color:#1b2a3a;line-height:1.6}.card{background:#f4f7fa;border-radius:8px;padding:8px 18px;margin:14px 0}</style></head><body><h1>וילה משפחת לוביץ\' – חזיתות (הדמיה)</h1>' + south() + "<br>" + east() + "<br>" + west() + notes + "</body></html>"
open("/home/user/House-/elevations_v1.html", "w").write(html)
