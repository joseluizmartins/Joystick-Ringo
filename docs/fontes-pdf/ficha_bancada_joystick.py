from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import mm
from reportlab.platypus import Table, TableStyle, Paragraph
from reportlab.lib.styles import ParagraphStyle
W,H=A4
INK=HexColor('#1f1f1f'); MUT=HexColor('#5f5e5a'); LINE=HexColor('#b4b2a9')
RED=HexColor('#c62828'); ORG=HexColor('#ef6c00'); BLU=HexColor('#1565c0'); GRN=HexColor('#2e7d32'); WHT=HexColor('#8a8a8a'); BLK=HexColor('#111111'); BRN=HexColor('#6d4c41'); YEL=HexColor('#c99700')
WARNBG=HexColor('#fdecea'); WARNBD=HexColor('#c62828'); NOTEBG=HexColor('#f1efe8'); G=HexColor('#eeeeee')
OKBG=HexColor('#eaf3de'); OKBD=HexColor('#3b6d11')
P=ParagraphStyle('p',fontName='Helvetica',fontSize=9.5,leading=13,textColor=INK)
PS=ParagraphStyle('ps',parent=P,fontSize=8.5,leading=11)
TS=ParagraphStyle('ts',parent=P,fontSize=8.3,leading=10.5)
OUT='/mnt/user-data/outputs/Joystick_Ringo_J6_DIN10_bancada.pdf'
c=canvas.Canvas(OUT,pagesize=A4)
c.setTitle('Joystick Ringo R-470 — Ligação no J6 (DIN 10)'); c.setAuthor('JL Martins / RetroLABS — Luiz Pacheco')
M=15*mm; NP=3

def header(pg):
    c.drawImage('logo_hi.png',M,H-M-11*mm,width=43*mm,height=11*mm,mask='auto',preserveAspectRatio=True,anchor='w')
    c.setFillColor(INK); c.setFont('Helvetica-Bold',15); c.drawRightString(W-M,H-M-4.5*mm,'Joystick Ringo R-470 — ligação no J6 (DIN 10)')
    c.setFont('Helvetica',8.5); c.setFillColor(MUT)
    c.drawRightString(W-M,H-M-9.5*mm,'Ficha de bancada v3 · cabo manga e plugue mapeados · ref. esquema Ritas 101-C-0011, folha 2/6')
    c.setStrokeColor(INK); c.setLineWidth(1.2); c.line(M,H-M-14*mm,W-M,H-M-14*mm)
    c.setFont('Helvetica',7.5); c.setFillColor(MUT)
    c.drawString(M,10*mm,'JL Martins / RetroLABS · Luiz Pacheco · nov/2026'); c.drawRightString(W-M,10*mm,f'página {pg} de {NP}')

def para(txt,x,y,w,st=P):
    p=Paragraph(txt,st); _,h=p.wrap(w,1000); p.drawOn(c,x,y-h); return y-h
def box(x,y,w,txt,bg,bd,st=P,pad=3*mm):
    p=Paragraph(txt,st); _,h=p.wrap(w-2*pad,1000)
    c.setFillColor(bg); c.setStrokeColor(bd); c.setLineWidth(1); c.roundRect(x,y-h-2*pad,w,h+2*pad,2*mm,fill=1,stroke=1)
    p.drawOn(c,x+pad,y-pad-h); return y-h-2*pad
def title(t,y):
    c.setFont('Helvetica-Bold',11.5); c.setFillColor(INK); c.drawString(M,y,t); return y-5*mm
def table(data,x,y,colw,extra=[],fs=8.6,pad=3):
    t=Table(data,colWidths=colw)
    st=[('FONT',(0,0),(-1,-1),'Helvetica',fs),('FONT',(0,0),(-1,0),'Helvetica-Bold',fs),
        ('BACKGROUND',(0,0),(-1,0),HexColor('#2c2c2a')),('TEXTCOLOR',(0,0),(-1,0),white),
        ('GRID',(0,0),(-1,-1),0.5,LINE),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
        ('TOPPADDING',(0,0),(-1,-1),pad),('BOTTOMPADDING',(0,0),(-1,-1),pad)]+extra
    t.setStyle(TableStyle(st)); _,h=t.wrap(0,0); t.drawOn(c,x,y-h); return y-h
def colored(rows_cols, fs=8.6):
    ex=[]
    for (col_i,row_i,colr) in rows_cols:
        ex+=[('TEXTCOLOR',(col_i,row_i),(col_i,row_i),colr),('FONT',(col_i,row_i),(col_i,row_i),'Helvetica-Bold',fs)]
    return ex
WIRE={'vermelho':RED,'laranja':ORG,'marrom':BRN,'azul':BLU,'verde':GRN,'amarelo':YEL}

# ================= PÁGINA 1 =================
header(1)
y=H-M-20*mm
y=box(M,y,W-2*M,'<b>Atenção — não use terra comum.</b> O J6 não tem um "comum" de joystick. Cada direção é o cruzamento de uma '
 '<b>linha L</b> com uma <b>coluna C</b> da matriz do teclado, igual a uma tecla. <b>Cada microswitch liga um fio de linha L a um fio de '
 'coluna C</b>, sem GND. Os pinos 1 a 4 do J6 (GND, modem e +12 V) ficam sem fio. <b>Se o chicote da alavanca tiver um fio comum em corrente ligando todos os COM, retire-o</b>: cada COM vai num fio de linha diferente.',WARNBG,WARNBD)
y-=6*mm
y=title('1. Mapa final das teclas',y)
data=[['Joystick','Tecla','Linha L','Coluna C','J1/J2 (teclado)','J6','CODE INKEY$'],
 ['Esquerda','5','L-1','C-5','7 e 9','5 e 6','33'],
 ['Cima','3','L-1','C-3','7 e 13','5 e 8','31'],
 ['Baixo','6','L-5','C-5','11 e 9','7 e 6','34'],
 ['Direita','8','L-5','C-3','11 e 13','7 e 8','36'],
 ['Fogo 1','SHIFT','L-4','C-1','19 e 16','10 e 9','0 (com direita: 115)'],
 ['Fogo 2','0','L-5','C-1','11 e 16','7 e 9','28']]
ex=[('FONT',(0,1),(1,-1),'Helvetica-Bold',8.6),('ALIGN',(1,0),(-1,-1),'CENTER')]
y=table(data,M,y,[22*mm,16*mm,18*mm,20*mm,30*mm,22*mm,52*mm],ex)
y-=2.5*mm
y=para('Fogo 1 = SHIFT: é o tiro do Disco Laser (Fogo 1 + direita = seta →, inicia a partida). Fogo 2 = 0: padrão dos jogos de ZX81. '
 '"Cima" é a tecla 3 porque a 7 (coluna C-4) não sai no J6.',M,y,W-2*M,PS)
y-=6*mm
y=title('2. Os 6 fios do cabo manga e o chicote da alavanca',y)
data=[['Cabo manga','Sinal','J1/J2','J6','Recebe (cor do fio do chicote da alavanca)'],
 ['vermelho','L-1','7','5','COM de Esquerda e Cima'],
 ['laranja','L-5','11','7','COM de Baixo, Direita e Fogo 2'],
 ['marrom','L-4','19','10','COM do Fogo 1'],
 ['azul','C-5','9','6','Esquerda (chicote amarelo) e Baixo (chicote verde)'],
 ['verde','C-3','13','8','Cima (chicote vermelho) e Direita (chicote laranja)'],
 ['amarelo','C-1','16','9','Fogo 1 (chicote azul) e Fogo 2 (chicote marrom)']]
ex=colored([(0,i,WIRE[r[0]]) for i,r in enumerate(data) if i>0])+[('ALIGN',(1,0),(3,-1),'CENTER')]
y=table(data,M,y,[24*mm,16*mm,16*mm,16*mm,108*mm],ex)
y-=2*mm
y=para('O fio colorido do chicote fica no terminal NA de cada microswitch e é soldado no fio de coluna C do cabo manga. O COM recebe o fio de linha L.',M,y,W-2*M,PS)
y-=6*mm
y=title('3. Esquema de fiação (cores do cabo manga; COM na linha L, NA na coluna C)',y)
top=y-3*mm; bot=top-76*mm
buses=[('vermelho','L-1'),('laranja','L-5'),('marrom','L-4'),('azul','C-5'),('verde','C-3'),('amarelo','C-1')]
x0=M+48*mm; dx=24.5*mm
bx={b[0]:x0+i*dx for i,b in enumerate(buses)}
for nm,sg in buses:
    x=bx[nm]; col=WIRE[nm]; c.setStrokeColor(col); c.setLineWidth(2.2); c.line(x,top-9*mm,x,bot)
    c.setFillColor(col); c.setFont('Helvetica-Bold',8.5); c.drawCentredString(x,top-2*mm,nm); c.setFont('Helvetica',8); c.drawCentredString(x,top-6*mm,sg)
rows=[('Esquerda (5)','vermelho','azul','amarelo'),('Cima (3)','vermelho','verde','vermelho'),('Baixo (6)','laranja','azul','verde'),
      ('Direita (8)','laranja','verde','laranja'),('Fogo 1 (SHIFT)','marrom','amarelo','azul'),('Fogo 2 (0)','laranja','amarelo','marrom')]
ry=top-16*mm
for name,a,b,ch in rows:
    xa,xb=bx[a],bx[b]; mid=xb-dx/2
    c.setFillColor(INK); c.setFont('Helvetica-Bold',8.8); c.drawString(M,ry+0.6*mm,name)
    c.setFont('Helvetica',7.4); c.setFillColor(MUT); c.drawString(M,ry-3.2*mm,'chicote: '+ch)
    c.setStrokeColor(INK); c.setLineWidth(0.9)
    c.line(xa,ry,mid-5*mm,ry); c.line(mid+5*mm,ry,xb,ry); c.line(mid-5*mm,ry,mid+4.5*mm,ry+3.2*mm)
    c.setFillColor(INK); c.circle(mid-5*mm,ry,0.7*mm,fill=1); c.setFillColor(white); c.circle(mid+5*mm,ry,0.7*mm,fill=1)
    c.setFont('Helvetica',6.6); c.setFillColor(MUT); c.drawCentredString(mid-5*mm,ry-3.3*mm,'COM'); c.drawCentredString(mid+5*mm,ry-3.3*mm,'NA')
    for xx in (xa,xb): c.setFillColor(INK); c.circle(xx,ry,1.1*mm,fill=1,stroke=0)
    ry-=11*mm
c.setFont('Helvetica',7.6); c.setFillColor(MUT)
c.drawString(M,bot-4.5*mm,'Ponto cheio = emenda no fio. Linhas que se cruzam sem ponto não se tocam.')
c.showPage()

# ================= PÁGINA 2 =================
header(2)
y=H-M-20*mm
y=title('4. Confirmar as teclas no conector do teclado J1/J2 (Ringo ligado)',y)
for i,s in enumerate([
 'Rode o programa de teste da seção 7 (mostra o <b>CODE</b> da tecla).',
 'Monte a ponta de teste: dois fios com um <b>resistor de 330 Ω</b> em série.',
 'Encoste a ponta em cada <b>par de pinos do J1/J2</b> da tabela 1, no lado da placa principal. O número na tela deve ser o da coluna "CODE INKEY$". '
 'Para o Fogo 1 (19 e 16) a tela fica em 0: é normal, o SHIFT sozinho não gera caractere.'],1):
    y=para(f'<b>{i}.</b> {s}',M,y,W-2*M); y-=1.3*mm
y-=4*mm
y=title('5. Mapear o soquete DIN 10 a partir do J1/J2 (Ringo desligado)',y)
for i,s in enumerate([
 'Multímetro em <b>continuidade</b>. Ponta no pino do <b>J1/J2</b>, a outra percorrendo os furos do soquete DIN pela frente, até bipar.',
 'Anote o furo de cada sinal na tabela abaixo. Cada sinal deve bipar em <b>um único furo</b>; dois furos = curto, pare e verifique.',
 'Sobram 3 furos. <b>Ringo ligado</b>, multímetro em tensão DC, ponta preta no furo do GND: o furo com <b>~12 V</b> é o +12 V. '
 'Marque em vermelho. Os outros dois são do modem. Os três ficam <b>sem fio</b>.'],1):
    y=para(f'<b>{i}.</b> {s}',M,y,W-2*M); y-=1.3*mm
y-=3*mm
data=[['Cabo manga','Sinal','J1/J2','J6','Furo no DIN (mapeado)','Soldado'],
 ['vermelho','L-1','7','5','anel, direita em cima',''],['laranja','L-5','11','7','anel, topo à esquerda',''],['marrom','L-4','19','10','anel, embaixo à esquerda',''],
 ['azul','C-5','9','6','anel, topo à direita',''],['verde','C-3','13','8','anel, esquerda em cima',''],['amarelo','C-1','16','9','anel, esquerda embaixo',''],
 ['—','GND/+12V/modem','1','1 a 4','3 furos internos + anel direita embaixo','sem fio']]
ex=colored([(0,i,WIRE[r[0]]) for i,r in enumerate(data) if r[0] in WIRE])
ex+=[('BACKGROUND',(0,7),(-1,7),G),('ALIGN',(2,0),(3,-1),'CENTER')]
y=table(data,M,y,[22*mm,32*mm,13*mm,15*mm,74*mm,24*mm],ex,pad=4)
y-=7*mm
y=title('6. Soquete DIN 10 mapeado (desenho do JL Martins na bancada)',y)
y=para('<b>Regra do espelho:</b> o plugue macho visto pelo <b>lado da solda</b> tem a mesma disposição do soquete visto <b>de frente</b>. '
 'Solde o plugue olhando por trás, exatamente como o desenho da direita. Furos em cinza: sem fio (GND, +12 V e modem).',M,y,W-2*M,PS)
y-=4*mm
R=27*mm
HOLES=[(-0.33,0.92,'L-1x','11'),(0.44,0.92,'','9'),(-0.75,0.38,'','13'),(0.77,0.42,'','7'),(-0.27,0.17,'',None),(0.31,0.21,'',None),
       (-0.77,-0.25,'','16'),(0.15,-0.33,'',None),(0.85,-0.29,'',None),(-0.52,-0.67,'','19')]
J12={'7':('vermelho','L-1'),'11':('laranja','L-5'),'19':('marrom','L-4'),'9':('azul','C-5'),'13':('verde','C-3'),'16':('amarelo','C-1')}
for i,(lab,sub) in enumerate([('Soquete do Ringo','visto de frente (de fora)'),('Plugue macho','visto pelo lado da SOLDA')]):
    cx=M+45*mm+i*90*mm; cy=y-R-8*mm
    c.setStrokeColor(INK); c.setLineWidth(1.3); c.setFillColor(HexColor('#f7f7f5')); c.circle(cx,cy,R,fill=1)
    for (hx,hy,_,j) in HOLES:
        px,py=cx+hx*R*0.8,cy+hy*R*0.8
        if j:
            col=WIRE[J12[j][0]]; c.setFillColor(col); c.setStrokeColor(col); c.circle(px,py,3.4*mm,fill=1,stroke=1)
            c.setFillColor(white); c.setFont('Helvetica-Bold',7.6); c.drawCentredString(px,py-1.1*mm,J12[j][1])
            import math
            ang=math.atan2(hy,hx); lx=cx+(R+3*mm)*math.cos(ang); ly=cy+(R+3*mm)*math.sin(ang)
            fn=c.drawString if math.cos(ang)>0.15 else (c.drawRightString if math.cos(ang)<-0.15 else c.drawCentredString)
            c.setFillColor(WIRE[J12[j][0]]); c.setFont('Helvetica-Bold',7); fn(lx,ly+0.4*mm,J12[j][0])
            c.setFillColor(MUT); c.setFont('Helvetica',6.6); fn(lx,ly-2.6*mm,'J1/J2 '+j)
        else:
            c.setFillColor(HexColor('#d3d1c7')); c.setStrokeColor(HexColor('#888780')); c.setLineWidth(0.6); c.setDash(1.5,1.2)
            c.circle(px,py,3.0*mm,fill=1,stroke=1); c.setDash()
    c.setFillColor(INK); c.setFont('Helvetica-Bold',9.5); c.drawCentredString(cx,cy-R-6*mm,lab)
    c.setFillColor(MUT); c.setFont('Helvetica',8); c.drawCentredString(cx,cy-R-10.5*mm,sub)
c.setFont('Helvetica-Bold',14); c.setFillColor(GRN); c.drawCentredString(M+90*mm,y-R-10*mm,'=')
c.showPage()

# ================= PÁGINA 3 =================
header(3)
y=H-M-20*mm
y=title('7. Teste no Ringo (BASIC do ZX81)',y)
c.setFillColor(NOTEBG); c.roundRect(M,y-20*mm,88*mm,20*mm,2*mm,fill=1,stroke=0)
c.setFillColor(INK); c.setFont('Courier-Bold',10.5)
c.drawString(M+4*mm,y-6*mm,'5 SLOW'); c.drawString(M+4*mm,y-11.5*mm,'10 PRINT AT 0,0;CODE INKEY$;"   "'); c.drawString(M+4*mm,y-17*mm,'20 GOTO 10')
data=[['Joystick','CODE'],['nada','0'],['Esquerda','33'],['Cima','31'],['Baixo','34'],['Direita','36'],['Fogo 2','28'],['Fogo 1 + direita','115']]
table(data,M+100*mm,y+1*mm,[45*mm,20*mm],[('ALIGN',(1,0),(1,-1),'CENTER'),('FONT',(1,1),(1,-1),'Helvetica-Bold',8.6)],pad=1.8)
y-=48*mm
y=para('No ZX81 as palavras-chave são tokens: <b>não digite letra por letra</b>. No início da linha (cursor K) a tecla dá a palavra impressa acima '
 'dela; SHIFT dá o símbolo amarelo; FUNCTION e depois a tecla dá a função em azul. Termine cada linha com ENTER.',M,y,W-2*M,PS)
y-=2*mm
data=[['Linha','Digite (· separa teclas)','Aparece'],
 ['5',Paragraph('5 · SHIFT+E · ENTER',TS),'5 SLOW'],
 ['10',Paragraph('1 0 · P · FUNCTION, M · 0 · SHIFT+. · 0 · SHIFT+M · FUNCTION, C · FUNCTION, I · SHIFT+M · SHIFT+P · SPACE SPACE SPACE · SHIFT+P · ENTER',TS),
  Paragraph('<font name="Courier-Bold">10 PRINT AT 0,0;<br/>CODE INKEY$;"   "</font>',TS)],
 ['20',Paragraph('2 0 · G · 1 0 · ENTER',TS),'20 GOTO 10'],
 ['Rodar',Paragraph('R · ENTER (RUN). Para parar: BREAK (SPACE)',TS),'']]
y=table(data,M,y,[16*mm,116*mm,48*mm],[('FONT',(2,1),(2,-1),'Courier-Bold',8.4)],pad=2)
y-=7*mm
y=title('8. Teste do cabo no plugue, antes de ligar no Ringo (continuidade)',y)
data=[['Ação no joystick','Deve bipar entre os fios do cabo manga','Observação'],
 ['Em repouso','nenhum par','confira todos os pares'],
 ['Esquerda','vermelho e azul','só esse par'],['Cima','vermelho e verde','só esse par'],
 ['Baixo','laranja e azul','só esse par'],['Direita','laranja e verde','só esse par'],
 ['Fogo 1','marrom e amarelo','só esse par'],['Fogo 2','laranja e amarelo','só esse par']]
y=table(data,M,y,[45*mm,75*mm,60*mm])
y-=3*mm
y=para('Confira também que <b>nenhum fio</b> está nos furos de GND, +12 V e modem.',M,y,W-2*M,PS)
y-=7*mm
y=title('9. Compatibilidade e lembretes',y)
for s in ['<b>Disco Laser</b> (verificado no binário): move com 5/B e 8/M, atira com <b>SHIFT</b> (Fogo 1), inicia com SHIFT+8 (Fogo 1 + direita).',
 '<b>Jogos e BASIC no padrão ZX81</b>: 5, 6 e 8 para os lados e baixo, fogo no 0 (Fogo 2); "cima" é o 3.',
 'Restritora da alavanca em <b>4 direções</b>.',
 'Teclas fantasmas só aparecem com <b>os dois fogos juntos + baixo</b> (fantasma V) ou <b>+ direita</b> (fantasma X). Um botão de cada vez, nunca.',
 'Cabo de <b>6 vias</b>, todas usadas.']:
    y=para('• '+s,M,y,W-2*M); y-=1.5*mm
c.showPage(); c.save()
