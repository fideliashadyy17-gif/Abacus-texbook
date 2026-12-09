from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
    Table, TableStyle, KeepTogether, Flowable, HRFlowable, NextPageTemplate)
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import ImageReader
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from io import BytesIO
import os, math, re

OUT='deliverables'
os.makedirs(OUT,exist_ok=True)
NAVY=colors.HexColor('#10243A'); INK=colors.HexColor('#213247'); TEAL=colors.HexColor('#0B7773')
MINT=colors.HexColor('#E8F4F2'); PALE=colors.HexColor('#F1F4F7'); GOLD=colors.HexColor('#D6A84F')
RED=colors.HexColor('#A54843'); GREY=colors.HexColor('#596879'); LIGHT=colors.HexColor('#D7E0E7')
WHITE=colors.white
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
ITALIC='/usr/share/fonts/truetype/dejavu/dejavu-sans-oblique.ttf'
if not os.path.exists(ITALIC): ITALIC=FONT
pdfmetrics.registerFont(TTFont('DV',FONT)); pdfmetrics.registerFont(TTFont('DVB',BOLD)); pdfmetrics.registerFont(TTFont('DVI',ITALIC))

styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyX',fontName='DV',fontSize=8.7,leading=12.6,textColor=INK,spaceAfter=5,allowWidows=0,allowOrphans=0))
styles.add(ParagraphStyle(name='SmallX',fontName='DV',fontSize=7.4,leading=10,textColor=GREY,spaceAfter=3))
styles.add(ParagraphStyle(name='TinyX',fontName='DV',fontSize=6.7,leading=8.5,textColor=INK))
styles.add(ParagraphStyle(name='H1X',fontName='DVB',fontSize=20,leading=24,textColor=NAVY,spaceBefore=7,spaceAfter=10,keepWithNext=True))
styles.add(ParagraphStyle(name='H2X',fontName='DVB',fontSize=13,leading=17,textColor=TEAL,spaceBefore=10,spaceAfter=5,keepWithNext=True))
styles.add(ParagraphStyle(name='H3X',fontName='DVB',fontSize=9.5,leading=12,textColor=NAVY,spaceBefore=7,spaceAfter=3,keepWithNext=True))
styles.add(ParagraphStyle(name='BulletX',parent=styles['BodyX'],leftIndent=13,firstLineIndent=-8,bulletIndent=0,spaceAfter=3))
styles.add(ParagraphStyle(name='CallX',fontName='DV',fontSize=8.1,leading=11.4,textColor=INK,leftIndent=8,rightIndent=8,spaceBefore=4,spaceAfter=5))
styles.add(ParagraphStyle(name='CoverSmall',fontName='DVB',fontSize=9,leading=13,textColor=colors.HexColor('#A9DBD6'),tracking=1.5))
styles.add(ParagraphStyle(name='CoverTitle',fontName='DVB',fontSize=30,leading=34,textColor=WHITE))
styles.add(ParagraphStyle(name='CoverSub',fontName='DV',fontSize=15,leading=21,textColor=colors.HexColor('#D9E8EF')))
styles.add(ParagraphStyle(name='TableHeadX',fontName='DVB',fontSize=7.3,leading=9.2,textColor=WHITE))
styles.add(ParagraphStyle(name='TableCellX',fontName='DV',fontSize=7.2,leading=9.5,textColor=INK))
styles.add(ParagraphStyle(name='TableCellBoldX',fontName='DVB',fontSize=7.2,leading=9.5,textColor=INK))
styles.add(ParagraphStyle(name='NoteX',fontName='DVI',fontSize=8.2,leading=11,textColor=GREY,leftIndent=8,rightIndent=8,spaceAfter=4))

class MathImage(Flowable):
    def __init__(self, expr, width=160*mm, fontsize=14, color='#10243A', align='center'):
        Flowable.__init__(self); self.expr=expr; self.maxw=width; self.fs=fontsize; self.color=color; self.align=align
    def wrap(self, aw, ah):
        fig=plt.figure(figsize=(8,0.65),dpi=220); fig.patch.set_alpha(0)
        ax=fig.add_axes([0,0,1,1]); ax.axis('off')
        ax.text(0.5,0.5,'$'+self.expr+'$',ha='center',va='center',fontsize=self.fs,color=self.color)
        buf=BytesIO(); fig.savefig(buf,format='png',transparent=True,dpi=220,bbox_inches='tight',pad_inches=0.04); plt.close(fig); buf.seek(0)
        self.img=ImageReader(buf); iw,ih=self.img.getSize(); scale=min(1,self.maxw/iw); self.w=iw*scale; self.h=ih*scale
        return min(aw,self.w),self.h+2
    def draw(self):
        x=(self.maxw-self.w)/2 if self.align=='center' else 0
        self.canv.drawImage(self.img,x,1,width=self.w,height=self.h,mask='auto')

class VennDiagram(Flowable):
    def wrap(self, aw, ah): self.w=150*mm; self.h=48*mm; return self.w,self.h
    def draw(self):
        c=self.canv; y=self.h/2; r=17*mm; x1=self.w/2-12*mm; x2=self.w/2+12*mm
        c.setStrokeColor(TEAL); c.setLineWidth(1.4); c.setFillColor(MINT)
        c.circle(x1,y,r,stroke=1,fill=0); c.circle(x2,y,r,stroke=1,fill=0)
        c.setFont('DVB',9); c.setFillColor(NAVY); c.drawCentredString(x1-5*mm,y+2*mm,'A only')
        c.drawCentredString((x1+x2)/2,y+2*mm,'A ∩ B')
        c.drawCentredString(x2+5*mm,y+2*mm,'B only')
        c.setFont('DV',7.5); c.setFillColor(GREY); c.drawCentredString(self.w/2,y-14*mm,'A ∪ B includes each region once')

class TreeDiagram(Flowable):
    def wrap(self, aw, ah): self.w=170*mm; self.h=68*mm; return self.w,self.h
    def draw(self):
        c=self.canv; c.setStrokeColor(TEAL); c.setLineWidth(1.15); c.setFont('DV',7.2)
        x0=8*mm; x1=52*mm; x2=119*mm; y0=34*mm
        ys1=[53*mm,15*mm]; ys2=[60*mm,45*mm,23*mm,8*mm]
        c.setFillColor(NAVY); c.circle(x0,y0,1.5*mm,fill=1,stroke=0)
        for j,y in enumerate(ys1):
            c.setStrokeColor(TEAL); c.line(x0,y0,x1,y); c.setFillColor(NAVY); c.circle(x1,y,1.3*mm,fill=1,stroke=0)
            c.setFillColor(INK); c.drawString(17*mm,(y+y0)/2+1*mm,('R (3/5)' if j==0 else 'B (2/5)'))
        idx=0
        for y in ys1:
            for k in range(2):
                yy=ys2[idx]; c.setStrokeColor(TEAL); c.line(x1,y,x2,yy)
                c.setFillColor(INK); c.drawString(56*mm,yy-1*mm,('R (3/5)' if k==0 else 'B (2/5)'))
                c.setFillColor(NAVY); c.setFont('DVB',7.5); c.drawString(122*mm,yy-1.2*mm,['RR','RB','BR','BB'][idx]); c.setFont('DV',7.2); idx+=1
        c.setFillColor(GREY); c.setFont('DV',7); c.drawString(4*mm,1.5*mm,'With replacement: each draw has the same probabilities; multiply along each path.')

class Cover(Flowable):
    def __init__(self, title, subtitle, label, meta='Oak International School  ·  MYP 5 Mathematics (Standard)  ·  Term 1  ·  Unit 2'):
        super().__init__(); self.title=title; self.subtitle=subtitle; self.label=label; self.meta=meta
    def wrap(self,aw,ah): self.w=aw; self.h=260*mm; return aw,self.h
    def draw(self):
        c=self.canv; w=self.w; h=self.h
        c.setFillColor(NAVY); c.roundRect(0,0,w,h,8,fill=1,stroke=0)
        c.setFillColor(TEAL); c.rect(0,h-9*mm,w,9*mm,fill=1,stroke=0)
        c.setStrokeColor(colors.HexColor('#31506B')); c.setLineWidth(0.8)
        for x in range(15,181,14): c.line(x*mm,13*mm,x*mm,h-17*mm)
        for y in range(18,260,14): c.line(10*mm,y*mm,w-10*mm,y*mm)
        c.setFillColor(GOLD); c.circle(w-27*mm,h-36*mm,17*mm,fill=1,stroke=0)
        c.setFillColor(NAVY); c.setFont('DVB',19); c.drawCentredString(w-27*mm,h-38*mm,'P')
        p=Paragraph(self.label.upper(),styles['CoverSmall']); p.wrapOn(c,w-38*mm,20*mm); p.drawOn(c,19*mm,h-59*mm)
        p=Paragraph(self.title,styles['CoverTitle']); p.wrapOn(c,w-38*mm,42*mm); p.drawOn(c,19*mm,h-112*mm)
        p=Paragraph(self.subtitle,styles['CoverSub']); p.wrapOn(c,w-46*mm,48*mm); p.drawOn(c,19*mm,h-146*mm)
        c.setFillColor(colors.HexColor('#A9DBD6')); c.rect(19*mm,46*mm,23*mm,1.2*mm,fill=1,stroke=0)
        c.setFillColor(WHITE); c.setFont('DV',8.5); c.drawString(19*mm,36*mm,'OAK INTERNATIONAL SCHOOL')
        c.setFillColor(colors.HexColor('#C8D5DE')); c.setFont('DV',7.5); c.drawString(19*mm,29*mm,'Prepared for classroom implementation  ·  3 weeks  ·  12 periods')
        c.drawString(19*mm,22*mm,'Prepared by Sadikou Mukodim  ·  Academic year to be confirmed')

def header_footer(canvas,doc):
    canvas.saveState(); w,h=A4
    if doc.page>1:
        canvas.setStrokeColor(LIGHT); canvas.setLineWidth(.45); canvas.line(18*mm,h-13*mm,w-18*mm,h-13*mm)
        canvas.setFont('DV',7); canvas.setFillColor(GREY)
        canvas.drawString(18*mm,h-10.3*mm,doc.short_title)
        canvas.drawRightString(w-18*mm,h-10.3*mm,'CHANCE & CERTAINTY  ·  PROBABILITY')
        canvas.line(18*mm,13*mm,w-18*mm,13*mm)
        canvas.drawString(18*mm,9*mm,'OAK INTERNATIONAL SCHOOL  ·  MYP 5 MATHEMATICS')
        canvas.drawRightString(w-18*mm,9*mm,str(doc.page))
    canvas.restoreState()

class MyDocTemplate(BaseDocTemplate):
    def __init__(self,filename,short_title,**kw):
        super().__init__(filename,pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=19*mm,bottomMargin=18*mm,**kw)
        self.short_title=short_title
        frame=Frame(18*mm,18*mm,A4[0]-36*mm,A4[1]-37*mm,id='normal',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        self.addPageTemplates([PageTemplate(id='main',frames=frame,onPage=header_footer)])

def P(text,style='BodyX'): return Paragraph(text,styles[style])
def H(text,level=2,anchor=None):
    st={1:'H1X',2:'H2X',3:'H3X'}[level]
    return Paragraph((f'<a name="{anchor}"/>' if anchor else '')+text,styles[st])
def bullets(items): return [Paragraph('•&nbsp; '+x,styles['BulletX']) for x in items]
def callout(title,body,color=MINT):
    t=Table([[Paragraph('<b>'+title+'</b><br/>'+body,styles['CallX'])]],colWidths=[174*mm])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),color),('BOX',(0,0),(-1,-1),.6,TEAL),('LINEBEFORE',(0,0),(0,-1),3,TEAL),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),5)])); return t
def grid(headers,rows,widths=None,fs=None):
    data=[]
    if headers: data.append([Paragraph(str(x),styles['TableHeadX']) for x in headers])
    for r in rows: data.append([Paragraph(str(x),styles['TableCellX']) if not isinstance(x,Flowable) else x for x in r])
    if widths is None: widths=[174*mm/len(data[0])]*len(data[0])
    t=Table(data,colWidths=widths,repeatRows=1 if headers else 0,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),NAVY),('TEXTCOLOR',(0,0),(-1,0),WHITE),('GRID',(0,0),(-1,-1),.35,LIGHT),('VALIGN',(0,0),(-1,-1),'TOP'),('ROWBACKGROUNDS',(0,1),(-1,-1),[WHITE,PALE]),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)])); return t
def toc(items):
    rows=[]
    for name,anchor in items: rows.append([Paragraph(f'<link href="#{anchor}" color="#0B7773">{name}</link>',styles['BodyX'])])
    return grid(None,rows,[174*mm])
def begin_doc(path,title,cover_title,cover_sub,doc_label,toc_items):
    doc=MyDocTemplate(path,title)
    story=[Cover(cover_title,cover_sub,doc_label),PageBreak(),H('Contents',1)]
    story.append(toc(toc_items)); story.append(Spacer(1,8)); story.append(callout('Curriculum source and use','Built from the attached <i>MYP 5 Mathematics Unit Planner — Unit 2: Chance &amp; Certainty: Probability</i>. This is a unit-specific programme, not a full-year course. Dates, school calendar and any institutional assessment weighting remain for the school to confirm.'))
    return doc,story

def add_para(story,text): story.append(P(text))
def add_math(story,expr,fs=14): story.append(MathImage(expr,fontsize=fs))
def add_section(story,title,anchor=None,level=1): story.append(H(title,level,anchor))
def add_text_block(story,title,text): story.append(H(title,3)); story.append(P(text))
def pagebreak(story): story.append(PageBreak())

# --------- Shared unit content / calculations ---------
unit_outcomes=[
'Construct a complete sample space for a one- or two-stage experiment and use it to calculate probabilities, including complements.',
'Distinguish theoretical from experimental probability; use simulation evidence to describe the long-run tendency of relative frequency.',
'Apply the addition rule, including its mutually exclusive special case, and explain why the intersection is subtracted.',
'Test independence and use multiplication rules in two-stage experiments with and without replacement.',
'Calculate and interpret conditional probabilities from tables and trees; distinguish P(A | B) from P(B | A).',
'Calculate expected value for a simple game, interpret fairness for the player and organiser, and state model assumptions.',
'Communicate a complete, coherent, concise justification and make a context-sensitive recommendation.'
]
weeks=[
 dict(n=1,title='Making chance countable',focus='Sample spaces, simple and complementary probability, simulation and evidence from data',
 topics='Outcomes and events; equally likely sample spaces; systematic listing; ordered pairs for two dice; complements; theoretical and experimental probability; relative frequency.',
 obj=['Construct complete one- and two-stage sample spaces in at least two representations.','Calculate simple and complementary probabilities and convert among fractions, decimals and percentages.','Run at least 50 trials, record relative frequencies and describe the tendency as trials increase.','Use notation S, n(A), P(A) and A′ accurately in an explanation.'],
 prior='Fraction, decimal and percentage equivalence; ratio; one-stage probability; set language; tables; simple diagrams.', vocab='outcome · event · sample space S · equally likely · complement A′ · theoretical probability · trial · simulation · relative frequency',
 ATL='Critical thinking: test completeness using a second representation. Collaboration: agree and audit a recording protocol. Communication: name the event and show the ratio.',
 criteria='A(i–iii) developing; B(ii) emerging; C(i) formative.',
 periods=[
 ('P1 · Engage & diagnose','Play ten rounds of a “six to win” die game; each student predicts whether a player or organiser benefits over many rounds and writes a reason. Run the 10-item diagnostic in Assessment Pack 1. Reveal the inquiry statement and ask students to identify a claim they would want evidence for.','Hold formal rules back until predictions are recorded. Sort diagnostic results into fluency / probability / notation needs; use a quick fraction-to-percent retrieval starter only where evidence indicates it.'),
 ('P2 · Explore & represent','Pairs list outcomes for one coin, two coins, one die, two dice and a die–coin pair. Ask for P(sum of two dice = 7), then compare a “six sums” answer with a 6 × 6 ordered-pair grid. Students explain why (2,5) and (5,2) are distinct outcomes.','Emphasise equally likely elementary outcomes, not equally likely totals. Have learners test completeness by counting 2 × 3 = 6 or 6 × 6 = 36 combinations.'),
 ('P3 · Explicit teaching & guided practice','Define outcome, event and sample space. Derive P(A)=n(A)/n(S) under equally likely outcomes; demonstrate complement as the remainder of the whole. Use mini-whiteboards for a rapid hinge check: if P(rain)=0.30, find and justify P(no rain).','If over one quarter confuse complement, reteach with a 100-square and the “whole probability is 1” model before moving on. Show correct use of set notation and simplest exact fractions.'),
 ('P4 · Simulate, pool & reflect','Pairs run 50 trials of a selected die/spinner event; record cumulative frequency after each ten trials. Pool class data, display observed relative frequency against trial count and compare with theory. Exit ticket: list the ordered outcomes for the absolute difference of two dice and justify completeness.','Do not imply a guaranteed approach rate or that a small sample must match theory. Describe a long-run tendency, variability and the dependence of results on the model. Collect exit tickets to group P5 starters.')]),
 dict(n=2,title='Systems of chance',focus='Combined events, the logic of rules, independence and conditional information',
 topics='Overlapping and mutually exclusive events; addition rule; Venn diagrams; complement for “at least one”; independence; multiplication along tree branches; with/without replacement; two-way tables; conditional probability and direction of conditioning.',
 obj=['Apply the general addition rule and its mutually exclusive case.','Distinguish mutually exclusive events from independent events and test independence.','Use tree diagrams/tables and multiplication for two-stage events, accounting for replacement.','Calculate conditional probabilities and explain why reversing the condition generally changes the answer.','Describe a pattern and verify a probability rule using outcomes or data.'],
 prior='Week 1 sample spaces and complements; fractions; multiplication; set union and intersection.', vocab='union A∪B · intersection A∩B · mutually exclusive · independent · dependent · with/without replacement · conditional · P(A|B) · two-way table · tree diagram',
 ATL='Critical thinking and transfer: identify structure before selecting a rule. Collaboration: pool and reconcile simulation records. Communication: rule → substitution → contextual conclusion.',
 criteria='A(i–iii); B(ii, iii); C(i, iv); D(i, ii) formative / investigation launch.',
 periods=[
 ('P5 · Double counting & diagnose','Present a class survey: 30 students, 18 play football, 12 basketball, 6 both. Students calculate “football or basketball” individually, then use a Venn diagram. Hinge: can two non-empty events be both mutually exclusive and independent?','Use the Venn intersection to show why adding event counts double-counts those in both groups. For nonzero P(A),P(B), mutually exclusive events have P(A∩B)=0 but P(A)P(B)>0, so cannot be independent.'),
 ('P6 · Derive the addition rule','Build a Venn diagram and count A-only, B-only and intersection. Derive the union formula. Compare an overlapping case with mutually exclusive events. Solve an “at least one” task with the complement and require a written explanation of the subtraction.','Let students articulate that P(A)+P(B) counts A∩B twice; subtract one copy. Challenge with a two-way table and demand a labelled denominator.'),
 ('P7 · Independence inquiry & launch','Pairs run 60 two-stage trials using two independent spins or rolls. Enter outcomes in a two-way table and compare relative frequency for A∩B with the product of the single-event frequencies. Groups write a claim–evidence–justification row. Launch the Fair Game Investigation and start the dated journal.','Distinguish empirical agreement from proof. Derive multiplication by counting equally likely paired outcomes and make the assumption of independence explicit. Conference briefly on feasible game choice and data protocol.'),
 ('P8 · Condition on information','Use an illustrative 1,000-person screening scenario: prevalence 1%, sensitivity 95%, false-positive rate 5%. Construct a two-way table; compute P(positive|condition) and P(condition|positive). Connect tables to tree diagrams and formalise conditional probability. Finish with the 15-minute quiz and exit explanation.','Insist on identifying the restricted group after “given that.” Do not accept “99% accurate” as a sufficient probability statement; specify sensitivity and specificity separately. Use 1,000 people to make base rates visible.')]),
 dict(n=3,title='Justified decisions',focus='Conditional reasoning, fairness, risk and summative assessment',
 topics='Expected value as a weighted mean; fairness of games and lotteries; base rates and false positives; absolute versus relative risk communication; summative Criterion A check; Fair Game Investigation.',
 obj=['Calculate and interpret the expected net value of a simple game.','Identify relevant context, choose a model and judge whether the result is sensible (D i, ii, v).','Communicate the model, evidence, general rule, verification, limitations and recommendation.','Explain how justified probability supports independent decision-making.'],
 prior='Addition, multiplication, conditional probability; tables/trees; fractions; model assumptions.', vocab='expected value E(X) · payout · stake · net return · fair game · base rate · false positive · risk · assumption · limitation',
 ATL='Critical thinking: test fairness claims with expected value and evidence. Communication: translate results for non-specialists. Research and self-management: cite sources and maintain dated journal; reflect and revise.',
 criteria='A(i–iii) summative Component 1; B(ii, iii), C(i, iv), D(i, ii, v) summative investigation.',
 periods=[
 ('P9 · Fairness & risk literacy','Model a die game: pay €1 to play; receive €2 on a six. Define net gain before calculating. Then use an illustrative 1% prevalence screening test with 95% sensitivity and 95% specificity in 1,000 people. Discuss who benefits from the game and why a positive test does not mean a 95% chance of disease.','Expected net gain is +€1 on a six and −€1 otherwise, so E=−2/3 euro per play. State the expectation is a long-run mean, not a prediction for one play. For screening, count true/false positives explicitly.'),
 ('P10 · Component 1','Administer the supervised 45-minute Criterion A probability systems check. Calculator permitted. Students answer five structured questions and inspect notation and completeness. Mark item-by-item; record strand evidence rather than converting raw marks mechanically to an MYP level.','Use the teacher answer key in the assessment pack. Identify whether errors arise from selection, application or solving. Do not report actual results until assessed.'),
 ('P11 · Investigation workshop & conference','Students complete theoretical model, EV, 100+ trial simulation, comparison and recommendation. Hold 2–3 minute conferences using “What is your general rule? How do you know it holds? What would change over 10,000 plays?” Self-annotate and peer-review one section against Criterion C(iv).','Give one criterion-linked strength and one actionable next step. Check ethical framing, declared sources, raw trial records and assumptions. A simulation supports verification but does not replace mathematical justification.'),
 ('P12 · Submit, communicate & reflect','Collect the report and investigation journal at the start. Invite optional 3-minute fairness briefings for a committee audience. Return to factual, conceptual and debatable questions; students identify one decision they would reconsider and one unresolved question. Link to Unit 3 exponential change as the supplied plan does.','Treat service-as-action as an opportunity, not a requirement to gamble or spend money. Preserve the plan’s open reflection fields for evidence after delivery; do not pre-fill class outcomes.')])
]

# --- common rubric and progression ---
def cover_block(story, fields):
    story.append(grid(['Planner element','Unit 2 specification'],fields,[43*mm,131*mm]))

def format_answer(story, q, answer, marks=None):
    story.append(P(f'<b>{q}</b>','H3X')); story.append(P(answer))

def add_week_mapping(story, wk):
    story.append(grid(['Overview','Week '+str(wk['n'])],[
      ['Unit / lesson title', 'Unit 2 · Chance & Certainty: Probability — '+wk['title']],
      ['Main mathematics',wk['topics']],['Learning objectives','<br/>'.join('• '+x for x in wk['obj'])],
      ['Prior knowledge',wk['prior']],['Key vocabulary',wk['vocab']],
      ['Concepts','Key concept: Logic · Related concepts: Systems, Justification'],
      ['ATL skills',wk['ATL']],['MYP assessment criteria',wk['criteria']],
      ['Expected learning outcomes','By Friday/end of the four periods, students can: '+ '; '.join(wk['obj'])]
    ],[39*mm,135*mm]))

def add_teacher_week(story,wk):
    story.append(PageBreak()); add_section(story,f"Week {wk['n']} · {wk['title']}",f"w{wk['n']}",1)
    story.append(P(f'<b>Weekly focus:</b> {wk["focus"]}  <font color="#596879">|  4 × 45-minute periods (assumption in source planner)</font>'))
    add_week_mapping(story,wk)
    story.append(H('Teacher’s lesson guide',2))
    for title,activity,guide in wk['periods']:
        story.append(H(title,3)); story.append(P('<b>Teaching sequence and student experience.</b> '+activity)); story.append(P('<b>Teacher moves / mathematical emphasis.</b> '+guide))
        if title.startswith('P3'):
            add_math(story,r'P(A)=\frac{n(A)}{n(S)},\qquad P(A\prime)=1-P(A)',13)
        if title.startswith('P6'):
            add_math(story,r'P(A\cup B)=P(A)+P(B)-P(A\cap B)',13)
        if title.startswith('P8'):
            add_math(story,r'P(A\mid B)=\frac{P(A\cap B)}{P(B)},\qquad P(A\cap B)=P(A)P(B)\;\text{if independent}',12)
        if title.startswith('P9'):
            add_math(story,r'E(X)=\sum_{i=1}^{n}x_iP(X=x_i)',13)
    story.append(H('Questions to press for reasoning',3))
    qs={1:['What exactly counts as one outcome here? Are elementary outcomes equally likely?','How can you independently verify that the sample space is complete?','Why does the probability of an event and its complement sum to one?','What does the simulation show, and what does it not prove?'],2:['Which events are being combined: “A or B”, “A and B”, or “A given B”?','What has been counted twice in the overlapping-events calculation?','What changes when a card is not replaced?','Which group is the denominator after conditioning?'],3:['Is the game fair to the player, organiser, or both? Define “fair” before calculating.','What is the net outcome for every branch, including the stake?','What assumptions make the model valid?','How should a non-specialist interpret a long-run expected value?']}[wk['n']]
    story.extend(bullets(qs))
    story.append(H('Likely misconceptions and responsive moves',3))
    mis={1:['Two-dice totals are equally likely → use the 36 ordered pairs, not six totals.','A short run must match theory / simulation is “wrong” → compare pooled relative frequency and discuss variability.','The next coin result is “due” after a streak → distinguish independent trials from changing conditions.','An incomplete list is accepted as a sample space → use product counts and a second representation.'],2:['Mutually exclusive means independent → use a non-empty disjoint pair and test P(A∩B) against P(A)P(B).','Add overlapping probabilities directly → expose double counting on a Venn diagram.','Multiply without replacement as if independent → update the second branch probability.','P(A|B)=P(B|A) → label numerator and denominator with a two-way table.'],3:['Expected payout confused with expected net gain → subtract the entry stake in each outcome before weighting.','Negative expected value predicts every play loses → distinguish long-run mean from single-trial variation.','“95% accurate” interpreted as the posterior probability → state sensitivity/specificity and base rate.','A simulation alone proves the model → require an outcome-based rule and explain sampling limits.']}[wk['n']]
    story.extend(bullets(mis))
    story.append(H('Real-life application, closure and reflection',3))
    real={1:'Audit a school-fair spinner: are sectors equal in area, and are outcomes equally likely? Students separate model assumptions from observation.',2:'Use a class survey or card experiment to show how combined and conditional probabilities answer different questions.',3:'Evaluate a game or screening claim without promoting gambling or giving medical advice. Students explain how mathematical literacy supports informed questions and choices.'}[wk['n']]
    story.append(P(real+' Close with a one-minute written response: name the rule, justify why it fits, and state one limitation or insight in context.'))
    story.append(H('Differentiation and inclusion',2))
    diff={1:[('Additional support','Use physical dice/counters, a partially completed grid/tree, a 6-outcome sample space, a fraction–decimal–percentage strip and vocabulary cards. Fade prompts from “list outcomes” to independent probability.'),('Expected level','Complete all specified representations; compare a theoretical probability with pooled class relative frequency; write a rule–substitution–conclusion explanation.'),('High achievement','Prove completeness using a product argument; construct a fair two-player game; investigate whether a chosen trial threshold keeps relative frequency within 0.05 of theory.'),('eAssessment candidates','Complete a 6-minute unfamiliar sample-space item; annotate event definitions, denominator and reasonableness check. Practise exact fraction before decimal form.')],
2:[('Additional support','Provide Venn/table/tree frames, word-problem decoding prompts (identify → classify → choose rule → substitute → interpret) and sentence stems.'),('Expected level','Select between addition, multiplication and conditional models in mixed scenarios; explain replacement and conditioning explicitly.'),('High achievement','Prove the addition rule by counting; extend a without-replacement tree to three stages; solve the three-door switching problem by a complete model.'),('eAssessment candidates','Use a 10-minute timed mixed set; allocate time to identify event structure and write the requested contextual interpretation.')],
3:[('Additional support','Offer the structured investigation proforma, scaffolded expected-value table, 6-outcome game, read-aloud task and preprinted data grid; apply inclusion-plan accommodations.'),('Expected level','Calculate a simple expected net value, analyse 100+ trials, compare theory and evidence, and justify a recommendation with limitations.'),('High achievement','Design a fair non-uniform payout; compute house edge after a payout reduction; compare a 10,000-trial simulated mean to theoretical EV.'),('eAssessment candidates','Complete the 45-minute independent Criterion A paper; use the final 3 minutes for notation, sign, denominator and contextual checks.')]}[wk['n']]
    story.append(grid(['Learner pathway','Planned response'],diff,[40*mm,134*mm]))
    story.append(H('Formative assessment, feedback and adaptation',2))
    if wk['n']==1:
        story.append(P('Administer the 15-mark weekly check in Assessment Pack A1 (suggested 20 minutes). It checks sample-space structure, simple and complementary probability, relative frequency and written reasoning. Use P3 hinge and P4 exit ticket as immediate in-lesson evidence; diagnostic quiz results determine fluency starter, not a fixed ability group.'))
        story.append(P('<b>Answer key summary:</b> see Assessment Pack A1. A correct answer without a complete sample-space argument earns calculation credit but not full reasoning credit. Sort evidence as secure / developing / reteach and record one misconception per student where observed.'))
    elif wk['n']==2:
        story.append(P('Administer the 15-mark Criterion A weekly quiz in Assessment Pack A2 (15 minutes), matching the source planner. Collect the independence claim–evidence–justification row separately for B/C feedback. Review the hinge before the quiz; item analysis by strand determines Week 3 retrieval groups.'))
        story.append(P('<b>Answer key summary:</b> see Assessment Pack A2. For conditional probability, the denominator must be the conditioned group. For independence, a verbal assertion alone is insufficient: students must compare intersection and product or use the structural model.'))
    else:
        story.append(P('Use the 10-minute expected-value / base-rate formative check in Assessment Pack A3 before the summative test. Then administer Component 1 in P10. Component 2 is the Fair Game Investigation. Use the task-specific guidance, with official MYP achievement-level descriptors remaining authoritative as the source planner specifies.'))
    story.append(H('Homework and independent practice',2))
    hw={1:'Set Student Booklet practice W1, items 1–8 (sample spaces, complementary probability, two dice and short simulation interpretation). Students self-check vocabulary; collect the written error-analysis item.',2:'Set Student Booklet practice W2, items 1–9 (addition, independence, replacement, conditional tables). Require a full-sentence justification on the final item; record two investigation-journal entries: game choice and proposed model.',3:'Complete the Fair Game Investigation report and journal, prepare the optional three-minute briefing, and complete the targeted revision set selected from Component 1 item analysis. If no actual item analysis is yet available, assign the mixed revision set rather than inventing a class weakness.'}[wk['n']]
    story.append(P(hw))

def add_assessment_solutions(story):
    story.append(PageBreak()); add_section(story,'Teacher answer section · formative checks and homework', 'teacher-answers',1)
    story.append(P('Solutions below are keyed to the student booklet and the assessment pack. Equivalent exact forms are acceptable. Fractions may be simplified; decimal rounding should be stated where appropriate.'))
    story.append(H('Week 1 formative check · answers and marking',2))
    ans1=[
      ('1. One fair six-sided die: P(even), P(prime). [3]','S={1,2,3,4,5,6}. Even={2,4,6}, so 3/6=1/2. Prime={2,3,5}, so 3/6=1/2. One mark for correct sample space, one each for event count/probability.'),
      ('2. Two coins: P(exactly one head). [3]','S={HH,HT,TH,TT}; exactly one head={HT,TH}; P=2/4=1/2. Ordered toss positions make HT and TH distinct.'),
      ('3. Two dice: P(sum 7). [3]','There are 36 ordered pairs. Favourable pairs: (1,6),(2,5),(3,4),(4,3),(5,2),(6,1), so P=6/36=1/6. Do not count the six possible totals as equally likely.'),
      ('4. If P(rain)=0.30, find P(no rain). [2]','P(no rain)=1−0.30=0.70=70%, because rain and no rain partition the sample space.'),
      ('5. A simulated event occurred 28 times in 50 trials. Estimate and interpret. [2]','Relative frequency=28/50=0.56=56%. It is an estimate from these trials, not a guarantee of the next outcome or proof that the theoretical value is 0.56.'),
      ('6. Explain the “due coin” claim. [2]','For a fair coin, each toss is independent: P(H on next toss)=1/2 regardless of the preceding sequence. Past outcomes do not make heads due.')]
    for q,a in ans1: format_answer(story,q,a)
    story.append(H('Week 2 formative check · answers and marking',2))
    ans2=[
      ('1. P(A)=0.60, P(B)=0.35, P(A∩B)=0.20. Find P(A∪B). [2]','P(A∪B)=0.60+0.35−0.20=0.75. The intersection is subtracted once because it was counted in both individual probabilities.'),
      ('2. Are mutually exclusive events with positive probabilities independent? [2]','No. If A and B are mutually exclusive, P(A∩B)=0. Independence requires P(A∩B)=P(A)P(B)>0 when both probabilities are positive; the two conditions contradict.'),
      ('3. Two hearts drawn from 52 cards. [3]','With replacement: (13/52)(13/52)=1/16. Without replacement: (13/52)(12/51)=1/17. State that replacement restores the original pack; without replacement the second probability changes.'),
      ('4. Of 200 students who walk, 150 arrive on time; total on-time walkers are a subset of walkers. Find P(on time|walks). [3]','150/200=0.75=75%. The denominator is the 200 walkers because “given that the student walks” restricts the group.'),
      ('5. Explain why P(A|B) need not equal P(B|A). [2]','P(A|B)=P(A∩B)/P(B), while P(B|A)=P(A∩B)/P(A). The denominators represent different conditioned groups; they are equal only in special cases.'),
      ('6. Fair coin and die: P(tails and number greater than 4). [3]','P(tails)=1/2 and P(number greater than 4)=2/6=1/3. The independent experiments give P(both)=1/2×1/3=1/6.')]
    for q,a in ans2: format_answer(story,q,a)
    story.append(H('Week 3 formative check · answers and marking',2))
    ans3=[
      ('1. Pay €1; win €2 (gross payout) on a six, otherwise win nothing. Find expected net gain. [4]','Net outcomes are +€1 with probability 1/6 and −€1 with probability 5/6. E=(1)(1/6)+(−1)(5/6)=−4/6=−€2/3 per play. The organiser’s long-run expected advantage is €2/3 per play under the model.'),
      ('2. A condition affects 1% of 1,000 people. A test detects 95% of affected people and has 95% specificity. Find P(condition|positive). [5]','Affected: 10; true positives: 9.5 expected. Unaffected: 990; false positives: 5%×990=49.5. Expected positive tests=59. P(condition|positive)=9.5/59≈0.161=16.1%. Fractional people are expected counts, not a literal cohort.'),
      ('3. State two limitations of judging one play by expected value. [2]','Expected value is a long-run average, not a prediction for an individual play; actual results vary. The conclusion also depends on correct probabilities, fixed payouts and repeated comparable trials.')]
    for q,a in ans3: format_answer(story,q,a)
    story.append(H('Homework solution sketches',2))
    story.append(P('The following worked solutions match the numbered independent-practice questions in the Student Learning & Revision Booklet.'))
    story.append(H('Week 1 homework · complete solutions',3))
    for q,a in [
      ('1. Eight-sided die.','Prime outcomes are {2,3,5,7}, so P(prime)=4/8=1/2. Not-multiples of 3 are {1,2,4,5,7,8}, so P(not a multiple of 3)=6/8=3/4.'),
      ('2. Three coin tosses.','There are 2³=8 ordered outcomes. Exactly two heads occur in {HHT, HTH, THH}; therefore P(exactly two heads)=3/8.'),
      ('3. Absolute difference 2 on two dice.','There are 36 ordered pairs. Favourable pairs are (1,3),(2,4),(3,5),(4,6),(3,1),(4,2),(5,3),(6,4), so P=8/36=2/9.'),
      ('4. Complement.','P(not cycling)=1−0.27=0.73.'),
      ('5. Trial estimate.','Relative frequency=42/70=3/5=0.60=60%. It describes these 70 trials; it is not certain to equal the theoretical probability or predict the next trial.'),
      ('6. Error analysis.','The 11 sums are not equally likely. The sample space has 36 equally likely ordered pairs, and six produce sum 7. Thus P(sum 7)=6/36=1/6, not 1/11.'),
      ('7. Counters.','P(green)=4/10=2/5 and P(yellow)=6/10=3/5. Their sum is 2/5+3/5=1, as the colours partition the bag.'),
      ('8. Pooled coin tosses.','Relative frequency=131/240≈0.5458, about 54.6%. This is 4.6 percentage points above 50%. One finite pooled sample can differ from the model value 1/2; it does not by itself disprove fairness.')]:
        story.append(P(f'<b>{q}</b> {a}'))
    story.append(H('Week 2 homework · complete solutions',3))
    for q,a in [
      ('1. Union.','P(A∪B)=0.58+0.31−0.16=0.73.'),
      ('2. Language survey.','At least one language=22+17−8=31 students. Neither=40−31=9 students.'),
      ('3. Coin and die.','P(heads)=1/2 and P(even)=3/6=1/2. The coin and die are independent, so P(both)=1/2×1/2=1/4.'),
      ('4. Two reds without replacement.','P=5/8×4/7=20/56=5/14. The second draw has four red counters among seven total because the first red is not replaced.'),
      ('5. Bus table.','P(on time|bus user)=72/90=4/5=0.8=80%; the denominator is all 90 bus users.'),
      ('6. Screening table.','There are 40 affected; 36 are positive. There are 460 unaffected; if 46 of these test positive, total positives=36+46=82. Thus P(condition|positive)=36/82=18/41≈0.439=43.9%. Note the question states 46 unaffected positive results.'),
      ('7. Disjoint and independent.','For positive P(A) and P(B), mutual exclusivity gives P(A∩B)=0, while independence requires P(A∩B)=P(A)P(B)>0. Both cannot hold.'),
      ('8. King then queen.','With replacement: (4/52)(4/52)=1/169. Without replacement: (4/52)(4/51)=4/663. The second probability changes only without replacement.'),
      ('9. Conditional denominator.','P(A|B)=P(A∩B)/P(B), because the condition B restricts the reference group to B. The denominator is P(B), not P(A).')]:
        story.append(P(f'<b>{q}</b> {a}'))
    story.append(H('Week 3 homework · complete solutions',3))
    for q,a in [
      ('1. Die game.','Net gain is +€5 with probability 1/6 and −€2 with probability 5/6. E=(1/6)(5)+(5/6)(−2)=5/6−10/6=−5/6 euro per play.'),
      ('2. Raffle.','Winning net outcome=€900−€3=€897; losing net outcome=−€3. E=(1/500)(897)+(499/500)(−3)=(897−1497)/500=−€1.20 per ticket. By expected value, the player has negative expected net value.'),
      ('3. Screening.','Affected=0.02×2,000=40; true positives=0.90×40=36. Unaffected=1,960; false positives=0.04×1,960=78.4 expected. Total positives=114.4 expected. Posterior=36/114.4=45/143≈31.5%. These are expected counts, so fractional people represent model averages.'),
      ('4. Risk statement.','Risk rises from 1/10,000 to 2/10,000. Absolute increase=1/10,000, equivalent to 0.01 percentage point. Relative increase=(2−1)/1=100% (risk doubles). Both are needed to avoid a misleading headline.'),
      ('5. Fair-game design (one valid response).','Let net gain be +€3 with probability 1/4 and −€1 with probability 3/4. E=(1/4)(3)+(3/4)(−1)=0, so the game is fair by the zero expected-net-value definition. It assumes accurate probabilities, fixed payouts and no other costs.'),
      ('6. Spinner challenge.','Net outcomes are +€4 with probability 1/4 and −€1 with probability 3/4. E=(1/4)(4)+(3/4)(−1)=1−0.75=+€0.25. The player has positive expected value; the committee should consider a payout/entry-fee adjustment and confirm that sectors are truly equally likely.')]:
        story.append(P(f'<b>{q}</b> {a}'))
    story.append(PageBreak()); add_section(story,'Student revision booklet · teacher answer key','revision-key',1)
    story.append(P('These keys correspond to the mixed revision problems and the 20-minute timed practice in the student booklet. For open-response items, accept equivalent well-justified models.'))
    story.append(H('Mixed revision problems',2))
    rev=[
      ('1. Sum of two dice at least 10.','S has 36 ordered pairs. Sums 10, 11 and 12 have 3, 2 and 1 outcomes respectively, so P(sum≥10)=6/36=1/6.'),
      ('2. Independent A and B.','P(A∩B)=P(A)P(B)=0.4×0.5=0.20. P(A∪B)=0.4+0.5−0.2=0.70.'),
      ('3. One red and one blue without replacement.','P(RB)+P(BR)=(4/10)(6/9)+(6/10)(4/9)=48/90=8/15.'),
      ('4. Screening with 0.5% prevalence.','In 10,000, 50 are affected and 45 are true positives. Of 9,950 unaffected people, 2% or 199 are false positives. Total positives=244, so P(condition|positive)=45/244≈18.4%.'),
      ('5. Theoretical versus experimental.','Example: for a fair coin, theory gives P(H)=1/2. If 52 heads occur in 100 tosses, the experimental relative frequency is 52/100=0.52. The observed value may differ from theory in a finite sample.'),
      ('6. Expected value.','E(X)=0.2(4)+0.8(−1)=0.8−0.8=0. The game is fair under the zero expected-net-value definition, assuming probabilities and net outcomes are correct.'),
      ('7. Two-way table.','Answers vary. Example: among 100 learners, 60 use the bus; 45 of those arrive before 8:00; 10 of the 40 non-bus users arrive before 8:00. Then P(early|bus)=45/60=0.75, while P(bus|early)=45/55≈0.818; denominators differ.')]
    for q,a in rev: story.append(P(f'<b>{q}</b> {a}'))
    story.append(H('20-minute timed practice',2))
    timed=[
      ('1. Two 5-sector spinner turns.','There are 25 ordered pairs (i,j), i,j∈{1,2,3,4,5}. Sum 6 has 5 ordered pairs, so probability=5/25=1/5. Sums have different numbers of ordered pairs, so the sums are not equally likely.'),
      ('2. Bus conditional probability.','P(before 8:00|bus)=P(before and bus)/P(bus)=0.50/0.60=5/6≈0.833. About 83.3% of bus users arrive before 8:00.'),
      ('3. Fundraising game.','Net outcomes: +€4.50 with probability 1/6, −€1.50 with probability 5/6. E=(1/6)(4.50)+(5/6)(−1.50)=0.75−1.25=−€0.50. It is not fair to the player by the zero-EV definition. Assumptions include a fair die and no other costs.'),
      ('4. Screening model.','Of 1,000, 20 are affected and 18 are true positives. Of 980 unaffected, 5% or 49 are false positives. Total positives=67, so P(condition|positive)=18/67≈26.9%. Sensitivity is P(positive|condition); the posterior is P(condition|positive).')]
    for q,a in timed: story.append(P(f'<b>{q}</b> {a}'))

def add_monitoring(story):
    story.append(PageBreak()); add_section(story,'Weekly monitoring and instructional response','monitoring',1)
    story.append(P('Complete this template only from actual classroom evidence. No student results or post-teaching reflections have been pre-populated. Apply the weekly sort (secure / developing / needs support) to select flexible groups; do not treat it as a fixed label.'))
    for wk in weeks:
        story.append(H(f"Week {wk['n']} review · {wk['title']}",2))
        rows=[['Topics covered',''],['Objectives achieved (evidence)',''],['Class performance / item analysis',''],['Common misconceptions observed',''],['Students/groups requiring intervention (confidential)',''],['Students demonstrating strong understanding',''],['Formative assessment result / criterion evidence',''],['Areas requiring revision',''],['Remedial or extension activity selected',''],['Adjustment for next week','']]
        story.append(grid(['Record field','Teacher notes / evidence'],rows,[64*mm,110*mm]))
        if wk['n']==1: rec='If sample-space completeness is weak, begin P5 with a 6×6 grid and pair-check before the overlap hinge. If conversion fluency is the barrier, provide a 4-minute retrieval starter. If relative-frequency claims are deterministic, revisit pooled data and language of tendency.'
        elif wk['n']==2: rec='If rule selection is weak, begin P9 with a “choose the representation” retrieval sort. If conditional denominators are confused, rebuild the 1,000-person table before expected value. If investigation journals are incomplete, conference first on model feasibility and evidence records.'
        else: rec='Use actual Component 1 strand evidence to plan the following unit’s retrieval. If the investigation reveals weak justification, model one paragraph with claim–evidence–warrant and limitations. Preserve reflections for department review.'
        story.append(callout('Responsive planning prompt',rec))
    story.append(H('Unit-level review and curriculum audit',2))
    story.append(P('At the end of delivery, compare the planned 12-period sequence with actual teaching time; record any content deferred or adapted. Check evidence against the source-unit outcomes, the specified criteria strands, inquiry questions and ATL focus. Separate planning observations from evidence about learning. Confirm with the department whether expected value remains within the agreed MYP5 sequence, as flagged in the source planner.'))
    story.append(H('Post-assessment remediation menu',2))
    story.append(P('Select an intervention only when evidence indicates the need; reassess with a parallel item and record the result.'))
    story.append(grid(['Observed evidence','Targeted re-teach / practice','Reassessment evidence'],[
      ['Incomplete or biased sample space','Concrete outcome generation; 6×6 grid; compare a list with a tree; use product count to verify completeness.','New two-stage sample-space item with a completeness justification.'],
      ['Overlap added twice','Place labelled counts in Venn regions; derive the union by counting A-only, B-only and intersection once.','Unfamiliar overlap item; student explains the subtracted term.'],
      ['Independence confused with disjointness / replacement ignored','Contrast a product test with a disjoint Venn pair; physically draw with and without replacement and label changed branches.','Classify event relationship and solve one new two-stage question.'],
      ['Conditional denominator reversed','Build a two-way table for 1,000; shade the group after “given that”; contrast both conditional directions.','Compute both conditionals from a fresh table and interpret denominators.'],
      ['Expected payout confused with net value','Make a net-outcome column for every branch, then calculate weighted mean; discuss one play versus long-run average.','New game item with stake, prize and context interpretation.'],
      ['Weak mathematical communication / context judgement','Use the sentence frame rule → substitution → conclusion → assumption/limitation; model a concise claim-evidence-justification paragraph.','Short written response scored against C(iv) and D(v) indicators.']],[45*mm,75*mm,54*mm]))

def add_curriculum_analysis(story):
    story.append(PageBreak()); add_section(story,'Phase 1 · Unit Plan analysis and curriculum map','analysis',1)
    story.append(P('The attached 37-page Unit Planner is the primary curriculum reference. The programme below reproduces its Unit 2 scope and sequence; it does not purport to cover the whole MYP5 course. Recommendations and assessment instruments added here are identified as programme materials, not as source-plan statements.'))
    cover_block(story,[
      ['Unit / term / duration','Unit 2 — Chance & Certainty: Probability · Term 1 · 3 weeks, approximately 12 periods / 9 hours. Assumed timetable: four 45-minute periods weekly; confirm locally.'],
      ['Key / related concepts','Logic / Systems, Justification.'],
      ['Global context','Identities and relationships; exploration: personal efficacy and agency, attitudes, motivations, independence, happiness and the good life.'],
      ['Statement of inquiry','“Logic applied to systems, through justification, develops personal efficacy and agency that shape attitudes, motivations and independent decisions about identity, relationships and well-being.”'],
      ['Inquiry questions','Factual — How is conditional probability calculated? Supplementary: What is a sample space and how is a simple event probability determined? What rules connect combined events? Conceptual — How does logical justification of systems build personal agency? Supplementary: How does theory versus experiment shape justified claims? Why can P(A|B) differ from P(B|A)? Debatable — Should probabilistic reasoning determine attitudes toward identity and relationships? Supplementary: Should fairness be judged by expected value rather than individual experience? Is mathematics or human judgement more reliable when assessing everyday risk?'],
      ['Topics','Simple probability; probability systems; conditional probability. Detailed planned sequence also includes sample spaces, complement, simulation, addition/multiplication rules, expected value, fairness and risk literacy.'],
      ['Learning objectives','All seven can-do outcomes are mapped across the weekly sequence. Expected value and risk literacy are present in the planner as applications of fairness/service-as-action; confirm the department’s sequence placement.'],
      ['ATL','Overview focus: Thinking (critical thinking), Social (collaboration), Communication. Supporting needs in the planner: research/information literacy, self-management, affective persistence and reflection.'],
      ['Assessed strands','A(i,ii,iii); B(ii,iii); C(i,iv); D(i,ii,v). Assessment criteria are selected as specified; levels should be determined using official school-approved descriptors, not raw-mark conversion.'],
      ['Required learning experiences','Fair-game hook; systematic sample-space exploration; class simulation and pooled relative frequencies; Venn diagrams and rules; independence investigation; 1,000-person screening table; expected-value/fairness analysis; 45-minute Criterion A check; Fair Game Investigation; optional risk-literacy briefing/reflection.'],
      ['Assessment architecture','Source proposes two summative components: Component 1 (Criterion A, in-class check) and Component 2 (Fair Game Investigation, B/C/D). Formative evidence includes diagnostic, hinges, exit tickets, weekly quiz, simulation, journal, conference, peer/self-assessment. This programme supplies original assessment papers and keys.'],
      ['Service as action','Analyse fairness of school/community games or lotteries and propose improvements; offer probability/risk-literacy workshops for younger students/community groups. Frame responsibly; participation need not involve wagering.'],
      ['Missing / confirm before teaching','Academic year and dates; exact school timetable; textbook/device availability; assessment calendar and weighting; inclusion accommodations; teacher-of-record/name alignment (source overview names Mr Logbo J. T.; planner prepared by Sadikou Mukodim); school academic-honesty/AI policy; whether expected value is within agreed sequence. No student outcomes supplied.']])
    story.append(H('Weekly progression at a glance',2))
    rows=[]
    for w in weeks: rows.append([f"Week {w['n']}",w['title'],w['focus'],w['criteria']])
    story.append(grid(['Week','Lesson title','Progression','Criteria'],rows,[18*mm,36*mm,75*mm,45*mm]))
    story.append(H('eAssessment preparation: progressive, original practice',2))
    story.append(P('This programme uses original questions designed to practise reasoning, mathematical communication, unfamiliar contexts, data interpretation and modelling at an MYP5 level. They are not official IB examination questions and are not represented as reproductions of IB assessment materials. Progression: Week 1 structured multi-representation probability; Week 2 mixed rule selection and conditional interpretation; Week 3 timed multi-step modelling, expected value and context evaluation. Calculator use in any school assessment should follow the school’s policy.'))
    story.append(H('Transparent planning notes and mathematical clarifications',2))
    story.extend(bullets([
      'The source plan assumes 4 × 45-minute periods per week; confirm timetable and adjust lesson pacing without altering the stated three-week duration unless authorised.',
      'Source Component 1 describes five questions but assigns 2 marks each only to Questions 1–4, while total is stated as 8 and Question 5 is unweighted. In the companion paper, Q5 is marked as a qualitative extension/application item and the summative criterion judgement is holistic; confirm any local numeric weighting before use.',
      'The screening example “99% accurate” is insufficient by itself to determine a posterior probability. This programme states prevalence, sensitivity and specificity separately. The Week 3 worked screening check is illustrative and uses expected fractional counts.',
      'The source expected-value example interprets a €2 prize after a €1 stake as a net outcome of +€1 on a six and −€1 otherwise; this interpretation is stated explicitly to avoid ambiguity between gross payout and net return.',
      'No class data, dates, academic year, actual resources or student results have been invented. Context figures labelled illustrative are invented teaching examples, not real medical or operator claims.'
    ]))

# ---------------- Build Teacher Guide ----------------
def build_teacher():
    items=[('Unit Plan analysis & map','analysis'),('Week 1 · Making chance countable','w1'),('Week 2 · Systems of chance','w2'),('Week 3 · Justified decisions','w3'),('Teacher answers','teacher-answers'),('Student revision answer key','revision-key'),('Monitoring and adaptation','monitoring')]
    doc,story=begin_doc(os.path.join(OUT,'MYP5_Mathematics_Professional_Teachers_Guide.pdf'),'TEACHER’S GUIDE','MYP 5 Mathematics','Teaching, Learning, Assessment & eAssessment Preparation Programme','Professional Teacher’s Guide',items)
    add_curriculum_analysis(story)
    for w in weeks: add_teacher_week(story,w)
    add_assessment_solutions(story); add_monitoring(story)
    doc.build(story)

# ---------------- Student Booklet ----------------
def student_notes(story,w):
    story.append(PageBreak()); add_section(story,f"Week {w['n']} · {w['title']}",f"sw{w['n']}",1)
    story.append(P(f'<b>Focus:</b> {w["focus"]}'))
    story.append(P('<b>Learning objectives.</b> '+ '; '.join(w['obj'])))
    if w['n']==1:
        story.append(H('1. Outcomes, events and sample spaces',2))
        story.append(P('A <b>random experiment</b> has an outcome that is not known in advance, although its possible outcomes can be described. An <b>outcome</b> is one possible result. A <b>sample space</b>, written S, is the complete set of possible outcomes. An <b>event</b> is a subset of S. A model must list outcomes at the right level of detail; elementary outcomes must be equally likely before the simple counting ratio can be used.'))
        add_math(story,r'P(A)=\frac{n(A)}{n(S)}\quad\text{when all elementary outcomes are equally likely}',14)
        story.append(P('<b>Worked example 1 · Two coins.</b> The ordered sample space is S={HH, HT, TH, TT}. The event “exactly one head” is A={HT,TH}. Thus n(A)=2 and n(S)=4. HT and TH are different ordered outcomes because the first and second toss are distinguishable.'))
        add_math(story,r'P(A)=\frac{n(A)}{n(S)}=\frac{2}{4}=\frac{1}{2}=0.5=50\%',13)
        story.append(P('<b>Worked example 2 · Sum of two dice.</b> There are 6×6=36 equally likely ordered pairs (i,j), where i,j∈{1,2,3,4,5,6}. A sum of 7 occurs for (1,6),(2,5),(3,4),(4,3),(5,2),(6,1). Therefore the probability is one sixth. The possible sums 2,…,12 are not equally likely; the elementary ordered pairs are.'))
        dicegrid=grid(['Die 1 \\ Die 2','1','2','3','4','5','6'],[[str(i)]+[str(i+j) for j in range(1,7)] for i in range(1,7)],[27*mm]+[24.5*mm]*6)
        for i in range(1,7):
            j=7-i; dicegrid.setStyle(TableStyle([('BACKGROUND',(j,i),(j,i),MINT),('TEXTCOLOR',(j,i),(j,i),TEAL)]))
        story.append(dicegrid)
        story.append(P('The six tinted cells are the ordered outcomes whose sum is 7; each of the 36 cells has equal probability.'))
        story.append(H('2. Complement and probability scale',2))
        story.append(P('The <b>complement</b> A′ is the event that A does not occur. A and A′ are disjoint and together include every outcome. Probability is between 0 and 1 inclusive; an impossible event has probability 0 and a certain event has probability 1.'))
        add_math(story,r'P(A\prime)=1-P(A),\qquad 0\leq P(A)\leq 1',14)
        story.append(P('<b>Worked example 3.</b> If the probability that a bus is late is 0.18, the complement is the probability of being on time, provided the categories are exhaustive.'))
        add_math(story,r'P(L^\prime)=1-0.18=0.82=82\%',13)
        story.append(H('3. Theoretical probability, simulation and relative frequency',2))
        story.append(P('A <b>theoretical probability</b> is calculated from a model of outcomes. An <b>experimental probability</b> is estimated from observed trials. If event A occurs r times in N trials, its relative frequency is r/N. Repeated trials often make relative frequency more informative about the model probability, but a finite run can vary and does not guarantee a particular next outcome.'))
        add_math(story,r'\text{relative frequency of }A=\frac{r}{N}',13)
        story.append(P('<b>Worked example 4.</b> A spinner lands on blue 37 times in 80 spins. The relative frequency is 37 divided by 80, or 46.25%. If the spinner model predicts P(blue)=one half, the difference is evidence to discuss, not proof by itself that the spinner is unfair. Check the number of trials, physical construction and recording method.'))
        add_math(story,r'\frac{37}{80}=0.4625=46.25\%',13)
        story.append(callout('Important observation','A streak does not make an independent fair event “due”. For a fair coin, the next toss still has probability 1/2 of heads, regardless of past tosses.'))
    elif w['n']==2:
        story.append(H('4. Combining events: union and intersection',2))
        story.append(P('A∪B means “A or B or both”; A∩B means “A and B”. Events are <b>mutually exclusive</b> if they cannot occur together, so A∩B=∅. In the general case, adding P(A) and P(B) counts the overlap twice.'))
        add_math(story,r'P(A\cup B)=P(A)+P(B)-P(A\cap B)',14)
        add_math(story,r'\text{If A and B are mutually exclusive: }P(A\cup B)=P(A)+P(B)',12)
        story.append(P('<b>Worked example 5.</b> In a group, P(A)=0.50, P(B)=0.40 and P(A∩B)=0.15. The overlap must be subtracted once because it appeared in both P(A) and P(B).'))
        add_math(story,r'P(A\cup B)=0.50+0.40-0.15=0.75',13)
        story.append(VennDiagram())
        story.append(H('5. Independence and multiplication',2))
        story.append(P('Events A and B are <b>independent</b> when knowing that one occurred does not change the probability of the other. For independent events the probability that both occur is the product. Mutually exclusive and independent are different ideas: if both mutually exclusive events have positive probability, they are not independent.'))
        add_math(story,r'P(A\cap B)=P(A)P(B)\quad\text{for independent A and B}',14)
        story.append(P('<b>Worked example 6 · with replacement.</b> A bag has 3 red and 2 blue counters. Draw one, replace it, then draw again. Replacing restores the same probabilities, so the draws are independent in this model.'))
        add_math(story,r'P(RR)=\frac{3}{5}\times\frac{3}{5}=\frac{9}{25}',13)
        story.append(TreeDiagram())
        story.append(P('<b>Worked example 7 · without replacement.</b> Draw two cards from a standard deck without replacement. The deck composition changes after the first draw, so update the second probability.'))
        add_math(story,r'P(H_1\cap H_2)=\frac{13}{52}\times\frac{12}{51}=\frac{1}{17}',13)
        story.append(H('6. Tree diagrams and two-way tables',2))
        story.append(P('A tree shows stages. Multiply probabilities along a path to represent “and”; add probabilities of disjoint paths that meet the event. A two-way table organises counts for two categorical events. Label totals before computing a probability.'))
        story.append(H('7. Conditional probability',2))
        story.append(P('P(A|B) is the probability of A <b>given that</b> B has occurred. The condition restricts the reference group to B. Therefore its denominator is P(B), not P(A).'))
        add_math(story,r'P(A\mid B)=\frac{P(A\cap B)}{P(B)}\quad\text{provided }P(B)>0',14)
        story.append(P('<b>Worked example 8 · screening and base rate.</b> Suppose 1% of 1,000 people have a condition. A test detects 95% of those affected (sensitivity 95%) and correctly gives a negative result to 95% of those unaffected (specificity 95%). The expected counts are shown below. These are illustrative data, not medical advice.'))
        story.append(grid(['','Positive','Negative','Total'],[['Condition present','9.5','0.5','10'],['Condition absent','49.5','940.5','990'],['Total','59','941','1,000']],[39*mm,37*mm,37*mm,37*mm]))
        add_math(story,r'P(C\mid +)=\frac{9.5}{59}\approx0.161=16.1\%',12)
        story.append(P('Here C denotes “has the condition” and + denotes “test is positive”. The table gives expected counts, so fractional people are model averages rather than literal observed counts. By contrast, P(positive|condition)=95%. Reversing the condition changes the denominator: the first probability uses all positive results, while the second uses all people who have the condition.'))
    else:
        story.append(H('8. Expected value and fairness',2))
        story.append(P('The <b>expected value</b> of a discrete outcome X is the probability-weighted mean of all possible values. For a game, define whether X is the gross payout or the net gain after the stake. A fair game to a player is often modelled by zero expected net gain, although real decisions may also depend on enjoyment, risk tolerance and non-monetary costs.'))
        add_math(story,r'E(X)=\sum_{i=1}^{n}x_iP(X=x_i)',14)
        story.append(P('<b>Worked example 9 · die game.</b> A player pays €1. On a six, the player receives €2 gross; otherwise there is no prize. The net outcomes are +€1 and −€1. The expected net return is negative; over many comparable plays the organiser has an advantage, although one play can still win.'))
        add_math(story,r'E(X)=\frac{1}{6}(1)+\frac{5}{6}(-1)=-\frac{2}{3}\text{ euro}',13)
        story.append(P('<b>Worked example 10 · designing fairness.</b> A game has a one-quarter chance of winning a prize x and a three-quarter chance of losing the €2 entry fee. Net outcomes are x−2 and −2. For a fair expected net return, solve the weighted-mean equation below.'))
        add_math(story,r'\frac{1}{4}(x-2)+\frac{3}{4}(-2)=0\quad\Longrightarrow\quad x=8\text{ euros}',12)
        story.append(P('The model assumes the stated probabilities and no other costs.'))
        story.append(H('9. Risk literacy and responsible interpretation',2))
        story.append(P('A <b>base rate</b> is the prevalence of an event in the reference population. A test’s sensitivity and specificity are not the same as the probability that a person with a positive result has the condition. Report absolute frequencies when possible, identify the denominator, and distinguish relative change from absolute change. A mathematical model supports questions and decisions; it does not replace professional medical advice.'))
        story.append(H('10. Writing a complete justification',2))
        story.append(P('<b>Use this structure:</b> (1) define events and relevant data; (2) name the model or rule; (3) substitute values and show exact working; (4) interpret the result in the stated context; (5) state an assumption or limitation when the conclusion depends on one.'))
    story.append(H('Practice and independent study',2))
    practice={1:[
      '1. A fair 8-sided die is labelled 1–8. Find P(prime) and P(not a multiple of 3).',
      '2. A fair coin is tossed three times. List the sample space systematically and find P(exactly two heads).',
      '3. Two fair dice are rolled. Find P(the absolute difference is 2). Explain why ordered pairs are used.',
      '4. P(a student cycles to school)=0.27. Find the probability that the student does not cycle.',
      '5. A trial produced 42 successes in 70 attempts. Calculate relative frequency and state one limitation of the estimate.',
      '6. Error analysis: “Two dice have 11 possible sums, so P(sum 7)=1/11.” Identify and correct the error.',
      '7. A bag has 4 green and 6 yellow counters. One counter is selected at random. Find P(green), P(yellow) and verify they sum to 1.',
      '8. A class pools 240 coin tosses and obtains 131 heads. Compare the relative frequency with 1/2; explain why the difference does not disprove fairness.'
    ],2:[
      '1. P(A)=0.58, P(B)=0.31, P(A∩B)=0.16. Find P(A∪B).',
      '2. In a survey of 40 learners, 22 study French, 17 study Spanish and 8 study both. Find how many study at least one language and neither.',
      '3. A fair coin and fair die are used. Find P(heads and an even number). State why multiplication is valid.',
      '4. Two counters are drawn without replacement from a bag of 5 red and 3 blue. Find P(both red).',
      '5. A table shows 72 of 90 bus users arrive on time. Find P(on time|bus user) and explain the denominator.',
      '6. In a group of 500, 40 have a condition. A test is positive for 36 affected people and 46 unaffected people. Find P(condition|positive).',
      '7. Explain why two positive-probability mutually exclusive events cannot be independent.',
      '8. A standard deck is shuffled. Find P(king then queen) without replacement; then with replacement.',
      '9. Error analysis: “P(A|B)=P(A∩B)/P(A), because A is the event asked for.” Correct the reasoning and notation.'
    ],3:[
      '1. A game costs €2. A fair die gives a €7 gross prize on a six; otherwise no prize. Find expected net gain and interpret.',
      '2. A raffle has 500 equally likely tickets. One ticket costs €3; the prize is €900. Find expected net value per ticket and comment on fairness to a player.',
      '3. In 2,000 people, prevalence is 2%; sensitivity 90%, specificity 96%. Estimate P(condition|positive) using expected counts.',
      '4. A safety message says “risk doubles from 1 in 10,000 to 2 in 10,000.” State the absolute increase and relative increase, and explain why both matter.',
      '5. Design a game with two outcomes and a stated entry fee whose expected net value is zero. Show the model and one limitation.',
      '6. Timed challenge (8 min): A spinner has 4 equal sectors, one awards €5 and three award nothing; entry costs €1. Calculate the expected net value and make a recommendation to a school-fair committee.'
    ]}[w['n']]
    for q in practice: story.append(P(q))
    story.append(callout('Revision checkpoint', 'Can you identify the sample space, name the event, choose a valid rule, show exact working and interpret the answer without overclaiming?'))

def build_student():
    items=[('How to use this booklet','use'),('Week 1 · Making chance countable','sw1'),('Week 2 · Systems of chance','sw2'),('Week 3 · Justified decisions','sw3'),('Unit revision and formula sheet','revision'),('Glossary and eAssessment practice','glossary')]
    doc,story=begin_doc(os.path.join(OUT,'MYP5_Mathematics_Student_Learning_Revision_Booklet.pdf'),'STUDENT LEARNING & REVISION','MYP 5 Mathematics','Student Learning & Revision Booklet','Student Learning & Revision Booklet',items)
    story.append(PageBreak()); add_section(story,'How to use this booklet','use',1)
    story.append(P('This booklet follows the attached Unit 2 sequence: Chance & Certainty: Probability, taught across three weeks and approximately 12 periods. It is a unit resource, not a full-year MYP5 syllabus. Keep a dated record of practice, questions and investigation evidence.'))
    story.append(H('Unit roadmap',2)); story.append(grid(['Week','Core focus','What you should be able to do'],[[f"Week {w['n']}",w['title'], '; '.join(w['obj'])] for w in weeks],[20*mm,43*mm,111*mm]))
    story.append(H('Inquiry',2)); story.append(P('<b>Key concept:</b> Logic. <b>Related concepts:</b> Systems and Justification. <b>Global context:</b> Identities and relationships, with attention to agency, independence and well-being.'))
    story.append(P('<b>Statement of inquiry:</b> “Logic applied to systems, through justification, develops personal efficacy and agency that shape attitudes, motivations and independent decisions about identity, relationships and well-being.”'))
    story.append(P('<b>Factual:</b> How is conditional probability calculated? <b>Conceptual:</b> How does logical justification of systems build personal agency? <b>Debatable:</b> Should probabilistic reasoning determine attitudes toward personal identity and relationships?'))
    story.append(P('The examples and practice questions here are original learning materials, not official IB eAssessment questions. Use them to practise the reasoning, communication and application expected in MYP5 mathematics.'))
    for w in weeks: student_notes(story,w)
    story.append(PageBreak()); add_section(story,'Unit revision and formula sheet','revision',1)
    story.append(H('Essential knowledge',2)); story.extend(bullets([
      'A probability model begins with a complete sample space. Use a counting ratio only when the elementary outcomes are equally likely.',
      'The complement is a useful strategy for “not A” and “at least one” events.',
      'For an overlapping union, subtract the intersection once. For independent events, multiply probabilities for an intersection.',
      'With no replacement, update the second-stage probability. For conditional probability, the given event determines the reference group.',
      'Expected value is a weighted mean. Define net outcomes, including stake and payout, before calculating.',
      'A result should be interpreted in context and checked against assumptions, limitations and the scale of the evidence.'
    ]))
    story.append(H('Formula sheet',2))
    formulas=[(r'P(A)=\frac{n(A)}{n(S)}','Equally likely elementary outcomes'),(r'P(A\prime)=1-P(A)','Complement'),(r'P(A\cup B)=P(A)+P(B)-P(A\cap B)','Addition rule'),(r'P(A\cap B)=P(A)P(B)','Independent events'),(r'P(A\mid B)=\frac{P(A\cap B)}{P(B)}','Conditional probability, P(B)>0'),(r'E(X)=\sum_{i=1}^{n}x_iP(X=x_i)','Expected value')]
    for expr,label in formulas:
        story.append(P('<b>'+label+'</b>','BodyX')); add_math(story,expr,13)
    story.append(H('Mixed revision problems',2))
    mixed=['1. Two fair dice are rolled. Find P(sum is at least 10) using an ordered sample space.','2. P(A)=0.4, P(B)=0.5, and A and B are independent. Find P(A∩B) and P(A∪B).','3. A bag contains 4 red and 6 blue counters. Two are drawn without replacement. Find P(one red and one blue) in either order.','4. A condition has prevalence 0.5%. A test has 90% sensitivity and 98% specificity. Estimate P(condition|positive) in a population of 10,000.','5. Explain the difference between a theoretical probability and a relative frequency; include a numerical example.','6. A game has outcomes +€4 with probability 0.2 and −€1 with probability 0.8. Find E(X). Is the game fair by the expected-value definition?','7. Create a two-way table for a suitable context and write a conditional probability that reverses direction. Explain the denominators.']
    for q in mixed: story.append(P(q))
    story.append(H('eAssessment-style timed practice · 20 minutes',2))
    story.append(P('These original items develop MYP5 eAssessment readiness and are not official IB questions. Show calculations and reasoning; calculator use should follow your school’s instructions.'))
    timed=[
      'A fair spinner has 5 equal sectors numbered 1–5. It is spun twice. (a) List a systematic representation of the sample space. (b) Find the probability the sum is 6. (c) Explain why 6 is not one of only five equally likely sums. [6 marks]',
      'In a group, 60% use a school bus, 75% arrive before 8:00, and 50% both use the bus and arrive before 8:00. Find P(before 8:00|bus) and interpret. [3 marks]',
      'A fundraising game costs €1.50. A fair die gives a €6 gross prize on a six; otherwise there is no prize. Calculate expected net gain and advise the committee whether it is fair to the player in the long run. State one assumption. [5 marks]',
      'A screening scenario has prevalence 2%, sensitivity 90% and specificity 95%. Use a population of 1,000 to estimate the probability that a person with a positive result has the condition. Explain why “90% sensitive” is not the same probability. [6 marks]']
    for q in timed: story.append(P(q))
    story.append(PageBreak()); add_section(story,'Glossary and communication checklist','glossary',1)
    terms=[['Outcome','One possible result of a random experiment.'],['Event','A set of outcomes.'],['Sample space','The complete set S of possible outcomes in a model.'],['Complement','A′: the event that A does not occur.'],['Mutually exclusive','Events that cannot happen together.'],['Independent','Events for which knowing one occurred does not change the probability of the other.'],['Conditional probability','Probability of an event under a stated condition; the condition defines the reference group.'],['Relative frequency','Observed number of occurrences divided by total trials.'],['Expected value','Probability-weighted average outcome.'],['Base rate','Prevalence of an event in a stated population.'],['Sensitivity / specificity','Proportion of affected people testing positive / unaffected people testing negative.'],['Assumption / limitation','A condition taken as true in a model / a boundary on what conclusions the model supports.']]
    story.append(grid(['Term','Meaning'],terms,[43*mm,131*mm]))
    story.append(H('Before you submit mathematical work',2)); story.extend(bullets(['Have I defined events and stated the relevant sample space or reference group?','Have I chosen a rule that matches “or”, “and”, “given that”, replacement and independence?','Have I shown substitution and used accurate notation?','Does my answer lie between 0 and 1 when it is a probability?','Have I interpreted the result in context and stated relevant assumptions or limitations?']))
    doc.build(story)

# ---------------- Assessment Pack -----------------
def test_paper(story,title,subtitle,questions):
    story.append(PageBreak()); add_section(story,title,level=1); story.append(P(subtitle))
    for q in questions: story.append(P(q))

def build_assessment():
    items=[('Assessment overview and criteria','ao'),('Diagnostic and formative assessments','formative'),('Component 1 · Criterion A','component1'),('Component 2 · Fair Game Investigation','component2'),('Timed mixed practice','timed'),('Complete answer keys and marking guidance','keys'),('Criterion and monitoring tools','rubrics')]
    doc,story=begin_doc(os.path.join(OUT,'MYP5_Mathematics_Assessment_eAssessment_Practice_Pack.pdf'),'ASSESSMENT & eASSESSMENT PRACTICE PACK','MYP 5 Mathematics','Assessment & eAssessment Practice Pack','Assessment & eAssessment Practice Pack',items)
    story.append(PageBreak()); add_section(story,'Assessment overview and criteria','ao',1)
    story.append(P('All assessment items in this pack are original and locally adaptable. They are not official IB examination questions. Use the school’s current assessment policy, inclusion plan and approved criterion descriptors. Raw marks are evidence; do not convert them mechanically into MYP achievement levels.'))
    story.append(grid(['Unit week','Assessment evidence','Criteria / strands','Suggested use'],[
      ['Week 1','Diagnostic quiz; W1 formative check; simulation record / exit ticket','A(i–iii); B(ii); C(i)','Diagnostic is ungraded; 15-mark check for feedback.'],
      ['Week 2','W2 formative check; independence claim–evidence–justification; 15-min quiz','A(i–iii); B(ii,iii); C(i,iv); D(i,ii)','Use item analysis to choose Week 3 retrieval.'],
      ['Week 3','Expected-value formative; Component 1; Fair Game Investigation','A(i–iii); B(ii,iii); C(i,iv); D(i,ii,v)','Source plan proposes Component 1 and Component 2 summatives.'],
      ['Revision','20-minute mixed timed set; final 45-minute assessment','A–D as indicated per item','Original eAssessment readiness practice; not official IB items.']],[19*mm,56*mm,43*mm,56*mm]))
    story.append(H('Criterion alignment',2))
    story.append(grid(['Criterion','Evidence in this unit'],[
      ['A · Knowing and understanding (i,ii,iii)','Select and apply probability rules correctly in familiar and unfamiliar questions; solve contextual problems.'],
      ['B · Investigating patterns (ii,iii)','Describe a general rule consistent with findings; verify and justify it through sample-space reasoning and simulation evidence.'],
      ['C · Communicating (i,iv)','Use accurate probability notation and terminology; present complete, coherent and concise reasoning.'],
      ['D · Applying mathematics in real-life contexts (i,ii,v)','Identify relevant context, select a suitable model, and justify whether the conclusion makes sense, including assumptions/limitations.']],[45*mm,129*mm]))
    story.append(PageBreak()); add_section(story,'Diagnostic and formative assessments','formative',1)
    story.append(H('Diagnostic · Week 1, P1 (10 marks; 10 minutes)',2))
    story.append(P('Use results to plan fluency starters and flexible pairings. It is not a summative score.'))
    dqs=['1. Write 3/4 as a decimal and percentage. [1]','2. Write 0.35 as a percentage. [1]','3. A fair six-sided die is rolled. Find P(rolling 5). [1]','4. List the sample space for one fair coin toss. [1]','5. Are the two outcomes of a fair coin equally likely? Explain briefly. [1]','6. A bag has 2 red and 3 blue counters. Find P(red). [1]','7. If P(A)=0.62, find P(A′). [1]','8. What does A∩B mean in words? [1]','9. A fair coin has landed heads five times. What is P(heads on the next toss? [1]','10. State one reason a sample space must be complete. [1]']
    for q in dqs: story.append(P(q))
    story.append(H('A1 · Week 1 formative assessment · 15 marks / 20 minutes',2))
    story.append(P('Criteria: A(i–iii), B(ii), C(i). Show working and label outcomes.'))
    w1qs=['1. A fair six-sided die is rolled. Write S and find P(even) and P(prime). [3]','2. Two fair coins are tossed. List the sample space and find P(exactly one head). [3]','3. Two fair dice are rolled. Find P(sum 7). Explain why the ordered-pair model is required. [3]','4. P(rain)=0.30. Find P(no rain) and state the rule used. [2]','5. In 50 trials an event occurred 28 times. Find the relative frequency and give one careful interpretation. [2]','6. A learner says a fair coin is “due” to land heads after five tails. Explain why the claim is not justified. [2]']
    for q in w1qs: story.append(P(q))
    story.append(H('A2 · Week 2 formative assessment · 15 marks / 15 minutes',2))
    story.append(P('Weekly quiz aligned to Criterion A(i–iii), as specified in the source planner. Collect the independence investigation claim–evidence–justification row separately for B/C feedback.'))
    w2qs=['1. P(A)=0.60, P(B)=0.35 and P(A∩B)=0.20. Calculate P(A∪B). [2]','2. Can two positive-probability events be both mutually exclusive and independent? State the test that supports your answer. [2]','3. Two cards are drawn from a standard 52-card deck. Find P(both hearts) (a) with replacement and (b) without replacement. [3]','4. Of 200 students who walk to school, 150 arrive on time. Find P(on time|walk). [3]','5. State why P(A|B) and P(B|A) may differ, referring to their denominators. [2]','6. A fair coin and fair die are used once. Find P(tails and a number greater than 4). [3]']
    for q in w2qs: story.append(P(q))
    story.append(H('A3 · Week 3 formative check · 11 marks / 15 minutes',2))
    story.append(P('Criteria: A(i–iii), C(i,iv), D(i,ii,v). All numerical contexts below are illustrative.'))
    w3qs=['1. A game costs €1. A player receives €2 gross if a fair die shows six, otherwise nothing. Find expected net gain and interpret. [4]','2. Prevalence is 1%; sensitivity is 95%; specificity is 95%. In 1,000 people, estimate P(condition|positive). [5]','3. Give two limitations of using expected value to predict one play of a game. [2]']
    for q in w3qs: story.append(P(q))
    story.append(PageBreak()); add_section(story,'Component 1 · Probability Systems Check','component1',1)
    story.append(P('<b>Source-plan alignment:</b> in-class individual supervised 45-minute check; calculator permitted. The source describes five questions but weights only Q1–Q4 for a total of 8 marks. To preserve that source weighting without fabricating a mark allocation for Q5, this paper marks Q1–Q4 out of 8 and treats Q5 as an unweighted application prompt to inform holistic Criterion A judgement. Confirm local practice before use.'))
    story.append(P('<b>Question 1 [2].</b> A fair 8-sided die is numbered 1–8. Write the sample space and calculate P(prime number) and P(not a multiple of 3).'))
    story.append(P('<b>Question 2 [2].</b> P(chess)=0.45, P(draughts)=0.30, P(both)=0.12. Calculate P(chess or draughts). Explain why the intersection is subtracted.'))
    story.append(P('<b>Question 3 [2].</b> Two cards are drawn from a standard 52-card pack. Calculate P(both hearts) (a) with replacement, (b) without replacement.'))
    story.append(P('<b>Question 4 [2].</b> In a table of 200 students who walk to school, 150 arrive on time. Calculate P(on time|walk) and interpret in context.'))
    story.append(P('<b>Question 5 · unfamiliar application prompt (unweighted extension).</b> A stall charges €1 to play and pays €2 gross when a fair die shows six. Model the net outcomes, find expected net return, and evaluate the statement “on average, you cannot lose.”'))
    story.append(H('Component 2 · The Fair Game Investigation',1,'component2'))
    story.append(P('<b>Task brief (600–900 words, plus diagrams/tables/calculations).</b> You are an independent mathematical consultant for a school fair or community fundraiser. Choose a simple game of chance or small lottery and advise the organising committee whether its rules are fair to players, organisers or both, and how the game might be improved. Gambling is analysed as a mathematical system; students are not required to wager, spend money or promote gambling.'))
    story.append(H('Required evidence and submission',2))
    story.extend(bullets(['State the question investigated and why it matters.','Construct the theoretical model: define outcomes, sample space, winning/losing events and probabilities.','Calculate expected net return to a player and identify whether the organiser has an expected advantage.','Run and record at least 100 trials (pooled trials may be agreed); present relative frequencies and compare with theory.','State the general rule/model, verify it using counting, probability rules or a reasoned comparison with data, and discuss limits of simulation.','Make a recommendation supported by mathematics; identify assumptions and limitations.','Submit report, dated investigation journal, raw trial data, sources and short declaration of help. Optional: a three-minute briefing.']))
    story.append(H('Investigation structure / suggested headings',2))
    story.append(grid(['Section','Questions to answer'],[['1 · Question and context','What is at stake? What are the rules and possible net outcomes?'],['2 · Mathematical model','Is the sample space complete? Are outcomes equally likely? What are the probabilities and expected value?'],['3 · Evidence','How were trials conducted and recorded? How does relative frequency compare with theory?'],['4 · Generalisation and justification','What rule/pattern is supported? Why should it hold? What can the simulation not establish?'],['5 · Recommendation','Is the game fair under the stated definition? What change is proposed? Which assumptions matter?']],[46*mm,128*mm]))
    story.append(H('Task-specific assessment guidance (8 levels per criterion)',2))
    rubric=[['B(ii,iii)','7–8: precise general rule, consistent evidence, verified/justified and limitations addressed. 5–6: accurate rule and verification; partial justification. 3–4: supported prediction; limited verification. 1–2: tentative prediction with substantial support. 0: no descriptor met.'],['C(i,iv)','7–8: consistent notation; complete, coherent, concise line of reasoning and logical report. 5–6: generally appropriate language and coherent argument, with a gap. 3–4: some appropriate notation; partial reasoning/organisation. 1–2: fragmented reasoning, claims largely asserted. 0: no descriptor met.'],['D(i,ii,v)','7–8: identifies relevant elements, selects/applies a suitable strategy, fully justifies contextual sense with assumptions/limits. 5–6: relevant model and reasonable justification; limits brief. 3–4: adequate strategy, superficial contextual comment. 1–2: limited identification/application and little sense-check. 0: no descriptor met.']]
    story.append(grid(['Criterion','Task-specific indicators (guide, not a replacement for official descriptors)'],rubric,[31*mm,143*mm]))
    story.append(PageBreak()); add_section(story,'Timed mixed practice · original eAssessment preparation','timed',1)
    story.append(P('<b>45 minutes · 30 marks · individual practice.</b> These are original tasks, not official IB questions. Show clear working. Suggested conditions: calculator permitted only if consistent with the school’s eAssessment preparation policy. Items deliberately progress from familiar to less familiar contexts.'))
    tqs=[
      ('1 · Sample space [5]','A fair 4-sided spinner numbered 1–4 is spun twice. (a) Describe a complete sample space. (b) Find P(sum is 5). (c) Find P(the same number occurs twice).'),
      ('2 · Union / independence [5]','In a group, P(A)=0.52, P(B)=0.38 and P(A∩B)=0.19. (a) Find P(A∪B). (b) Determine whether A and B are independent, showing a test.'),
      ('3 · Conditional data [5]','A two-way table has: 64 bus users arrive before 8:00; 16 bus users arrive later; 24 non-bus users arrive before 8:00; 16 non-bus users arrive later. (a) Find P(before 8:00|bus). (b) Find P(bus|before 8:00). Explain why these differ.'),
      ('4 · Model and expected value [7]','A school-fair game costs €2. A fair die gives a gross prize of €8 on a six; otherwise it gives no prize. (a) Find expected net gain to a player. (b) Find the expected organiser gain per play. (c) Recommend whether the rule is fair to the player in the long run and state two assumptions.'),
      ('5 · Base rate and explanation [8]','A screening model applies to 5,000 people. Prevalence is 2%, sensitivity is 90%, and specificity is 96%. (a) Estimate true positives, false positives and total positive tests. (b) Estimate P(condition|positive). (c) Explain in context why sensitivity is not this conditional probability. (d) State one limitation of the model.')]
    for title,q in tqs: story.append(P(f'<b>{title}</b> {q}'))
    story.append(H('Final end-of-unit assessment · 45 minutes',2))
    story.append(P('Optional department assessment, 32 marks. It samples A, C and D directly; use the investigation as evidence for B and extended C/D.'))
    finalqs=['1. A fair 6-sided die is rolled twice. Find P(at least one six) using a complement. [4]','2. P(A)=0.4, P(B)=0.5, and P(A∩B)=0.2. Find P(A∪B). Test whether the events are independent. [5]','3. A bag contains 4 red and 6 blue counters. Two are drawn without replacement. Find P(one red and one blue) in either order. [5]','4. In a group of 300, 90 use a library app; 72 of those use it weekly. Find P(weekly|app user). Interpret the denominator. [4]','5. A game costs €1.50. A fair 4-section spinner gives a €5 gross prize on one section and no prize otherwise. Find expected net gain. Evaluate fairness and state one limitation. [6]','6. A screening model has prevalence 1%, sensitivity 90% and specificity 95%. Use 10,000 people to estimate P(condition|positive). Explain why reversing the conditional changes the answer. [8]']
    for q in finalqs: story.append(P(q))
    story.append(PageBreak()); add_section(story,'Complete answer keys and marking guidance','keys',1)
    story.append(H('Diagnostic key',2)); story.append(P('1) 0.75, 75%. 2) 35%. 3) 1/6. 4) {H,T}. 5) Yes, each 1/2. 6) 2/5. 7) 0.38. 8) Both A and B occur. 9) 1/2, independence. 10) An omission or duplicate changes event counts and invalidates the model.'))
    story.append(H('Week 1 check key',2)); story.append(P('1) S={1,2,3,4,5,6}; even 3/6=1/2; prime {2,3,5}, 3/6=1/2. 2) {HH,HT,TH,TT}; exactly one head has 2 outcomes, probability 1/2. 3) 6 ordered pairs out of 36, probability 1/6; ordered pairs are equally likely elementary outcomes. 4) 1−0.30=0.70, complement. 5) 28/50=0.56=56%; it is a finite-run estimate, not a guaranteed future result. 6) Each fair toss is independent, so next-head probability remains 1/2. Award method and interpretation marks as indicated.'))
    story.append(H('Week 2 check key',2)); story.append(P('1) 0.60+0.35−0.20=0.75. 2) No: disjoint positive-probability events have P(A∩B)=0 but P(A)P(B)>0. 3) With replacement: 13/52×13/52=1/16. Without: 13/52×12/51=1/17. 4) 150/200=0.75; denominator is walkers. 5) P(A|B)=P(A∩B)/P(B), P(B|A)=P(A∩B)/P(A), with different denominators. 6) P(tails)=1/2 and P(die>4)=2/6=1/3; independent devices so probability=1/6.'))
    story.append(H('Week 3 check key',2)); story.append(P('1) Net +€1 with probability 1/6, −€1 with probability 5/6; E=1/6−5/6=−2/3 euro. 2) Expected true positives 9.5; false positives 49.5; total positives 59; posterior 9.5/59≈16.1%. 3) Expected value is a long-run mean, not an individual prediction; outcome variability, model assumptions and number of plays matter.'))
    story.append(H('Component 1 key',2)); story.append(P('Q1: S={1,…,8}; primes {2,3,5,7}, so 4/8=1/2. Multiples of 3 are {3,6}; not multiples are 6/8=3/4. Q2: 0.45+0.30−0.12=0.63; overlap is double-counted when adding. Q3: with replacement (13/52)²=1/16; without replacement (13/52)(12/51)=1/17. Q4: 150/200=0.75; 75% of walkers arrive on time. Q5: expected net gain is (1)(1/6)+(−1)(5/6)=−2/3 euro; the claim is false for the player under the stated model, although individual outcomes vary.'))
    story.append(H('Timed mixed practice key',2))
    story.append(P('1) 16 ordered pairs; sum 5: (1,4),(2,3),(3,2),(4,1), so 4/16=1/4; doubles 4/16=1/4. 2) Union=0.52+0.38−0.19=0.71. Product=0.52×0.38=0.1976≠0.19, so not independent (given exact inputs). 3) Bus total 80; early total 88. P(early|bus)=64/80=0.80; P(bus|early)=64/88=8/11≈0.727; denominators differ. 4) Net +€6 with 1/6, −€2 with 5/6; EV=1−10/6=−2/3 euro. Expected organiser gain=+2/3 euro. Assumptions: fair die; one play with no other cost/payout. Not fair to player by zero-EV definition. 5) Affected=100; true positives=90; unaffected=4,900; false positives=4%×4,900=196; positive total=286. Posterior=90/286≈31.5%. Sensitivity is P(positive|condition); posterior is P(condition|positive). Limitation: assumed prevalence and test performance are exact/stable, or sampling uncertainty/representativeness.'))
    story.append(H('Final assessment key',2))
    story.append(P('1) Complement: 1−(5/6)²=1−25/36=11/36. 2) Union=0.4+0.5−0.2=0.7; product=0.2 equals intersection, so independent. 3) Red then blue: (4/10)(6/9)=4/15; blue then red: (6/10)(4/9)=4/15; total 8/15. 4) 72/90=0.8; 90 app users are the restricted denominator. 5) Net +€3.50 with probability 1/4; −€1.50 with probability 3/4. EV=0.875−1.125=−€0.25 per play. It is not fair to the player by zero expected net value; assumes equal sectors and no other costs. 6) Affected=100; true positive=90. Unaffected=9,900; false positive=5%×9,900=495. Total positives=585; posterior=90/585=2/13≈15.4%. Sensitivity is conditioned on having the condition; posterior is conditioned on a positive result.'))
    story.append(H('Marking principles',2)); story.extend(bullets(['Award method credit for a valid model even if a later arithmetic slip occurs; award accuracy separately where marks permit.','Accept equivalent representations: tree, table, systematic list, or algebraic formula when fully labelled and correct.','For Criterion C, look for event definitions, correct notation, stated rule, visible substitution and a contextual conclusion.','For Criterion D, require a sensible interpretation, relevant assumptions and limitations; do not reward an unsupported recommendation.','Determine criterion levels holistically from the applicable official descriptors. This pack’s task-specific indicators support consistency but do not replace the guide.']))
    add_section(story,'Criterion evidence and teacher recording tools','rubrics',1)
    story.append(H('Investigation feedback record',2)); story.append(grid(['Evidence','Record / feedback'],[['Criterion B · general rule and verification',''],['Criterion C · notation and coherent reasoning',''],['Criterion D · context, strategy, sense and limitations',''],['One demonstrated strength',''],['One next step before final submission',''],['Student self-annotation: two changes made','']],[65*mm,109*mm]))
    story.append(H('Weekly item-analysis template',2)); story.append(grid(['Student / group','A select','A apply','A solve','B rule / verify','C reasoning','D context','Next action'],[['','','','','','','',''] for _ in range(8)],[30*mm,18*mm,17*mm,17*mm,27*mm,26*mm,20*mm,19*mm]))
    story.append(P('Use actual evidence only. For confidentiality, store identifiable records according to school policy. Reassess after targeted intervention rather than treating a single item as a fixed measure of ability.'))
    doc.build(story)

if __name__=='__main__':
    build_teacher(); build_student(); build_assessment()
    print('Built PDFs:',*os.listdir(OUT),sep='\n')
