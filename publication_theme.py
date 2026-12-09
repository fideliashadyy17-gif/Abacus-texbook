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
    def wrap(self, aw, ah): self.w=150*mm; self.h=60*mm; return self.w,self.h
    def draw(self):
        c=self.canv; y=self.h/2+5*mm; r=17*mm; x1=self.w/2-12*mm; x2=self.w/2+12*mm
        c.setStrokeColor(TEAL); c.setLineWidth(1.4); c.setFillColor(MINT)
        c.circle(x1,y,r,stroke=1,fill=0); c.circle(x2,y,r,stroke=1,fill=0)
        c.setFont('DVB',9); c.setFillColor(NAVY); c.drawCentredString(x1-5*mm,y+2*mm,'A only')
        c.drawCentredString((x1+x2)/2,y+2*mm,'A ∩ B')
        c.drawCentredString(x2+5*mm,y+2*mm,'B only')
        c.setFont('DV',7.5); c.setFillColor(GREY); c.drawCentredString(self.w/2,y-r-4*mm,'A ∪ B includes each region once')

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


# Shared editorial theme, PDF page template and maths/diagram flowables.
