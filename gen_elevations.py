# Elevations of the house (E / W / S), cm units, z up. Assumptions are listed in the HTML notes.
GR = -120          # grade (W and S sides) relative to ground floor level
F1, F2 = 330, 630  # top of ground-floor slab level / roof of upper floor (relative to ground floor = 0)
PAR = 40           # roof parapet
BSM = -290
WALL, WALL2, STONE, CAP = "url(#pl)", "url(#pl2)", "#a8947c", "#bda47f"

def mk(width, xmin, xmax, zmin, zmax, body, title, labelx):
    pad = 120
    vw, vh = xmax - xmin + 2*pad + 140, zmax - zmin + 2*pad + 80
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{xmin-pad-60} {-zmax-pad} {vw} {vh}" style="width:100%;border:1px solid #ccd" font-family="Arial">'
    s += f'<defs><linearGradient id="pl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0c9a6"/><stop offset="1" stop-color="#d3b890"/></linearGradient><linearGradient id="pl2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfb48c"/><stop offset="1" stop-color="#c2a67d"/></linearGradient><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe3f1"/><stop offset="1" stop-color="#f4efe4"/></linearGradient><linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#bcd3e2"/><stop offset="1" stop-color="#7e9db3"/></linearGradient></defs>'
    s += f'<rect x="{xmin-pad-60}" y="{-zmax-pad}" width="{vw}" height="{vh}" fill="url(#sky)"/>' + body + f'<text x="{(xmin+xmax)/2}" y="{-zmax-pad/2}" font-size="46" font-weight="bold" text-anchor="middle" fill="#1b2a3a">{title}</text><text x="{(xmin+xmax)/2}" y="{-zmax-pad/2+44}" font-size="28" text-anchor="middle" fill="#556">{labelx}</text></svg>'
    return s

class Elev:
    def __init__(self, mapx): self.m = mapx; self.o = []
    def rect(self, a, b, z1, z2, fill, stroke="#9a8460", sw=2, extra="", rx=0):
        x1, x2 = sorted((self.m(a), self.m(b)))
        self.o.append(f'<rect x="{x1}" y="{-z2}" width="{x2-x1}" height="{z2-z1}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" rx="{rx}" {extra}/>')
    def win(self, a, b, z1, z2, shutter=False, door=False):
        self.rect(a, b, z1, z2, "url(#gl)", "#4a3a2a", 5, rx=6)
        x1, x2 = sorted((self.m(a), self.m(b)))
        mid = (x1+x2)/2
        self.o.append(f'<line x1="{mid}" y1="{-z2}" x2="{mid}" y2="{-z1}" stroke="#4a3a2a" stroke-width="3"/>')
        if not door: self.o.append(f'<line x1="{x1}" y1="{-(z1+z2)/2}" x2="{x2}" y2="{-(z1+z2)/2}" stroke="#4a3a2a" stroke-width="2"/>')
        if shutter:
            for i in range(1, 9):
                zz = z1 + (z2-z1)*i/9
                self.o.append(f'<line x1="{x1}" y1="{-zz}" x2="{x2}" y2="{-zz}" stroke="#667" stroke-width="2"/>')
    def line(self, a, b, z, col="#444", sw=3): 
        self.o.append(f'<line x1="{self.m(a)}" y1="{-z}" x2="{self.m(b)}" y2="{-z}" stroke="{col}" stroke-width="{sw}"/>')
    def railing(self, a, b, z1, z2):
        x1, x2 = sorted((self.m(a), self.m(b)))
        self.o.append(f'<rect x="{x1}" y="{-z2}" width="{x2-x1}" height="{z2-z1}" fill="#dfeaf2" fill-opacity=".55" stroke="#445" stroke-width="3"/>')
        n = int((x2-x1)//60)
        for i in range(n+1): self.o.append(f'<line x1="{x1+i*(x2-x1)/max(n,1)}" y1="{-z2}" x2="{x1+i*(x2-x1)/max(n,1)}" y2="{-z1}" stroke="#445" stroke-width="2"/>')
    def text(self, x, z, t, size=30, col="#1b2a3a", anchor="start"):
        self.o.append(f'<text x="{x}" y="{-z}" font-size="{size}" fill="{col}" text-anchor="{anchor}">{t}</text>')

def levels(e, xl, xr):
    for z, t in ((BSM, "מפלס מרתף −2.90"), (0, "מפלס קרקע ±0.00"), (F1, "מפלס עליון +3.30"), (F2, "גג +6.30")):
        e.o.append(f'<line x1="{xl-40}" y1="{-z}" x2="{xr+40}" y2="{-z}" stroke="#a33" stroke-width="1.5" stroke-dasharray="14 10"/>')
        e.text(xr+50, z-8, t, 30, "#a33")

def ground_and_soil(e, xl, xr, gz):
    e.o.append(f'<rect x="{xl-250}" y="{-gz}" width="{xr-xl+500}" height="{170}" fill="#a58f6c"/>')
    e.o.append(f'<line x1="{xl-250}" y1="{-gz}" x2="{xr+250}" y2="{-gz}" stroke="#3f6b3a" stroke-width="10"/>')

# ---------------------------------------------------------------- WEST (viewer faces east, north on the left): sx = y
def west():
    e = Elev(lambda y: y)
    ground_and_soil(e, 0, 1424, GR)
    e.rect(0, 1424, GR, 0, STONE, rx=26)                   # exposed basement
    for a, b in ((98,326),(333,474),(514,581),(608,742),(756,984)): e.win(a, b, GR+10, -10)
    e.rect(0, 1087, 0, F1, WALL, rx=26); e.rect(0, 1087, F1, F2, WALL, rx=26)
    e.rect(0, 1087, F2, F2+PAR, CAP, sw=2, rx=20)
    for a, b, z1, z2 in ((80,300,90,240),(527,600,150,240),(717,1003,90,240)): e.win(a, b, z1, z2)
    e.win(99, 238, F1+90, F1+210, shutter=True); e.win(483, 564, F1+150, F1+240); e.win(826, 967, F1+90, F1+220)
    e.line(0, 1087, F1, "#9a8460", 5)
    levels(e, 0, 1424)
    pass
    return mk(0, 0, 1424, BSM, F2+PAR, "".join(e.o), "חזית מערב", "מבט ממערב — צפון משמאל")

# ---------------------------------------------------------------- SOUTH (viewer faces north, west left): sx = x
def south():
    e = Elev(lambda x: x)
    ground_and_soil(e, 0, 1105, GR)
    e.rect(0, 890, GR, 0, STONE, rx=26)                    # exposed south wall of the basement/clinic
    e.line(0, 890, 0, "#9a8460", 5)
    # far -> near
    e.rect(878, 930, F1, F2, WALL2, rx=26); e.rect(878, 930, F2, F2+PAR, CAP, rx=20)
    e.rect(600, 1105, 0, F1, WALL2, rx=26)
    e.rect(605, 878, F1, F2, WALL2, rx=26); e.rect(605, 878, F2, F2+PAR, CAP, rx=20)
    e.win(659, 777, 0, 210, door=True); e.win(840, 1030, 100, 220)
    e.win(621, 758, F1+90, F1+220)
    e.railing(878, 1105, F1, F1+110)
    e.rect(0, 600, 0, F1, WALL, rx=26); e.rect(0, 605, F1, F2, WALL, rx=26); e.rect(0, 605, F2, F2+PAR, CAP, sw=2, rx=20)
    e.win(89, 279, 100, 220)
    e.win(412, 497, F1+150, F1+240); e.win(515, 575, F1+150, F1+240)
    e.line(0, 1105, F1, "#9a8460", 5)
    levels(e, 0, 1105)
    pass
    return mk(0, 0, 1105, BSM, F2+PAR, "".join(e.o), "חזית דרום", "מבט מדרום — מערב משמאל")

# ---------------------------------------------------------------- EAST (viewer faces west, north on the right): sx = 1424 - y
def east():
    Y = 1424
    e = Elev(lambda y: Y - y)
    ground_and_soil(e, 0, Y, 0)
    e.rect(943, 1324, GR, 0, STONE, rx=26)                 # basement exposed south of the ground-floor volume
    e.o.append(f'<rect x="{Y-1324}" y="0" width="{1324-943}" height="{-GR}" fill="#8c7b66" opacity="0"/>')
    # far -> near
    e.rect(943, 1087, 0, F1, WALL2, rx=26)
    e.rect(951, 1087, F1, F2, WALL2, rx=26); e.rect(951, 1087, F2, F2+PAR, CAP, rx=20)
    e.rect(399, 951, F1, F2, WALL, rx=26); e.rect(399, 951, F2, F2+PAR, CAP, sw=2, rx=20)
    e.rect(0, 399, F1, F2, WALL2, rx=26); e.rect(0, 399, F2, F2+PAR, CAP, rx=20)
    e.rect(0, 943, 0, F1, WALL, rx=26)
    e.win(100, 380, 5, 260, door=True); e.win(527, 807, 5, 260, door=True)
    e.win(143, 285, F1+90, F1+220); e.win(412, 571, F1+5, F1+240, door=True); e.win(692, 825, F1+90, F1+220)
    e.railing(25, 926, F1, F1+110)
    e.line(0, 1087, F1, "#9a8460", 5)
    levels(e, 0, Y)
    pass
    return mk(0, 0, Y, BSM, F2+PAR, "".join(e.o), "חזית מזרח", "מבט ממזרח — צפון מימין")

notes = """<div class="card"><h2>הנחות שעליהן מבוססת ההדמיה (נא לתקן)</h2><ul>
<li><b>גבהים:</b> קומה עליונה וקרקע בגובה 3.30 מ' כל אחת (כולל תקרה), מרתף 2.90 מ', מעקה גג 0.40 מ'. אין לי נתוני גובה בתוכניות.</li>
<li><b>סגנון:</b> ים-תיכוני: טיח חלק בגוון חום בהיר, פינות מעוגלות בנפחים ובמעקות הגג, מסגרות חלונות בגוון חום כהה.</li>
<li><b>מפלס קרקע:</b> הקרקע סביב הבית במערב ובדרום נמוכה ב-1.2 מ' ממפלס קומת הקרקע, כך שהמרתף "חצי חשוף" עם חלונות בגובה הקרקע. במזרח המרתף קבור. אם המרתף כולו תת-קרקעי או שהקרקע שונה, תגידי ואעדכן.</li>
<li><b>חלונות:</b> המיקומים והרוחבים נגזרו מהתוכניות (קנה מידה לפי המידות הכתובות). גובה הסף והמשקוף הם הנחה סטנדרטית (סף 0.9 מ' בחדרים, 1.5 מ' בחדרי רחצה, זיגוג מרצפה עד תקרה בחזית המזרחית של קומת הקרקע).</li>
<li>הקומה העליונה נסוגה ממזרח, והגג של קומת הקרקע משמש כמרפסת עם מעקה זכוכית (לפי התוכנית).</li>
<li>אין חזית צפונית, כי הקיר משותף עם השכן. בחזית הדרומית, חלון חדר השינה של ההורים בוטל, וחלון המקלחון נוסף לפי שינויי התכנון.</li>
<li>דלת כניסה לקליניקה, מדרגות וחומרי גמר לא מוצגים. הצבעים הם להמחשה בלבד.</li></ul></div>"""
html = '<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>חזיתות הבית</title><style>body{font-family:Arial,sans-serif;max-width:1300px;margin:16px auto;padding:0 12px;color:#1b2a3a;line-height:1.6}.card{background:#f4f7fa;border-radius:8px;padding:8px 18px;margin:14px 0}</style></head><body><h1>וילה משפחת לוביץ\' – חזיתות (הדמיה)</h1>' + south() + "<br>" + east() + "<br>" + west() + notes + "</body></html>"
open("/home/user/House-/elevations_v1.html", "w").write(html)
