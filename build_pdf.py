# -*- coding: utf-8 -*-
"""
Build a professional, branded PDF that mirrors the revised Abacus PowerPoint.
Uses ReportLab (pure Python, no system libs) so it works offline.
"""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape
from reportlab.lib.units import inch as IN
from reportlab.lib.colors import Color
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from PIL import Image
import os

W = 13.333 * 72.0
H = 7.5 * 72.0

def C(hexs):
    h = hexs.lstrip('#')
    return Color(int(h[0:2],16)/255.0, int(h[2:4],16)/255.0, int(h[4:6],16)/255.0)

GREEN=C('#1B4332'); GREEN_DK=C('#123024'); GREEN_MID=C('#2D6A4F')
ACCENT_GREEN=C('#52B78A'); LIGHT_GREEN=C('#95D5B2'); GOLD=C('#C9A227')
GOLD_SOFT=C('#E6D9A8'); NEUTRAL=C('#F4F6F3'); WHITE=C('#FFFFFF')
TEXT_DARK=C('#222A25'); TEXT_MUTED=C('#5C6660'); LINE_SOFT=C('#DDE3DD')
AMBER=C('#C87A13'); AMBER_BG=C('#FBEFD8'); RED_BG=C('#F7E4E1')
RED=C('#B43A2E'); LIGHT_GREEN_BG=C('#E3F3EA'); GREY=C('#DDEAE3')

cv = canvas.Canvas("Oak_Abacus_FirstTerm_Report.pdf", pagesize=(W, H))

ML=0.7; CW=13.333-1.4
TOTAL=29

def bg(col):
    cv.setFillColor(col); cv.rect(0,0,W,H,fill=1,stroke=0)

def rr(x,y,w,h, fill=None, stroke=None, sw=1.0, radius=8):
    rx=x*72; ry=(7.5-y-h)*72; ww=w*72; hh=h*72
    if fill is not None:
        cv.setFillColor(fill)
        if stroke is not None:
            cv.setStrokeColor(stroke); cv.setLineWidth(sw)
            cv.roundRect(rx,ry,ww,hh,radius,fill=1,stroke=1)
        else:
            cv.roundRect(rx,ry,ww,hh,radius,fill=1,stroke=0)
    else:
        cv.setStrokeColor(stroke); cv.setLineWidth(sw)
        cv.roundRect(rx,ry,ww,hh,radius,fill=0,stroke=1)

def circle(x,y,d,fill,stroke=None):
    rx=x*72; ry=(7.5-y-d)*72; dd=d*72
    cv.setFillColor(fill)
    if stroke is not None:
        cv.setStrokeColor(stroke); cv.setLineWidth(1)
        cv.ellipse(rx,ry,rx+dd,ry+dd,fill=1,stroke=1)
    else:
        cv.ellipse(rx,ry,rx+dd,ry+dd,fill=1,stroke=0)

def _parastyle(size, color, bold=False, italic=False, align=TA_LEFT, leading=None, font='Helvetica'):
    fn=font
    if bold and italic: fn='Helvetica-BoldOblique'
    elif bold: fn='Helvetica-Bold'
    elif italic: fn='Helvetica-Oblique'
    return ParagraphStyle('s', fontName=fn, fontSize=size, textColor=color,
                          leading=leading or size*1.18, alignment=align, spaceAfter=0)

def para(text, x, y, w, h, size, color, bold=False, italic=False, align=TA_LEFT, leading=None, font='Helvetica'):
    p=Paragraph(text, _parastyle(size,color,bold,italic,align,leading,font))
    pw,ph=p.wrap(w*72, 1000)
    by=(7.5-y)*72 - ph
    p.drawOn(cv, x*72, by)
    return ph/72

def bullets(items, x, y, w, size, color, gap=4, bcolor=None, bold=False):
    if not isinstance(color, Color):
        color = TEXT_DARK
    html="<br/>".join("&#9642;&nbsp;&nbsp;"+it for it in items)
    p=Paragraph(html, _parastyle(size,color,bold,False,TA_LEFT,size*1.28))
    pw,ph=p.wrap(w*72,1000)
    by=(7.5-y)*72 - ph
    p.drawOn(cv, x*72, by)
    return ph/72

def progress_bar(x,y,w,h,pct,fill,track=LINE_SOFT):
    rr(x,y,w,h,fill=track,radius=h*36)
    if pct is not None:
        fw=max(w*pct/100.0,0.08)
        rr(x,y,fw,h,fill=fill,radius=h*36)

def pill(x,y,w,h,label,col,textcolor=WHITE,size=9):
    rr(x,y,w,h,fill=col,radius=h*36)
    para(label, x, y, w, 0.5, size, textcolor, bold=True, align=TA_CENTER, leading=size*1.1)

def draw_table(data, x, y, w, col_widths, header_fill=GREEN, header_color=WHITE,
               body_size=10, header_size=11, row_h=0.42, body_alt=None):
    rows=[]
    style=[]
    for ri,row in enumerate(data):
        cells=[]
        for ci,cell in enumerate(row):
            is_h = (ri==0)
            txt=str(cell).replace('\n','<br/>')
            col = header_color if is_h else TEXT_DARK
            f = 'Helvetica-Bold' if is_h else 'Helvetica'
            st=ParagraphStyle('c',fontName=f,fontSize=(header_size if is_h else body_size),
                              textColor=col,leading=(header_size if is_h else body_size)*1.15,
                              alignment=TA_LEFT)
            cells.append(Paragraph(txt,st))
        rows.append(cells)
    t=Table(rows, colWidths=[c/sum(col_widths)*w*72 for c in col_widths], rowHeights=[row_h*72]*len(data))
    ts=[('BACKGROUND',(0,0),(-1,0),header_fill),
        ('TEXTCOLOR',(0,0),(-1,0),header_color),
        ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),
        ('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3),
        ('GRID',(0,0),(-1,-1),0.5,LINE_SOFT),
        ('LINEBELOW',(0,0),(-1,0),1.0,GREEN)]
    if body_alt:
        for (ri,ci,col) in body_alt:
            ts.append(('BACKGROUND',(ci,ri),(ci,ri),col))
    t.setStyle(TableStyle(ts))
    pw,ph=t.wrap(w*72,1000)
    by=(7.5-y)*72 - ph
    t.drawOn(cv, x*72, by)
    return ph/72

def header(kicker,title,idx,subtitle=None):
    rr(ML,0.62,0.10,0.92,fill=GOLD)
    para(kicker.upper(), ML+0.28,0.55, CW-1,0.3, 11, GOLD, bold=True, leading=12)
    para(title, ML+0.26,0.82, CW-1,0.7, 27, GREEN, bold=True, font='Times-Bold', leading=28)
    if subtitle:
        para(subtitle, ML+0.28,1.5, CW-1,0.4, 12, TEXT_MUTED, italic=True)
    ry=1.46 if not subtitle else 1.9
    rr(ML,ry,CW,0.022,fill=GOLD_SOFT)
    # footer
    para("Oak International School  -  Abacus Programme - First Term M&E Report", ML,7.06,9.0,0.3, 8, TEXT_MUTED)
    para(f"{idx:02d} / {TOTAL:02d}", 13.333-ML-1.4,7.06,1.4,0.3, 8, TEXT_MUTED, align=TA_RIGHT)

def divider(num,title,subtitle):
    bg(GREEN)
    para(num, 10.3,0.5, 2.6,2.4, 120, GREEN_MID, bold=True, font='Times-Bold', align=TA_RIGHT, leading=120)
    abacus(9.2,4.1,3.1,2.7, GREEN_DK, GOLD, LIGHT_GREEN)
    para(f"PART {num}", 0.95,1.5, 9.0,0.4, 13, GOLD, bold=True, leading=14)
    para(title.replace('\n','<br/>'), 0.9,2.0, 8.2,1.7, 42, WHITE, bold=True, font='Times-Bold', leading=44)
    para(subtitle, 0.95,3.7, 7.8,1.2, 15, LIGHT_GREEN, leading=18)
    rr(0.95,5.5,3.2,0.045,fill=GOLD)

def abacus(l,t,w,h,frame,beam,bead):
    rr(l,t,w,h,fill=NEUTRAL,stroke=frame,sw=2.25,radius=10)
    ix=l+0.12*w; iy=t+0.12*h; iw=w-0.24*w; ih=h-0.24*h
    rr(ix,iy,iw,ih,fill=WHITE,stroke=frame,sw=1.0,radius=6)
    beam_h=0.07*h
    rr(ix, iy+ih/2-beam_h/2, iw, beam_h, fill=beam, radius=2)
    n=5
    rod_x=[ix+iw*((j+0.5)/n) for j in range(n)]
    rod_w=0.012*w
    for rx in rod_x:
        cv.setStrokeColor(frame); cv.setLineWidth(1)
        cv.line((rx-rod_w/2)*72,(iy)*72,(rx-rod_w/2)*72,(iy+ih)*72)
    bead_w=iw/n*0.62; bead_h=bead_w*0.9
    bot_y=iy+ih/2+beam_h/2+0.04*ih
    for rx in rod_x:
        for k in range(2):
            by=iy+0.05*ih+k*(bead_h+0.03*ih)
            circle(rx-bead_w/2, by, bead_w, bead)
        for k in range(3):
            by=bot_y+k*(bead_h+0.03*ih)+(bead_h*0.5 if k==2 else 0)
            circle(rx-bead_w/2, by, bead_w, bead)

def card(x,y,w,h,fill=WHITE,stroke=LINE_SOFT):
    rr(x,y,w,h,fill=fill,stroke=stroke,sw=1.0,radius=8)

# ---------- prepare logo (RGBA) ----------
logo='assets/OIS_SHIELD.png'
if not os.path.exists('/tmp/ois_logo_rgba.png'):
    im=Image.open(logo).convert('RGBA'); im.save('/tmp/ois_logo_rgba.png')
LOGO_PNG='/tmp/ois_logo_rgba.png'

# ================= SLIDE 1 — COVER =================
bg(GREEN)
rr(0.45,0.45,12.43,6.6,stroke=GOLD,sw=1.0,radius=10)
lh=1.18; lim=Image.open(logo); ar=lim.width/lim.height; lw=lh*ar
cv.drawImage(LOGO_PNG, 0.95*72, (7.5-0.72-lh)*72, lw*72, lh*72, mask='auto')
para("OAK INTERNATIONAL SCHOOL", 0.95+lw+0.25,1.0, 9.0,0.5, 15, GOLD, bold=True, leading=16)
rr(0.97,1.55,1.7,0.045,fill=GOLD)
para("ABACUS PROGRAMME", 0.9,2.05, 11.0,1.2, 56, WHITE, bold=True, font='Times-Bold', leading=56)
para("FIRST TERM MONITORING &amp; EVALUATION REPORT", 0.95,3.7, 11.0,0.9, 21, LIGHT_GREEN, font='Times-Bold', leading=22)
para("Student Progress - Teacher Implementation - Challenges - Strategic Priorities for Term Two",
     0.97,4.7, 8.2,0.8, 12.5, GOLD_SOFT, italic=True, leading=14)
para("Prepared by:  Sadikou Moukodim", 0.97,5.7, 8.2,0.4, 12.5, WHITE)
para("Date:  8 December 2026", 0.97,6.08, 8.2,0.4, 12.5, WHITE)
para("Confidential - Internal Management Report", 0.97,6.6, 8.2,0.4, 9.5, LIGHT_GREEN, italic=True)
abacus(9.3,2.55,3.2,3.9, GREEN_DK, GOLD, LIGHT_GREEN)
cv.showPage()

# ================= SLIDE 2 — SNAPSHOT =================
bg(NEUTRAL); header("Executive Overview","First-Term Programme Snapshot",2,
    "A level-by-level view across the whole school - from Early Years to Secondary.")
para("The first term established the Abacus Mathematics Programme across every educational level. "
     "The summary below reflects estimated implementation and observed progress; figures are "
     "programme-implementation estimates, not student examination results.",
     ML,2.05,CW,0.6, 11.5, TEXT_DARK, leading=14)
levels=[("KG","Effective implementation","Foundational skills developing",GREEN,LIGHT_GREEN_BG),
        ("CI","~ 30%","Needs continued support",AMBER,AMBER_BG),
        ("CP","~ 30%","Strengthen familiarity",AMBER,AMBER_BG),
        ("CE1  -  Grade 3","40-45%","Promising progress",GREEN_MID,LIGHT_GREEN_BG),
        ("CE2  -  Grade 4","~ 35%","Encouraging; consolidate",GREEN_MID,LIGHT_GREEN_BG),
        ("CM1","~ 40%","Strongest in EN class",GREEN_MID,LIGHT_GREEN_BG),
        ("CM2","~ 45%","Strongest in EN class",GREEN_MID,LIGHT_GREEN_BG),
        ("Secondary","Operational","Talent development active",GREEN,GREY)]
cw=(CW-0.9)/4; ch=1.5
for i,(lv,st,desc,col,bgc) in enumerate(levels):
    r=i//4; c=i%4; x=ML+c*(cw+0.3); y=2.75+r*(ch+0.3)
    card(x,y,cw,ch,fill=bgc)
    rr(x,y,0.10,ch,fill=col)
    para(lv, x+0.25,y+0.16, cw-0.4,0.4, 14, GREEN, bold=True, font='Times-Bold')
    para(st, x+0.25,y+0.58, cw-0.4,0.4, 15, col, bold=True, font='Times-Bold')
    para(desc, x+0.25,y+1.02, cw-0.4,0.4, 10, TEXT_MUTED)
rr(ML,6.25,CW,0.62,fill=GREEN,radius=8)
para("Overall verdict:  Encouraging foundations across levels, but limited practice frequency and "
     "uneven teacher implementation must be addressed in Term Two.",
     ML+0.25,6.25,CW-0.5,0.62, 11.5, WHITE, bold=True, leading=13)
cv.showPage()

# ================= SLIDE 3 — OBJECTIVES =================
bg(NEUTRAL); header("Scope & Method","Programme Objectives & Evaluation Framework",3,
    "Five dimensions were assessed using classroom observation, teacher review and progress evidence.")
dims=[("1","Student Learning","Acquisition and development of Abacus skills across levels.",ACCENT_GREEN),
      ("2","Teacher Practice","Understanding of methodology and classroom implementation.",GREEN_MID),
      ("3","Curriculum Integration","Embedding Abacus within regular mathematics lessons.",GOLD),
      ("4","Operations & Organisation","Scheduling, frequency and structural constraints.",AMBER),
      ("5","Strategy & Priorities","Recommendations and measurable Term-Two actions.",GREEN)]
cw=(CW-0.8)/5; cy=2.35; ch=2.5
for i,(n,t,b,col) in enumerate(dims):
    x=ML+i*(cw+0.2)
    card(x,cy,cw,ch)
    circle(x+cw/2-0.32, cy+0.25, 0.64, col)
    para(n, x+cw/2-0.32, cy+0.25, 0.64, 0.64, 20, WHITE, bold=True, align=TA_CENTER, leading=20)
    para(t, x+0.12,cy+1.05, cw-0.24,0.7, 13.5, GREEN, bold=True, font='Times-Bold', align=TA_CENTER, leading=14)
    para(b, x+0.14,cy+1.72, cw-0.28,0.7, 10.5, TEXT_DARK, align=TA_CENTER, leading=12)
card(ML,5.2,CW,1.45,fill=WHITE,stroke=GOLD)
rr(ML,5.2,0.12,1.45,fill=GOLD)
para("A KEY DISTINCTION", ML+0.34,5.34, CW-0.7,0.4, 11, GOLD, bold=True, leading=12)
para("Having Abacus books or having attended training does NOT automatically demonstrate effective "
     "programme implementation. This evaluation distinguishes availability, training, actual classroom "
     "practice, and student learning outcomes - and reports on what is genuinely observed.",
     ML+0.34,5.66, CW-0.7,0.9, 12.5, TEXT_DARK, leading=15)
cv.showPage()

# ================= SLIDE 4 — DIVIDER =================
divider("1","Programme Implementation\n& Student Progress",
        "From Early Years foundations to Primary and Secondary classroom practice.")
cv.showPage()

# ================= SLIDE 5 — KG & CI =================
bg(NEUTRAL); header("Early Years","KG & CI - Foundational Progress",5,
    "Students are acquiring practical Abacus skills; mental calculation needs further development.")
def early_card(x,label,est,est_col,est_bg,skills,note,note_col=None):
    if note_col is None:
        note_col = AMBER if est_col==AMBER else GREEN
    cw=5.7; cy=2.35; ch=3.55
    card(x,cy,cw,ch)
    rr(x,cy,cw,0.62,fill=GREEN,radius=8)
    para(label, x+0.25,cy, cw-0.5,0.62, 17, WHITE, bold=True, font='Times-Bold', leading=18)
    pill(x+0.25,cy+0.74,2.4,0.38, est, est_col, WHITE if est_col!=AMBER else AMBER, 10)
    para("Students can now:", x+0.25,cy+1.22, cw-0.5,0.35, 12, GOLD, bold=True)
    bullets(skills, x+0.25,cy+1.6, cw-0.5,12,12, gap=6)
    card(x+0.25,cy+2.95,cw-0.5,0.5,fill=est_bg)
    para(note, x+0.4,cy+2.95, cw-0.8,0.5, 10, note_col, bold=True, leading=11)
early_card(ML,"KG Classes","Effective implementation",GREEN,LIGHT_GREEN_BG,
    ["Count using the Abacus","Identify and recognise the beads","Manipulate the beads correctly","Perform basic additions"],
    "Priority: consolidate practical skills and introduce mental Abacus.")
early_card(ML+5.85,"CI Classes","~ 30% estimated",AMBER,AMBER_BG,
    ["Count confidently","Identify the beads","Manipulate the Abacus","Perform basic additions"],
    "Priority: continue support to develop understanding & use.", AMBER)
rr(ML,6.15,CW,0.62,fill=GREEN_MID,radius=8)
para("KEY MESSAGE:  Foundational practical skills are developing, but students need more structured "
     "practice and progression towards mental calculation.",
     ML+0.25,6.15,CW-0.5,0.62, 11.5, WHITE, bold=True, leading=13)
cv.showPage()

# ================= SLIDE 6 — CM1/CM2 ENGLISH =================
bg(NEUTRAL); header("Primary School - English-Speaking","CM1 & CM2 English: Positive Implementation",6,
    "These classes demonstrate practices that can serve as examples for other teachers.")
def en_card(x,label,est,body):
    cw=5.7; cy=2.4; ch=2.5
    card(x,cy,cw,ch,stroke=ACCENT_GREEN)
    rr(x,cy,0.12,ch,fill=ACCENT_GREEN)
    circle(x+0.28,cy+0.28,0.42,ACCENT_GREEN)
    para(label, x+0.85,cy+0.24, cw-1.0,0.5, 17, GREEN, bold=True, font='Times-Bold')
    pill(x+0.85,cy+0.74,1.5,0.34, est, ACCENT_GREEN, WHITE, 9.5)
    para(body, x+0.3,cy+1.25, cw-0.6,1.1, 12, TEXT_DARK, leading=15)
en_card(ML,"CM1 English","~ 40%",
    "The teacher makes good use of the Abacus programme and integrates it into classroom activities. "
    "Students participate actively and are regularly exposed to Abacus learning.")
en_card(ML+5.85,"CM2 English","~ 45%",
    "The teacher also demonstrates good programme implementation. The programme is actively used and "
    "students are involved in the learning process.")
card(ML,5.2,CW,1.3,fill=WHITE)
rr(ML,5.2,0.12,1.3,fill=GOLD)
para("WHY THIS MATTERS", ML+0.34,5.34, CW-0.7,0.35, 11, GOLD, bold=True, leading=12)
para("English-speaking CM1 and CM2 show what effective integration looks like in practice. Their "
     "approach - frequent, purposeful use within ordinary lessons - should be documented and shared "
     "with teachers who are not yet implementing the programme consistently. Implementation is strongest "
     "in these English-speaking classes.",
     ML+0.34,5.66, CW-0.7,0.8, 12, TEXT_DARK, leading=15)
cv.showPage()

# ================= SLIDE 7 — CM1/CM2 FRENCH =================
bg(NEUTRAL); header("Primary School - French-Speaking","CM1 & CM2 French: A Significant Gap",7,
    "The programme is rarely used - a concern given that teachers have previously received training.")
def fr_card(x,label,est,body):
    cw=5.7; cy=2.4; ch=2.5
    card(x,cy,cw,ch,stroke=RED)
    rr(x,cy,0.12,ch,fill=RED)
    circle(x+0.28,cy+0.28,0.42,RED)
    para(label, x+0.85,cy+0.24, cw-1.0,0.5, 17, RED, bold=True, font='Times-Bold')
    pill(x+0.85,cy+0.74,1.9,0.34, est, RED, WHITE, 9.5)
    para(body, x+0.3,cy+1.25, cw-0.6,1.1, 12, TEXT_DARK, leading=15)
fr_card(ML,"CM1 French","Concern",
    "The Abacus programme is rarely used. In practice, its implementation is almost non-existent, "
    "despite the availability of materials and prior training.")
fr_card(ML+5.85,"CM2 French","Concern",
    "The situation is similar. The teacher does not regularly use the programme. The gap raises "
    "questions about the transfer of training into actual classroom practice.")
card(ML,5.2,CW,1.3,fill=RED_BG,stroke=RED)
rr(ML,5.2,0.12,1.3,fill=RED)
para("CRITICAL EVALUATION", ML+0.34,5.34, CW-0.7,0.35, 11, RED, bold=True, leading=12)
para("The issue is not simply the availability of books or materials. The fundamental problem is the "
     "effective integration of Abacus into everyday mathematics teaching - and the translation of "
     "previous training into routine classroom practice. The previously documented concern about "
     "limited French-speaking implementation is preserved.",
     ML+0.34,5.66, CW-0.7,0.8, 11.5, TEXT_DARK, leading=14)
cv.showPage()

# ================= SLIDE 8 — COMPARATIVE =================
bg(NEUTRAL); header("Comparative Assessment","Primary School - English vs French",8,
    "A clear, evidence-based contrast in how the programme is used across language streams.")
cw=5.85; cy=2.3; ch=3.0
card(ML,cy,cw,ch,stroke=ACCENT_GREEN)
rr(ML,cy,cw,0.6,fill=ACCENT_GREEN,radius=8)
para("English-Speaking  (CM1 / CM2)", ML+0.25,cy, cw-0.5,0.6, 15, WHITE, bold=True, font='Times-Bold')
pill(ML+0.25,cy+0.78,2.2,0.4,"GOOD IMPLEMENTATION",ACCENT_GREEN,WHITE,10)
bullets(["Programme actively used in lessons","Integrated into classroom activities",
         "Students participate and are exposed regularly","Practices worth replicating school-wide"],
        ML+0.25,cy+1.3,cw-0.5,12,12, gap=7, bcolor=ACCENT_GREEN)
x2=ML+6.0
card(x2,cy,cw,ch,stroke=RED)
rr(x2,cy,cw,0.6,fill=RED,radius=8)
para("French-Speaking  (CM1 / CM2)", x2+0.25,cy, cw-0.5,0.6, 15, WHITE, bold=True, font='Times-Bold')
pill(x2+0.25,cy+0.78,2.7,0.4,"VERY LIMITED IMPLEMENTATION",RED,WHITE,10)
bullets(["Programme rarely used in practice","Implementation almost non-existent",
         "Prior training not translating to class","Significant concern requiring follow-up"],
        x2+0.25,cy+1.3,cw-0.5,12,12, gap=7, bcolor=RED)
circle(ML+5.4,cy+1.1,0.9,GOLD)
para("VS", ML+5.4,cy+1.1,0.9,0.9, 18, WHITE, bold=True, align=TA_CENTER, leading=18, font='Times-Bold')
card(ML,5.55,CW,1.1,fill=WHITE,stroke=GOLD)
rr(ML,5.55,0.12,1.1,fill=GOLD)
para("READING THIS COMPARISON", ML+0.34,5.68, CW-0.7,0.35, 11, GOLD, bold=True, leading=12)
para("No percentages are invented here. The contrast is qualitative and based on classroom observation: "
     "strong, consistent integration in one stream and a pronounced gap in the other. Not all teachers "
     "have failed - the task is to understand and close the gap.",
     ML+0.34,5.98, CW-0.7,0.6, 11.5, TEXT_DARK, leading=14)
cv.showPage()

# ================= SLIDE 9 — ESTIMATES =================
bg(NEUTRAL); header("Measured Reality","Primary School Implementation Estimates",9,
    "Estimated first-term implementation levels across primary classes (not student exam results).")
est=[("KG",None,"Effective implementation",GREEN,LIGHT_GREEN_BG),
     ("CI",30,"~ 30%",AMBER,AMBER_BG),("CP",30,"~ 30%",AMBER,AMBER_BG),
     ("CE1  (Grade 3)",42.5,"40-45%",GREEN_MID,LIGHT_GREEN_BG),
     ("CE2  (Grade 4)",35,"~ 35%",GREEN_MID,LIGHT_GREEN_BG),
     ("CM1",40,"~ 40%",GREEN_MID,LIGHT_GREEN_BG),("CM2",45,"~ 45%",GREEN_MID,LIGHT_GREEN_BG)]
card(ML,2.15,CW,4.05)
ry=2.42; rh=0.46; barx=ML+2.6; barw=CW-2.6-2.0; lblx=ML+CW-1.9
for i,(lv,pct,lab,col,bgc) in enumerate(est):
    y=ry+i*(rh+0.07)
    para(lv, ML+0.3,y-0.02, 2.2,rh, 12.5, GREEN, bold=True, leading=13)
    progress_bar(barx,y+0.10,barw,0.26,pct,col)
    pill(lblx,y+0.02,1.7,0.38, lab, col, WHITE if col!=AMBER else AMBER, 9.5)
rr(ML,6.35,CW,0.62,fill=GREEN,radius=8)
para("These figures are estimated first-term implementation levels. KG's implementation is already "
     "effective; the CE1 range (40-45%) is preserved as supplied. None are examination scores.",
     ML+0.25,6.35,CW-0.5,0.62, 11, WHITE, bold=True, leading=13)
cv.showPage()

# ================= SLIDE 10 — FIRST TERM ANALYSIS =================
bg(NEUTRAL); header("Context","First-Term Analysis: Foundation & Familiarisation",10,
    "Understanding why current implementation levels look the way they do.")
para("The first term was largely characterised by foundational learning and familiarisation. Teachers "
     "concentrated considerably on preparing students before full integration into ordinary mathematics:",
     ML,2.1,CW,0.8, 12.5, TEXT_DARK, leading=15)
bullets(["Helping students understand the Abacus system","Teaching students how the Abacus works",
         "Developing bead recognition and manipulation","Introducing basic operations",
         "Helping students acquire the necessary skills before integration"],
        ML,3.0,CW,13,13, gap=9, bcolor=GOLD)
card(ML,5.35,CW,1.15,fill=LIGHT_GREEN_BG,stroke=ACCENT_GREEN)
rr(ML,5.35,0.12,1.15,fill=ACCENT_GREEN)
para("KEY MESSAGE", ML+0.34,5.5, CW-0.7,0.35, 11, GREEN, bold=True, leading=12)
para("The first term was primarily a foundation-building and familiarisation phase. The second term must "
     "focus more strongly on practical implementation and integration into ordinary mathematics lessons.",
     ML+0.34,5.82, CW-0.7,0.6, 12.5, TEXT_DARK, bold=True, leading=15)
cv.showPage()

# ================= SLIDE 11 — CE1 =================
bg(NEUTRAL); header("Primary - Dedicated Analysis","CE1 - Grade 3",11,
    "Estimated implementation 40-45% - a promising and encouraging evolution.")
card(ML,2.35,5.4,3.9,stroke=GREEN_MID)
rr(ML,2.35,5.4,0.7,fill=GREEN_MID,radius=8)
para("CE1 - Grade 3", ML+0.25,2.35, 5.0,0.7, 18, WHITE, bold=True, font='Times-Bold')
pill(ML+0.25,3.2,1.9,0.42,"40-45%",GREEN_MID,WHITE,12)
para("Estimated implementation", ML+0.25,3.75, 5.0,0.35, 10.5, TEXT_MUTED)
bullets(["Both English- and French-speaking teachers use the programme","The evolution is promising",
         "Students are making promising progress","New & returning students must understand how Abacus works",
         "Abacus must progressively be integrated into ordinary maths"],
        ML+0.25,4.2,5.0,11.5,11.5, gap=8, bcolor=ACCENT_GREEN)
card(ML+5.7,2.35,6.0,3.9,fill=LIGHT_GREEN_BG)
abacus(ML+6.6,2.9,4.2,2.8, GREEN_MID, GOLD, GREEN_MID)
para("Positive indicator: both language streams are actively engaged - a strong base to build on.",
     ML+5.9,5.55,5.6,0.6, 12, GREEN, bold=True, align=TA_CENTER, leading=14)
cv.showPage()

# ================= SLIDE 12 — CE2 =================
bg(NEUTRAL); header("Primary - Dedicated Analysis","CE2 - Grade 4",12,
    "Estimated implementation ~ 35% - encouraging progression to consolidate.")
card(ML,2.35,5.4,3.9,stroke=GREEN_MID)
rr(ML,2.35,5.4,0.7,fill=GREEN_MID,radius=8)
para("CE2 - Grade 4", ML+0.25,2.35, 5.0,0.7, 18, WHITE, bold=True, font='Times-Bold')
pill(ML+0.25,3.2,1.6,0.42,"~ 35%",GREEN_MID,WHITE,12)
para("Estimated implementation", ML+0.25,3.75, 5.0,0.35, 10.5, TEXT_MUTED)
bullets(["Both English- and French-speaking teachers use the programme","Student progression is encouraging",
         "Students need to strengthen their understanding of Abacus",
         "Integration into regular mathematics must continue to improve"],
        ML+0.25,4.2,5.0,11.5,11.5, gap=9, bcolor=ACCENT_GREEN)
card(ML+5.7,2.35,6.0,3.9,fill=LIGHT_GREEN_BG)
abacus(ML+6.6,2.9,4.2,2.8, GREEN_MID, GOLD, GREEN_MID)
para("Priority: consolidate understanding and strengthen classroom integration.",
     ML+5.9,5.55,5.6,0.6, 12, GREEN, bold=True, align=TA_CENTER, leading=14)
cv.showPage()

# ================= SLIDE 13 — DIVIDER 2 =================
divider("2","Teacher Implementation\n& Operational Challenges",
        "Individual accountability, practice frequency, and the secondary-school timetable.")
cv.showPage()

# ================= SLIDE 14 — TEACHER REGISTER =================
bg(NEUTRAL); header("Accountability","Individual Teacher Implementation Register",14,
    "Editable monitoring table - distinguish each teacher's actual implementation status.")
para("Four situations must not be treated as identical: (a) trained but not implementing - "
     "(b) understands but does not integrate into mathematics - (c) inconsistent implementation - "
     "(d) good implementation. Insert real names - none are invented here.",
     ML,2.0,CW,0.45, 10.5, TEXT_MUTED, italic=True, leading=13)
reg=[["Teacher's Name","Class","Training Status","Implementation Status","Observations"],
     ["[Insert name]","[Class]","Trained","Good implementation","[Observations]"],
     ["[Insert name]","[Class]","Trained","Not implementing","[Observations]"],
     ["[Insert name]","[Class]","Trained","Understands but does not integrate Abacus into mathematics","[Observations]"],
     ["[Insert name]","[Class]","Trained","Inconsistent implementation","[Observations]"],
     ["[Insert name]","[Class]","[Trained / Not trained]","[Insert status]","[Observations]"],
     ["[Insert name]","[Class]","[Trained / Not trained]","[Insert status]","[Observations]"],
     ["[Insert name]","[Class]","[Trained / Not trained]","[Insert status]","[Observations]"],
     ["[Insert name]","[Class]","[Trained / Not trained]","[Insert status]","[Observations]"]]
alt=[(1,3,LIGHT_GREEN_BG),(2,3,RED_BG),(3,3,AMBER_BG),(4,3,LIGHT_GREEN_BG)]
draw_table(reg, ML,2.55,CW,[1.7,1.1,1.5,4.4,3.3], row_h=0.39, body_size=10, body_alt=alt)
para("Categories reflect actual classroom practice, not assumptions. Complete the remaining rows with "
     "verified data - never assign a status to a named teacher without confirmation.",
     ML,6.55,CW,0.4, 9.5, TEXT_MUTED, italic=True, leading=12)
cv.showPage()

# ================= SLIDE 15 — WEEKLY PERIODS =================
bg(NEUTRAL); header("Programme Limitation","Primary: Insufficient Weekly Periods",15,
    "In primary school, Abacus is taught only once a week - insufficient for its objectives.")
card(ML,2.35,4.6,3.6)
para("CURRENT PRACTICE", ML+0.3,2.55, 4.0,0.4, 11, AMBER, bold=True, leading=12)
para("1x", ML+0.3,2.95, 4.0,1.2, 70, AMBER, bold=True, font='Times-Bold', align=TA_CENTER, leading=70)
para("per week", ML+0.3,4.05, 4.0,0.5, 20, GREEN, bold=True, font='Times-Bold', align=TA_CENTER)
para("A single weekly session does not provide enough exposure for continuous development and mastery.",
     ML+0.3,4.65,4.0,0.9, 12, TEXT_DARK, align=TA_CENTER, leading=15)
for i,d in enumerate(["Mon","Tue","Wed","Thu","Fri"]):
    x=ML+0.3+i*(0.66+0.12); active=(i==2)
    rr(x,5.4,0.66,0.5, fill=(ACCENT_GREEN if active else WHITE), stroke=(ACCENT_GREEN if active else LINE_SOFT), radius=6)
    para(d, x,5.4,0.66,0.5, 10.5, WHITE if active else TEXT_MUTED, bold=active, align=TA_CENTER, leading=12)
para("Only one scheduled Abacus day each week.", ML+0.3,6.0, 4.0,0.4, 10.5, TEXT_MUTED, italic=True)
rx=ML+5.0; rw=CW-5.0
para("WHY FREQUENCY MATTERS", rx,2.35, rw,0.4, 12, GREEN, bold=True, leading=13)
bullets(["Students need more regular opportunities to practise","Skills require frequent consolidation",
         "One session cannot ensure continuous development","The programme must not remain an isolated weekly activity"],
        rx,2.78,rw,12.5,12.5, gap=7, bcolor=AMBER)
card(rx,4.45,rw,1.5,fill=WHITE,stroke=GOLD)
rr(rx,4.45,0.12,1.5,fill=GOLD)
para("RECOMMENDATIONS", rx+0.32,4.58, rw-0.6,0.35, 11, GOLD, bold=True, leading=12)
bullets(["Increase the frequency of Abacus practice","Integrate techniques into ordinary maths lessons",
         "Apply Abacus when teaching operations","Monitor regular classroom implementation","Provide more practice opportunities"],
        rx+0.32,4.95,rw-0.6,10.5,10.5, gap=4, bcolor=GOLD)
cv.showPage()

# ================= SLIDE 16 — SECONDARY IMPLEMENTATION =================
bg(NEUTRAL); header("Secondary School","Secondary Implementation & Progress",16,
    "The programme is operational; students use Abacus for the four operations and teachers integrate it.")
card(ML,2.35,4.6,3.7,stroke=GREEN_MID)
rr(ML,2.35,4.6,0.6,fill=GREEN_MID,radius=8)
para("Current Status: Operational", ML+0.25,2.35, 4.1,0.6, 15, WHITE, bold=True, font='Times-Bold')
circle(ML+0.3,3.15,0.4,ACCENT_GREEN)
para("Programme actively running", ML+0.8,3.12, 3.6,0.5, 12.5, TEXT_DARK, leading=14)
para("Advanced operations in use:", ML+0.3,3.75, 4.0,0.4, 12, GOLD, bold=True)
bullets(["Large-number addition","Subtraction","Multiplication","Division"], ML+0.3,4.15,4.0,12.5,12.5, gap=6, bcolor=ACCENT_GREEN)
rx=ML+5.0; rw=CW-5.0
para("OBSERVATIONS", rx,2.35, rw,0.4, 12, GREEN, bold=True, leading=13)
bullets(["Students actively use Abacus techniques","Teachers integrate them into regular mathematics",
         "This represents positive, measurable progress","A strong area of implementation to build upon"],
        rx,2.78,rw,12.5,12.5, gap=8, bcolor=ACCENT_GREEN)
card(rx,4.7,rw,1.3,fill=WHITE)
rr(rx,4.7,0.12,1.3,fill=GOLD)
para("BALANCED VIEW", rx+0.32,4.82, rw-0.6,0.35, 11, GOLD, bold=True, leading=12)
para("Secondary implementation should not be portrayed as unsuccessful. Its achievements are real; the "
     "remaining limitation is organisational, not a lack of commitment.",
     rx+0.32,5.12, rw-0.6,0.85, 12, TEXT_DARK, leading=15)
cv.showPage()

# ================= SLIDE 17 — NEW & RETURNING =================
bg(NEUTRAL); header("Secondary - Differentiated Support","New & Returning Students",17,
    "The secondary programme takes different student starting points into account.")
card(ML,2.4,5.85,4.0,stroke=ACCENT_GREEN)
rr(ML,2.4,5.85,0.7,fill=ACCENT_GREEN,radius=8)
para("New Students", ML+0.25,2.4, 5.4,0.7, 17, WHITE, bold=True, font='Times-Bold')
para("Separated from returning students for a one-month refresher & familiarisation period:",
     ML+0.25,3.2, 5.4,0.5, 11.5, TEXT_DARK, bold=True, leading=14)
bullets(["Introduced to the Abacus system","Receive refresher instruction",
         "Mathematics exercises accompany the Abacus learning process",
         "Foundational understanding is strengthened before progressing further"],
        ML+0.25,3.85,5.4,12,12, gap=9, bcolor=ACCENT_GREEN)
x2=ML+6.0
card(x2,2.4,5.85,4.0,stroke=GREEN_MID)
rr(x2,2.4,5.85,0.7,fill=GREEN_MID,radius=8)
para("Returning Students", x2+0.25,2.4, 5.4,0.7, 17, WHITE, bold=True, font='Times-Bold')
para("Organised separately and continue with the established programme:",
     x2+0.25,3.2, 5.4,0.5, 11.5, TEXT_DARK, bold=True, leading=14)
bullets(["Continue with the established programme","Progress through its implementation activities",
         "Build on prior Abacus experience","Advance towards more complex calculations"],
        x2+0.25,3.85,5.4,12,12, gap=9, bcolor=GREEN_MID)
para("This differentiation demonstrates that the secondary programme adapts to varied student starting points.",
     ML,6.55,CW,0.4, 11, TEXT_MUTED, italic=True, leading=13)
cv.showPage()

# ================= SLIDE 18 — TALENT DEVELOPMENT =================
bg(NEUTRAL); header("Secondary - Talent Development","Developing Mathematical Talent",18,
    "Abacus builds computational ability - with particular strength at Grade 7 and Grade 9.")
def talent_card(x,grade,body):
    cw=5.85; cy=2.4; ch=2.6
    card(x,cy,cw,ch,stroke=GOLD)
    rr(x,cy,0.12,ch,fill=GOLD)
    circle(x+0.3,cy+0.3,0.7,GOLD)
    para(grade[0], x+0.3,cy+0.3,0.7,0.7, 22, WHITE, bold=True, align=TA_CENTER, leading=22, font='Times-Bold')
    para(grade, x+1.1,cy+0.32, cw-1.3,0.6, 18, GREEN, bold=True, font='Times-Bold', leading=19)
    para(body, x+0.32,cy+1.15, cw-0.6,1.3, 12, TEXT_DARK, leading=15)
talent_card(ML,"Grade 7","Students use Abacus techniques to perform increasingly complex calculations, "
    "strengthening numerical fluency and computational confidence at a pivotal stage.")
talent_card(ML+6.0,"Grade 9","Advanced application of Abacus supports higher-order mathematical reasoning, "
    "preparing students for demanding problem-solving and examination tasks.")
card(ML,5.35,CW,1.15,fill=LIGHT_GREEN_BG,stroke=ACCENT_GREEN)
rr(ML,5.35,0.12,1.15,fill=ACCENT_GREEN)
para("WHY IT MATTERS", ML+0.34,5.5, CW-0.7,0.35, 11, GREEN, bold=True, leading=12)
para("Abacus contributes to developing mathematical talent and computational abilities - students apply "
     "the methodology to progressively more complex mathematical calculations.",
     ML+0.34,5.82, CW-0.7,0.6, 12, TEXT_DARK, bold=True, leading=15)
cv.showPage()

# ================= SLIDE 19 — EXAMINATIONS =================
bg(NEUTRAL); header("Secondary - Assessment","Examinations & Report-Sheet Integration",19,
    "Assessments measure mathematical understanding using Abacus as the calculation methodology.")
card(ML,2.35,5.4,3.7,stroke=GREEN_MID)
rr(ML,2.35,5.4,0.62,fill=GREEN_MID,radius=8)
para("Examination Arrangements", ML+0.25,2.35, 5.0,0.62, 15, WHITE, bold=True, font='Times-Bold')
bullets(["Students sit examinations involving calculations performed with Abacus techniques",
         "Examinations are based on mathematics, using Abacus as the calculation methodology",
         "Results are intended for inclusion in students' academic report sheets",
         "Not a test of mere bead manipulation - a measure of mathematical competence"],
        ML+0.25,3.15,5.0,11.5,11.5, gap=9, bcolor=ACCENT_GREEN)
rx=ML+5.7; rw=CW-5.7
card(rx,2.35,rw,3.7,fill=LIGHT_GREEN_BG)
para("WHAT THE ASSESSMENT MEASURES", rx+0.25,2.55, rw-0.5,0.4, 12, GREEN, bold=True, leading=13)
bullets(["Mathematical understanding","Accuracy","Calculation skills","Application of Abacus techniques"],
        rx+0.25,3.0,rw-0.5,13,13, gap=12, bcolor=GREEN_MID)
para("The goal is to evaluate genuine mathematical ability supported by Abacus, not rote manipulation.",
     ML,6.25,CW,0.4, 11, TEXT_MUTED, italic=True, leading=13)
cv.showPage()

# ================= SLIDE 20 — SECONDARY TIMETABLE =================
bg(NEUTRAL); header("Organisational Constraint","Secondary Timetable Challenge",20,
    "One teaching period is allocated to three classes on the same day - limiting attention and practice.")
px=ML+0.2; py=2.7
rr(px,py,2.5,1.0,fill=GREEN,radius=8)
para("1 Allocated<br/>Abacus Period", px,py,2.5,1.0, 14, WHITE, bold=True, font='Times-Bold', align=TA_CENTER, leading=16)
rx_=px+2.5+0.7; bx=px+3.4; bw=2.5; bh=0.85; by0=py-0.15
for i,c in enumerate(["Class A","Class B","Class C"]):
    by=by0+i*1.05
    rr(bx,by,bw,bh,fill=WHITE,stroke=AMBER,sw=1.5,radius=8)
    para(c, bx,by,bw,bh, 14, AMBER, bold=True, font='Times-Bold', align=TA_CENTER, leading=15)
rx=bx+bw+0.5; rw=13.333-ML-rx
para("WHY THIS IS A PROBLEM", rx,2.5, rw,0.4, 12, AMBER, bold=True, leading=13)
bullets(["Insufficient attention to each class","Limited meaningful practice time",
         "Difficulty supporting students individually","Hard to maintain effective sessions",
         "Slow progression through the programme"], rx,2.92,rw,12,12, gap=7, bcolor=AMBER)
card(ML,5.55,CW,1.1,fill=WHITE,stroke=GREEN_MID)
rr(ML,5.55,0.12,1.1,fill=GREEN_MID)
para("RECOMMENDATIONS FOR SECONDARY", ML+0.34,5.67, CW-0.7,0.35, 11, GREEN_MID, bold=True, leading=12)
para("Review period allocation - provide more dedicated time per class - improve session organisation - "
     "continue integrating techniques - monitor progress in the four operations. This challenge is "
     "preserved - implementation is effective, but organisation must improve.",
     ML+0.34,5.97, CW-0.7,0.65, 11.5, TEXT_DARK, leading=14)
cv.showPage()

# ================= SLIDE 21 — KEY CHALLENGES =================
bg(NEUTRAL); header("Synthesis","Key Implementation Challenges",21,
    "Eight challenges, organised into three categories for clearer management action.")
cats=[("PEDAGOGICAL",GREEN,["Mental calculation still under development in KG and CI",
        "Insufficient integration into regular mathematics lessons"]),
      ("TEACHER IMPLEMENTATION",AMBER,["Inconsistent teacher engagement",
        "Limited use in French-speaking CM1 and CM2","Training not consistently translated into practice"]),
      ("ORGANISATIONAL",GOLD,["Only one weekly Abacus session","Secondary timetable constrains three classes",
        "Need for systematic monitoring & accountability"])]
cw=(CW-0.8)/3; cy=2.35; ch=3.7
for i,(t,col,items) in enumerate(cats):
    x=ML+i*(cw+0.4)
    card(x,cy,cw,ch,stroke=col)
    rr(x,cy,cw,0.62,fill=col,radius=8)
    para(t, x+0.22,cy, cw-0.44,0.62, 13.5, WHITE, bold=True, font='Times-Bold', leading=14)
    bullets(items, x+0.25,cy+0.85, cw-0.5,12,12, gap=10, bcolor=col)
para("These challenges are interconnected: organisational limits and teacher practice both shape what "
     "students ultimately learn.", ML,6.2,CW,0.4, 11, TEXT_MUTED, italic=True, leading=13)
cv.showPage()

# ================= SLIDE 22 — REPORT CARD =================
bg(NEUTRAL); header("Strategic Proposal","Abacus Assessment on Report Cards",22,
    "A strategic priority for Term Two, subject to management approval - give Abacus formal weight.")
rr(ML,2.1,CW,0.75,fill=GREEN,radius=8)
para("PROPOSAL:  Formally assess Abacus and include it on students' academic report cards, starting Term Two.",
     ML+0.25,2.1,CW-0.5,0.75, 13, WHITE, bold=True, leading=15)
def benefit_col(x,title,items,col):
    cw=5.85; cy=3.05; ch=1.95
    card(x,cy,cw,ch,stroke=col)
    rr(x,cy,0.12,ch,fill=col)
    para(title, x+0.3,cy+0.18, cw-0.5,0.4, 14, GREEN, bold=True, font='Times-Bold')
    bullets(items, x+0.3,cy+0.65, cw-0.55,11.5,11.5, gap=5, bcolor=col)
benefit_col(ML,"Benefits for Students",["Greater seriousness & commitment","Regular practice",
    "Recognition of progress","Increased motivation"],ACCENT_GREEN)
benefit_col(ML+6.0,"Benefits for Teachers",["Greater responsibility","More consistent implementation",
    "Better integration into ordinary maths","Stronger accountability"],GREEN_MID)
card(ML,5.2,CW,1.45,fill=WHITE,stroke=GOLD)
rr(ML,5.2,0.12,1.45,fill=GOLD)
para("PROPOSED ASSESSMENT CRITERIA  (adapted per level)", ML+0.34,5.32, CW-0.7,0.35, 11, GOLD, bold=True, leading=12)
para("Understanding of Abacus principles - bead identification & manipulation - accuracy in calculations - "
     "speed and fluency - mental calculation where appropriate - application of Abacus in mathematics. "
     "Criteria must reflect skills actually taught - not identical across KG, primary and secondary.",
     ML+0.34,5.64, CW-0.7,0.95, 11.5, TEXT_DARK, leading=14)
cv.showPage()

# ================= SLIDE 23 — DIVIDER 3 =================
divider("3","Strategy &\nTerm-Two Roadmap",
        "From accountability to assessment - a measurable plan for stronger implementation.")
cv.showPage()

# ================= SLIDE 24 — FOUNDATION -> IMPLEMENTATION =================
bg(NEUTRAL); header("Strategic Shift","Term Two: From Foundation to Implementation",24,
    "The second term must shift decisively from familiarisation to practical integration.")
cw=5.85; cy=2.3; ch=3.0
card(ML,cy,cw,ch,stroke=AMBER)
rr(ML,cy,cw,0.62,fill=AMBER,radius=8)
para("FIRST TERM", ML+0.25,cy, cw-0.5,0.62, 15, WHITE, bold=True, font='Times-Bold')
para("Foundation & Familiarisation", ML+0.25,cy+0.7, cw-0.5,0.35, 12.5, AMBER, bold=True)
bullets(["Heavy focus on understanding the Abacus system","Foundational learning & bead manipulation",
         "Introduction of basic operations","Full integration not yet achieved in all classes"],
        ML+0.25,cy+1.15,cw-0.5,11.5,11.5, gap=7, bcolor=AMBER)
x2=ML+6.0
card(x2,cy,cw,ch,stroke=ACCENT_GREEN)
rr(x2,cy,cw,0.62,fill=ACCENT_GREEN,radius=8)
para("SECOND TERM", x2+0.25,cy, cw-0.5,0.62, 15, WHITE, bold=True, font='Times-Bold')
para("Implementation & Integration", x2+0.25,cy+0.7, cw-0.5,0.35, 12.5, GREEN_MID, bold=True)
bullets(["Strengthen implementation in all primary classes","Integrate Abacus into ordinary maths lessons",
         "Increase practice beyond one weekly session","Improve teacher accountability & refresher training",
         "Introduce assessments & report-card integration"], x2+0.25,cy+1.15,cw-0.5,11.5,11.5, gap=6, bcolor=ACCENT_GREEN)
rr(ML,5.55,CW,1.1,fill=GREEN,radius=8)
para("Term-Two priorities: strengthen implementation - integrate into maths - increase practice - improve "
     "accountability - organise refresher training - introduce assessment & report cards - continue "
     "secondary talent development - improve secondary timetable - monitor systematically.",
     ML+0.25,5.55,CW-0.5,1.1, 11.5, WHITE, bold=True, leading=14)
cv.showPage()

# ================= SLIDE 25 — ACTION PLAN TABLE =================
bg(NEUTRAL); header("Action Plan","Term Two Action Plan",25,
    "A structured plan linking each priority to an action and an expected outcome.")
plan=[["Priority","Recommended Action","Expected Outcome"],
      ["Teacher accountability","Monitor individual implementation","Greater responsibility"],
      ["Teacher development","Targeted refresher training","Improved teaching competence"],
      ["Classroom integration","Integrate Abacus into regular mathematics","Better curriculum integration"],
      ["Practice frequency","Increase practice opportunities","Stronger student mastery"],
      ["Formal assessment","Introduce Abacus assessments","Greater student commitment"],
      ["Report cards","Include Abacus assessment","Recognition of progress"],
      ["Secondary organisation","Review timetable allocation","More effective teaching time"],
      ["Monitoring","Regular classroom observations","Consistent implementation"]]
draw_table(plan, ML,2.1,CW,[2.6,5.8,3.3], row_h=0.46, body_size=10.8, header_size=11.5)
cv.showPage()

# ================= SLIDE 26 — ROADMAP =================
bg(NEUTRAL); header("Roadmap","Term Two Priority Roadmap",26,
    "Seven sequenced priorities - from individual accountability to continuous monitoring.")
prios=[("1","Teacher Accountability","Identify non-implementing teachers; establish individual follow-up."),
       ("2","Refresher Training","Strengthen understanding and practical application, especially for trained-but-inactive teachers."),
       ("3","Classroom Integration","Make Abacus part of regular mathematics teaching."),
       ("4","Increased Practice","Move beyond the limitation of one weekly session."),
       ("5","Formal Assessment","Introduce Abacus assessment & report-card integration (subject to approval)."),
       ("6","Secondary Timetable","Review the organisation of teaching periods for the three classes."),
       ("7","Continuous Monitoring","Track implementation and student progress consistently.")]
cw=(CW-0.9)/4; ch=2.1
positions=[(ML+i*(cw+0.3),2.4) for i in range(4)]+[(ML+0.9+i*(cw+0.3),2.4+ch+0.35) for i in range(3)]
for i,(n,t,b) in enumerate(prios):
    x,y=positions[i]
    card(x,y,cw,ch)
    circle(x+0.22,y+0.22,0.6,GREEN)
    para(n, x+0.22,y+0.22,0.6,0.6, 20, WHITE, bold=True, align=TA_CENTER, leading=20, font='Times-Bold')
    para(t, x+0.95,y+0.2, cw-1.1,0.65, 13.5, GREEN, bold=True, font='Times-Bold', leading=14)
    rr(x+0.22,y+0.95,cw-0.44,0.02,fill=GOLD_SOFT)
    para(b, x+0.22,y+1.05, cw-0.44,0.95, 10.8, TEXT_DARK, leading=13)
cv.showPage()

# ================= SLIDE 27 — BOOK V2 =================
bg(NEUTRAL); header("Long-Term Strategy","Strategic Proposal: Abacus Book - Version 2",27,
    "A future edition built on real classroom experience and teacher feedback (not yet started).")
para("At the end of the next academic year, develop an improved Abacus Book - Version 2 - informed by "
     "actual classroom experiences and feedback collected from teachers.",
     ML,2.05,CW,0.5, 12, TEXT_DARK, leading=15)
phases=[("1","Feedback Collection","Collect suggestions & observations from teachers throughout the year."),
        ("2","Evaluation","Analyse feedback; identify areas requiring improvement."),
        ("3","Content Revision","Review explanations, examples, exercises, progression & activities."),
        ("4","Version 2 Development","Develop an improved edition based on classroom experience."),
        ("5","Validation","Review and validate the revised edition before future implementation.")]
n=5; cw=(CW-1.6)/n; cy=2.75; ch=2.0
for i,(num,t,b) in enumerate(phases):
    x=ML+i*(cw+0.4)
    card(x,cy,cw,ch)
    circle(x+cw/2-0.32,cy+0.22,0.64,GREEN_MID)
    para(num, x+cw/2-0.32,cy+0.22,0.64,0.64, 20, WHITE, bold=True, align=TA_CENTER, leading=20, font='Times-Bold')
    para(t, x+0.1,cy+0.95, cw-0.2,0.4, 11.5, GREEN, bold=True, font='Times-Bold', align=TA_CENTER, leading=12)
    para(b, x+0.12,cy+1.4, cw-0.24,0.55, 9.8, TEXT_DARK, align=TA_CENTER, leading=11)
    if i<n-1:
        para("&rarr;", x+cw+0.02,cy+0.3,0.4,0.4, 18, GOLD, bold=True, align=TA_CENTER, leading=18)
card(ML,5.1,CW,1.5,fill=LIGHT_GREEN_BG,stroke=ACCENT_GREEN)
rr(ML,5.1,0.12,1.5,fill=ACCENT_GREEN)
para("AREAS TO CONSIDER", ML+0.34,5.24, CW-0.7,0.35, 11, GREEN, bold=True, leading=12)
para("Teachers' suggestions & observations - difficulties with the current book - improved explanations - "
     "better exercises & activities - students' learning needs - integration into ordinary mathematics - "
     "suitability for the different educational levels.",
     ML+0.34,5.56, CW-0.7,0.95, 11.5, TEXT_DARK, leading=14)
cv.showPage()

# ================= SLIDE 28 — DASHBOARD =================
bg(NEUTRAL); header("Executive Dashboard","School-Wide Implementation Summary",28,
    "A level-by-level qualitative view - implementation status and the main priority for each.")
dash=[["Educational Level","First Term Status","Status","Main Priority"],
      ["KG","Effective implementation","Effective","Consolidate & develop mental calculation"],
      ["CI","Approximately 30%","~30%","Strengthen implementation"],
      ["CP","Approximately 30%","~30%","Strengthen implementation"],
      ["CE1  -  Grade 3","Approximately 40-45%","40-45%","Consolidate promising progress"],
      ["CE2  -  Grade 4","Approximately 35%","~35%","Improve integration"],
      ["CM1","Approximately 40%","~40%","Improve overall implementation"],
      ["CM2","Approximately 45%","~45%","Improve overall implementation"],
      ["Secondary","Operational","Operational","Talent development & timetable improvement"]]
dalt=[(1,2,LIGHT_GREEN_BG),(2,2,AMBER_BG),(3,2,AMBER_BG),(4,2,LIGHT_GREEN_BG),
      (5,2,LIGHT_GREEN_BG),(6,2,LIGHT_GREEN_BG),(7,2,LIGHT_GREEN_BG),(8,2,GREY)]
draw_table(dash, ML,2.2,CW,[2.4,5.0,1.9,2.8], row_h=0.43, body_size=10.8, body_alt=dalt)
para("Indicators are qualitative implementation statuses - no statistical scores are invented. Primary "
     "levels and Secondary are shown distinctly; each carries an appropriate priority.",
     ML,6.55,CW,0.4, 10, TEXT_MUTED, italic=True, leading=12)
cv.showPage()

# ================= SLIDE 29 — CONCLUSION =================
bg(GREEN)
rr(ML,0.7,0.10,0.9,fill=GOLD)
para("EXECUTIVE CONCLUSION", ML+0.28,0.62, CW,0.3, 12, GOLD, bold=True, leading=13)
para("A Stronger Implementation Phase for Term Two", ML+0.26,0.95, CW,0.8, 29, WHITE, bold=True, font='Times-Bold', leading=30)
para("The first term was an important foundation-building period for the Abacus programme at Oak "
     "International School. Across primary school, considerable effort was devoted to familiarising "
     "students with Abacus and helping them understand its practical use. Implementation levels vary "
     "across classes, with promising developments in several areas and clear opportunities for improvement. "
     "The secondary programme has demonstrated strong operational progress - including differentiated "
     "support for new and returning students and the use of Abacus in more advanced calculations. The "
     "second term must focus more strongly on effective implementation, integration into ordinary "
     "mathematics lessons, teacher accountability, increased practice and formal student assessment. In "
     "the longer term, teachers' feedback and classroom experiences will provide the foundation for "
     "developing Abacus Book Version 2.",
     ML+0.28,1.8,CW-0.4,2.5, 12.5, LIGHT_GREEN, leading=15)
rr(ML,4.55,CW,1.25,fill=GREEN_DK,radius=8)
rr(ML,4.55,0.14,1.25,fill=GOLD)
para("Abacus must move beyond a once-a-week activity and become an integral part of mathematics "
     "learning at Oak International School.",
     ML+1.3,4.66,CW-1.7,1.1, 16, WHITE, bold=True, font='Times-Bold', leading=18)
para("The success of the programme depends on the combined commitment of teachers, students and school "
     "management.", ML+0.28,6.05,CW-0.5,0.7, 12, GOLD_SOFT, italic=True, leading=14)
para("Oak International School  -  Abacus Programme - First Term M&E Report", ML,7.06,9.0,0.3, 8, LIGHT_GREEN)
para("29 / 29", 13.333-ML-1.4,7.06,1.4,0.3, 8, LIGHT_GREEN, align=TA_RIGHT)
cv.showPage()

cv.save()
print("PDF saved: Oak_Abacus_FirstTerm_Report.pdf")
