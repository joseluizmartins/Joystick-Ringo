from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import mm
from reportlab.platypus import Table, TableStyle, Paragraph
from reportlab.lib.styles import ParagraphStyle
W,H=A4
INK=HexColor('#1f1f1f'); MUT=HexColor('#5f5e5a'); LINE=HexColor('#b4b2a9'); RED=HexColor('#c62828')
NOTEBG=HexColor('#f1efe8'); INFOBG=HexColor('#e6f1fb'); INFOBD=HexColor('#185fa5'); OKBG=HexColor('#eaf3de'); OKBD=HexColor('#3b6d11')
P=ParagraphStyle('p',fontName='Helvetica',fontSize=9.3,leading=12.5,textColor=INK)
PS=ParagraphStyle('ps',parent=P,fontSize=8.4,leading=10.8)
OUT='/mnt/user-data/outputs/Ringo_teclas_especiais_checklist.pdf'
c=canvas.Canvas(OUT,pagesize=A4)
c.setTitle('Ringo R-470 — checklist das teclas especiais'); c.setAuthor('JL Martins / RetroLABS')
M=15*mm; NP=3
BOX='\u2610'

def header(pg):
    c.drawImage('logo_hi.png',M,H-M-11*mm,width=43*mm,height=11*mm,mask='auto',preserveAspectRatio=True,anchor='w')
    c.setFillColor(INK); c.setFont('Helvetica-Bold',15); c.drawRightString(W-M,H-M-4.5*mm,'Ringo R-470 — teclas especiais')
    c.setFont('Helvetica',8.5); c.setFillColor(MUT)
    c.drawRightString(W-M,H-M-9.5*mm,'Checklist de bancada · ref. esquema Ritas 101-C-0011, folha 2/6')
    c.setStrokeColor(INK); c.setLineWidth(1.2); c.line(M,H-M-14*mm,W-M,H-M-14*mm)
    c.setFont('Helvetica',7.5); c.setFillColor(MUT)
    c.drawString(M,10*mm,'JL Martins / RetroLABS · Unidade: ______________________ · Data: ____/____/______'); c.drawRightString(W-M,10*mm,f'página {pg} de {NP}')

def para(txt,x,y,w,st=P):
    p=Paragraph(txt,st); _,h=p.wrap(w,1000); p.drawOn(c,x,y-h); return y-h
def box(x,y,w,txt,bg,bd,st=P,pad=3*mm):
    p=Paragraph(txt,st); _,h=p.wrap(w-2*pad,1000)
    c.setFillColor(bg); c.setStrokeColor(bd); c.setLineWidth(1); c.roundRect(x,y-h-2*pad,w,h+2*pad,2*mm,fill=1,stroke=1)
    p.drawOn(c,x+pad,y-pad-h); return y-h-2*pad
def title(t,y):
    c.setFont('Helvetica-Bold',11.5); c.setFillColor(INK); c.drawString(M,y,t); return y-5*mm
def table(data,x,y,colw,extra=[],fs=8.6,pad=3.2):
    data=[[Paragraph(v,PS) if isinstance(v,str) and v.startswith('<p>') else v for v in r] for r in data]
    t=Table(data,colWidths=colw)
    st=[('FONT',(0,0),(-1,-1),'Helvetica',fs),('FONT',(0,0),(-1,0),'Helvetica-Bold',fs),
        ('BACKGROUND',(0,0),(-1,0),HexColor('#2c2c2a')),('TEXTCOLOR',(0,0),(-1,0),white),
        ('GRID',(0,0),(-1,-1),0.5,LINE),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),pad),('BOTTOMPADDING',(0,0),(-1,-1),pad)]+extra
    t.setStyle(TableStyle(st)); _,h=t.wrap(0,0); t.drawOn(c,x,y-h); return y-h
CB=[('FONT',(0,1),(0,-1),'DejaVuSans',11),('ALIGN',(0,0),(0,-1),'CENTER')]
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('DejaVuSans','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
def check(x,y,txt,w=W-2*M):
    c.setFont('DejaVuSans',11); c.setFillColor(INK); c.drawString(x,y-3.6*mm,BOX)
    return para(txt,x+6*mm,y,w-6*mm)

# ================= PÁGINA 1 =================
header(1)
y=H-M-20*mm
y=box(M,y,W-2*M,'<b>Como funciona:</b> as setas, FUNCTION, DELETE e GRAPHICS não estão na matriz. Cada uma liga uma chave analógica '
 '<b>MC14016</b> (1C ou 1D) que simula a tecla da matriz e, por um OU de diodos (D1 a D7), liga também a chave <b>SHIFT</b> (1D, controle no pino 6). '
 'DELETE, ← e → são ativas em nível <b>baixo</b> e passam pela porta NOR <b>1B (MC14001)</b>; ↑, ↓, GRAPHICS e FUNCTION são ativas em nível '
 '<b>alto</b> (+5 V vindo do pino 2 do J1/J2). <b>Ringo ligado e ponta preta no GND</b>, salvo onde indicado.',INFOBG,INFOBD)
y-=6*mm
y=title('1. Identificar quais teclas falham',y)
y=para('Programa de teste (BASIC do ZX81; palavras-chave por tecla: PRINT = P, AT = FUNCTION+M, CODE = FUNCTION+C, INKEY$ = FUNCTION+I, GOTO = G):',M,y,W-2*M,PS)
y-=2*mm
c.setFillColor(NOTEBG); c.roundRect(M,y-14*mm,90*mm,14*mm,2*mm,fill=1,stroke=0)
c.setFillColor(INK); c.setFont('Courier-Bold',10.5); c.drawString(M+4*mm,y-6*mm,'10 PRINT AT 0,0;CODE INKEY$;"   "'); c.drawString(M+4*mm,y-11*mm,'20 GOTO 10')
y-=18*mm
data=[['','Tecla','Esperado','Resultado / observação'],
 [BOX,'←','CODE 114',''],[BOX,'→','CODE 115',''],[BOX,'↑','CODE 112',''],[BOX,'↓','CODE 113',''],
 [BOX,'DELETE','CODE 119',''],[BOX,'GRAPHICS','CODE 116',''],
 [BOX,'FUNCTION','programa parado: cursor vira F',''],
 [BOX,'SHIFT+5, 6, 7, 8 no teclado','mesmos códigos das setas','se OK: matriz e ROM boas']]
for r in data[1:]: r[1]=r[1]
y=table(data,M,y,[10*mm,48*mm,52*mm,70*mm],CB+[('FONT',(1,1),(1,-1),'DejaVuSans',8.8)],pad=4)
y-=7*mm
y=title('2. Alimentação dos CIs do circuito',y)
data=[['','Ponto','Esperado','Medido'],
 [BOX,'1B (MC14001) pino 14 / pino 7','5 V / 0 V',''],
 [BOX,'1C (MC14016) pino 14 / pino 7','5 V / 0 V',''],
 [BOX,'1D (MC14016) pino 14 / pino 7','5 V / 0 V',''],
 [BOX,'J1/J2 pino 2 (+5 V para as teclas ↑ ↓ GRAPHICS FUNCTION)','5 V','']]
y=table(data,M,y,[10*mm,100*mm,30*mm,40*mm],CB+[('FONT',(1,4),(1,4),'DejaVuSans',8.4)],pad=4)
y-=3*mm
y=para('Faltando alimentação ou terra em um CI, todas as chaves dele param de uma vez. Corrija isso antes de seguir.',M,y,W-2*M,PS)
c.showPage()

# ================= PÁGINA 2 =================
header(2)
y=H-M-20*mm
y=title('3. Sinal da tecla no conector J1/J2',y)
data=[['','Tecla','J1/J2','Repouso','Apertada','Resistor','Medido'],
 [BOX,'DELETE','4','5 V','0 V','R8 pull-up 47k',''],
 [BOX,'←','5','5 V','0 V','R6 pull-up 47k',''],
 [BOX,'→','6','5 V','0 V','R7 pull-up 47k',''],
 [BOX,'↓','8','0 V','5 V','R5 pull-down 47k',''],
 [BOX,'↑','10','0 V','5 V','R4 pull-down 47k',''],
 [BOX,'GRAPHICS','17','0 V','5 V','R3 pull-down 47k',''],
 [BOX,'FUNCTION','15','0 V','5 V','R2 pull-down 47k','']]
y=table(data,M,y,[10*mm,26*mm,16*mm,20*mm,20*mm,42*mm,46*mm],CB+[('FONT',(1,1),(1,-1),'DejaVuSans',8.8),('ALIGN',(2,0),(4,-1),'CENTER')],pad=4)
y-=3*mm
y=para('<b>Se não muda:</b> limpe os contatos do J1/J2 e, com o Ringo <b>desligado</b>, meça o resistor da tecla (47k).',M,y,W-2*M,PS)
y-=7*mm
y=title('4. Porta NOR 1B — MC14001 (só DELETE, ← e →)',y)
data=[['','Tecla','Entradas','Saída','Repouso','Apertada','Medido'],
 [BOX,'DELETE','8 e 9','10','0 V','5 V',''],
 [BOX,'←','1 e 2','3','0 V','5 V',''],
 [BOX,'→','12 e 13','11','0 V','5 V','']]
y=table(data,M,y,[10*mm,26*mm,24*mm,18*mm,20*mm,20*mm,62*mm],CB+[('FONT',(1,1),(1,-1),'DejaVuSans',8.8),('ALIGN',(2,0),(5,-1),'CENTER')],pad=4)
y-=3*mm
y=para('<b>Se a entrada cai para 0 V e a saída não sobe:</b> troque o MC14001 por um <b>CD4001</b>.',M,y,W-2*M,PS)
y-=7*mm
y=title('5. Pinos de controle dos MC14016',y)
data=[['','Tecla','Controle','Repouso','Apertada','Medido'],
 [BOX,'SHIFT (todas as especiais)','1D pino 6','0 V','5 V',''],
 [BOX,'←','1C pino 13','0 V','5 V',''],[BOX,'→','1D pino 5','0 V','5 V',''],
 [BOX,'↑','1C pino 12','0 V','5 V',''],[BOX,'↓','1C pino 5','0 V','5 V',''],
 [BOX,'FUNCTION','1D pino 12','0 V','5 V',''],[BOX,'DELETE','1C pino 6','0 V','5 V',''],
 [BOX,'GRAPHICS','1D pino 13','0 V','5 V','']]
y=table(data,M,y,[10*mm,46*mm,26*mm,20*mm,20*mm,58*mm],CB+[('FONT',(1,1),(1,-1),'DejaVuSans',8.8),('ALIGN',(2,0),(4,-1),'CENTER')],pad=4)
y-=3*mm
y=para('<b>Controle da tecla sobe, mas o 1D pino 6 não:</b> diodo daquela tecla aberto (seção 6). '
 '<b>Os dois sobem e a tecla não funciona:</b> chave interna do MC14016 ruim (seção 7).',M,y,W-2*M,PS)
c.showPage()

# ================= PÁGINA 3 =================
header(3)
y=H-M-20*mm
y=title('6. Diodos do OU (Ringo desligado, multímetro em modo diodo)',y)
data=[['','Tecla','Diodo','Direto','Reverso','Medido'],
 [BOX,'←','D3','0,5–0,7 V','aberto',''],[BOX,'→','D4','0,5–0,7 V','aberto',''],[BOX,'DELETE','D5','0,5–0,7 V','aberto',''],
 [BOX,'↓','D1','0,5–0,7 V','aberto',''],[BOX,'↑','D2','0,5–0,7 V','aberto',''],
 [BOX,'GRAPHICS','D6','0,5–0,7 V','aberto',''],[BOX,'FUNCTION','D7','0,5–0,7 V','aberto','']]
y=table(data,M,y,[10*mm,30*mm,20*mm,28*mm,24*mm,68*mm],CB+[('FONT',(1,1),(1,-1),'DejaVuSans',8.8),('ALIGN',(2,0),(4,-1),'CENTER')],pad=4)
y-=3*mm
y=para('Na placa, o reverso pode dar um valor menor por causa do circuito em volta. Na dúvida, levante uma perna do diodo e meça de novo.',M,y,W-2*M,PS)
y-=7*mm
y=title('7. Testar a chave do MC14016 com jumper (Ringo ligado)',y)
y=para('Segure o <b>SHIFT do teclado</b> e faça uma ponte com fio entre os pinos da chave. '
 'Se aparecer o código certo, a matriz está boa e é a chave do CI que não fecha.',M,y,W-2*M,PS)
y-=2*mm
data=[['','Tecla','Ponte','Esperado','Funcionou?'],
 [BOX,'←','1C pinos 1 e 2','CODE 114',''],[BOX,'→','1D pinos 3 e 4','CODE 115',''],
 [BOX,'↑','1C pinos 10 e 11','CODE 112',''],[BOX,'↓','1C pinos 3 e 4','CODE 113',''],
 [BOX,'FUNCTION','1D pinos 10 e 11','cursor F',''],[BOX,'DELETE','1C pinos 8 e 9','CODE 119',''],
 [BOX,'GRAPHICS','1D pinos 1 e 2','CODE 116','']]
y=table(data,M,y,[10*mm,30*mm,42*mm,34*mm,64*mm],CB+[('FONT',(1,1),(1,-1),'DejaVuSans',8.8)],pad=4)
y-=3*mm
y=para('<b>A ponte funciona e o controle sobe (seção 5):</b> troque o MC14016 por um <b>CD4066</b> (compatível pino a pino, chave com resistência menor).',M,y,W-2*M,PS)
y-=7*mm
y=title('8. Confirmação e reposição',y)
y=check(M,y,'Se os CIs estiverem em soquete: troque o <b>1C com o 1D</b>. Se o defeito mudar de tecla, o CI está confirmado.'); y-=2.5*mm
y=check(M,y,'Ao trocar CI soldado, instale <b>soquete</b> (intervenção mínima e reversível).'); y-=2.5*mm
y=check(M,y,'Reposição: MC14016 → <b>CD4066</b> (ou CD4016); MC14001 → <b>CD4001</b>.'); y-=2.5*mm
y=check(M,y,'Depois do reparo, repita a seção 1 com todas as teclas.')
y-=7*mm
y=box(M,y,W-2*M,'<b>Diagnóstico / anotações:</b><br/><br/><br/><br/><br/><br/>',OKBG,OKBD)
c.showPage(); c.save()
