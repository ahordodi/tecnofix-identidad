"""Maqueta el manual Markdown como PDF con fuentes de marca y marcadores."""
from pathlib import Path
from html import escape
import re
import argparse
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak, Image, Table, TableStyle, Preformatted, KeepTogether
from fixie_f13 import BASE

INK=colors.HexColor('#142C3A');PAPER=colors.HexColor('#F7F4ED');ORANGE=colors.HexColor('#F08A25');GRAY=colors.HexColor('#5B6B73')
FONT_DIR=BASE.parent/'TECNOFIX_R05/00_Guia_y_fuentes'


def inline(s):
    s=escape(s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'`(.+?)`',r'<font color="#244453">\1</font>',s)
    return s


class ManualDoc(BaseDocTemplate):
    def afterFlowable(self,flowable):
        if isinstance(flowable,Paragraph) and flowable.style.name=='Chapter':
            key='section-'+str(self.seq.nextf('section'))
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(flowable.getPlainText(),key,0,False)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--source',type=Path,default=BASE/'MANUAL_FIXIE_F13.md');parser.add_argument('--output',type=Path,default=BASE/'MANUAL_FIXIE_F13.pdf');parser.add_argument('--guide',action='store_true');parser.add_argument('--dynamic',action='store_true');args=parser.parse_args()
    version='1.3' if args.dynamic else '1.1';date='11.12.2026' if args.dynamic else '14.11.2026'
    document_title='Guía de movimiento dinámico' if args.dynamic else ('Guía de animación por código' if args.guide else 'Manual de personaje y animación')
    pdfmetrics.registerFont(TTFont('Fixie',str(FONT_DIR/'SpaceGrotesk-400.ttf')))
    pdfmetrics.registerFont(TTFont('FixieBold',str(FONT_DIR/'SpaceGrotesk-700.ttf')))
    pdfmetrics.registerFontFamily('Fixie',normal='Fixie',bold='FixieBold',italic='Fixie',boldItalic='FixieBold')
    body=ParagraphStyle('Body',fontName='Fixie',fontSize=10.2,leading=15.3,textColor=INK,spaceAfter=10)
    chapter=ParagraphStyle('Chapter',parent=body,fontName='FixieBold',fontSize=23,leading=28,spaceAfter=21)
    small=ParagraphStyle('Small',parent=body,fontSize=8.3,leading=11.5,spaceAfter=0,wordWrap='CJK')
    caption=ParagraphStyle('Caption',parent=body,fontSize=8.5,leading=12,textColor=GRAY,alignment=TA_CENTER,spaceAfter=15)
    code=ParagraphStyle('Code',fontName='Courier',fontSize=7.4,leading=11,textColor=INK,backColor=colors.HexColor('#E9E6DF'),borderPadding=10,spaceAfter=15)
    bullet=ParagraphStyle('Bullet',parent=body,leftIndent=12,firstLineIndent=-9,spaceAfter=6)
    doc=ManualDoc(str(args.output),pagesize=A4,leftMargin=43,rightMargin=43,topMargin=62,bottomMargin=49,title='Fixie F13 · '+document_title,author='TECNOFIX',subject='Modelo F13, expresiones, poses, rig frontal y producción de animación')
    frame=Frame(doc.leftMargin,doc.bottomMargin,doc.width,doc.height,id='normal',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
    def page_design(c,d):
        w,h=A4;c.saveState();c.setFillColor(PAPER);c.rect(0,0,w,h,fill=1,stroke=0)
        c.setFillColor(INK);c.setFont('FixieBold',9);c.drawString(43,h-32,'TECNOFIX / FIXIE F13')
        c.setFillColor(ORANGE);c.rect(w-92,h-35,49,4,fill=1,stroke=0)
        c.setStrokeColor(colors.HexColor('#D5D6D1'));c.line(43,35,w-43,35)
        c.setFont('Fixie',8);c.setFillColor(GRAY);c.drawString(43,22,f'{document_title} · v{version} · {date}');c.drawRightString(w-43,22,str(d.page));c.restoreState()
    doc.addPageTemplates(PageTemplate(id='normal',frames=[frame],onPage=page_design))
    cover_title=ParagraphStyle('CoverTitle',parent=chapter,fontSize=48,leading=52,spaceAfter=12)
    cover_sub=ParagraphStyle('CoverSub',parent=body,fontSize=21,leading=27,spaceAfter=18)
    subtitle='Guía de movimiento<br/>dinámico' if args.dynamic else ('Guía de animación<br/>por código' if args.guide else 'Manual de personaje<br/>y animación')
    story=[Spacer(1,17),Paragraph('FIXIE F13',cover_title),Paragraph(subtitle,cover_sub)]
    image=Image(str(BASE/('10_Rig_Dinamico/02_Cuadros/D02_saludo.png' if args.dynamic else '01_Referencia/FIXIE_F13_referencia_frontal.png')));k=min(330/image.imageHeight,310/image.imageWidth);image.drawWidth=image.imageWidth*k;image.drawHeight=image.imageHeight*k;image.hAlign='CENTER';story.append(image)
    description='JavaScript, apoyos por IK, diez acciones de cuerpo completo, tiempos por articulación, transiciones y exportación de video.' if args.dynamic else ('JavaScript, Python, poses, controles, keyframes, curvas, secuencias y exportación de video.' if args.guide else 'Identidad, proporciones, expresiones con ojos y cuerpo, poses, rig frontal, ciclos y guía de producción.')
    story.extend([Spacer(1,20),Paragraph('El compañero técnico de TECNOFIX',ParagraphStyle('CoverClaim',parent=body,fontName='FixieBold',fontSize=16,leading=21)),Paragraph(description,body),Paragraph(f'Modelo elegido: F13 · Robusto<br/>Paquete de animación 2D · Versión {version}',body),PageBreak()])
    lines=args.source.read_text(encoding='utf-8').splitlines()
    start=next(i for i,line in enumerate(lines) if line.startswith('## '));i=start;first=True
    while i<len(lines):
        line=lines[i].strip()
        if not line:i+=1;continue
        if line.startswith('## '):
            if not first:story.append(PageBreak())
            first=False;story.append(Paragraph(inline(line[3:]),chapter));i+=1;continue
        if line.startswith('!['):
            m=re.match(r'!\[(.*?)\]\((.*?)\)',line)
            if m:
                image=Image(str(args.source.parent/m.group(2)));k=min(doc.width/image.imageWidth,480/image.imageHeight);image.drawWidth=image.imageWidth*k;image.drawHeight=image.imageHeight*k;image.hAlign='CENTER';story.extend([Spacer(1,8),image,Spacer(1,6),Paragraph(inline(m.group(1)),caption)])
            i+=1;continue
        if line.startswith('```'):
            i+=1;block=[]
            while i<len(lines) and not lines[i].startswith('```'):block.append(lines[i]);i+=1
            story.append(Preformatted('\n'.join(block),code,maxLineLength=94));i+=1;continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[:\- ]+',c) for c in cells):rows.append([Paragraph(inline(c),small) for c in cells])
                i+=1
            count=len(rows[0]);widths=[doc.width/count]*count
            if count==2:widths=[doc.width*.4,doc.width*.6]
            if count==3:widths=[doc.width*.18,doc.width*.24,doc.width*.58]
            header_style=ParagraphStyle('TableHeader',parent=small,textColor=PAPER,fontName='FixieBold')
            rows[0]=[Paragraph(inline(cell.getPlainText()),header_style) for cell in rows[0]]
            table=Table(rows,colWidths=widths,repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),INK),('TEXTCOLOR',(0,0),(-1,0),PAPER),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,1),(-1,-1),.4,colors.HexColor('#D5D6D1')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#EEEBE4'),PAPER])]))
            story.extend([table,Spacer(1,14)]);continue
        if line.startswith('- ') or re.match(r'^\d+\. ',line):
            marker='• '+line[2:] if line.startswith('- ') else line
            story.append(Paragraph(inline(marker),bullet));i+=1;continue
        paragraph=[line];i+=1
        while i<len(lines) and lines[i].strip() and not lines[i].startswith(('## ','![','|','```','- ')) and not re.match(r'^\d+\. ',lines[i]):paragraph.append(lines[i].strip());i+=1
        story.append(Paragraph(inline(' '.join(paragraph)),body))
    doc.build(story)
    print('PDF creado:',args.output)


if __name__=='__main__':main()
