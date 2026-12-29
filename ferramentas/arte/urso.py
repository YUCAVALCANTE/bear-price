import os,sys,numpy as np,cv2
from glace import *
esc=float(sys.argv[1]) if len(sys.argv)>1 else .6; saida=sys.argv[2] if len(sys.argv)>2 else 'a.png'; humor=sys.argv[3] if len(sys.argv)>3 else 'normal'
o=Obra(esc)
# camadas do Gabriel vivo: CAMADA=base (sem cabeça e sem o braço da etiqueta), braco ou cabeca; sem a variável, o biscoito inteiro.
# O desenho é o mesmo: cada camada é um recorte dele, e a base mostra a massa e o corpo que ficam por baixo.
CAMADA=os.environ.get('CAMADA'); o.grupo='corpo'; recorte=np.zeros((o.h,o.w),np.float32); _poe=o.poe
def poe(m,*a,**k):
    if CAMADA=='base' and o.grupo!='corpo': return
    if isinstance(m,str): m=o.mask(m)
    if CAMADA==o.grupo: np.maximum(recorte,m,out=recorte)
    _poe(m,*a,**k)
o.poe=poe
CHOC='#4b2a1b';CHOC2='#6a4029';CREME='#f1dcb4';BRANCO='#fbf5e9';FRUTA='#b3303a';FRUTA2='#8e2230';CROSTA='#c47f34';PRETO='#1d100c';AZUL='#2f5d6b'
esp=lambda d:f'<path d="{d}"/><path transform="matrix(-1 0 0 1 1600 0)" d="{d}"/>'
espf=lambda f:f'{f}<g transform="matrix(-1 0 0 1 1600 0)">{f}</g>'
CAB='<g transform="rotate(-4 800 900)">%s</g>'
P=lambda d:f'<path d="{d}"/>'
T=lambda d,w:f'<path fill="none" stroke="#fff" stroke-width="{w}" d="{d}"/>'
# ---------- formas
cabeca='M800 392 C925 388 1035 455 1066 575 C1078 622 1092 655 1090 712 C1086 800 1020 868 940 900 C890 920 845 928 800 928 C755 928 710 920 660 900 C580 868 514 800 510 712 C508 655 522 622 534 575 C565 455 675 388 800 392Z'
orelha='<path d="M520 520 C462 478 462 380 530 362 C598 346 650 390 648 448 C620 500 570 520 520 520Z"/>'
orin='<path d="M536 482 C500 456 504 404 542 396 C584 388 612 414 610 444 C588 470 560 482 536 482Z"/>'
corpo=P('M800 860 C680 860 560 900 505 1010 C455 1115 432 1230 436 1350 C440 1500 520 1610 640 1640 L960 1640 C1080 1610 1160 1500 1164 1350 C1168 1230 1145 1115 1095 1010 C1040 900 920 860 800 860Z')
perna='<path d="M470 1480 C450 1580 470 1690 500 1750 C440 1770 420 1840 470 1864 C540 1890 680 1888 730 1862 C764 1838 752 1770 742 1730 C752 1660 770 1600 775 1520Z"/>'
bracoE=P('M600 950 C530 935 480 985 455 1040 C440 1075 425 1085 405 1050 C392 1015 392 985 388 950 C384 880 350 850 300 856 C236 866 212 915 224 975 C238 1060 268 1140 320 1200 C372 1256 450 1250 510 1200 C570 1150 640 1090 650 1030 C654 990 630 958 600 950Z')
bracoD=P('M1000 950 C1070 930 1140 975 1180 1060 C1222 1150 1240 1240 1200 1310 C1160 1376 1080 1384 1000 1372 C930 1364 880 1340 868 1296 C858 1246 900 1210 955 1214 C1010 1220 1050 1230 1072 1212 C1080 1170 1030 1110 990 1060 C960 1020 960 965 1000 950Z')
etq='<g transform="rotate(-9 300 720)">%s</g>'
etiqueta=etq%P('M238 512 L362 512 Q374 512 382 522 L428 590 Q434 600 434 612 L434 872 Q434 892 414 892 L186 892 Q166 892 166 872 L166 612 Q166 600 172 590 L218 522 Q226 512 238 512Z')
pao='<g transform="translate(1078 1150) rotate(-62) scale(1.24 1.0)">%s</g>'
paof=pao%P('M-262 10 C-262 -62 -170 -108 0 -110 C170 -108 262 -62 262 10 C262 74 170 106 0 106 C-170 106 -262 74 -262 10Z')
chapeu='<g transform="rotate(5 800 430)">%s</g>'
copa=P('M640 392 C600 372 560 336 556 282 C552 214 606 172 664 184 C676 112 744 74 806 82 C870 74 930 112 944 180 C1004 168 1052 214 1046 282 C1042 336 1002 372 962 392 C860 420 740 420 640 392Z')
faixa=P('M634 372 C740 402 862 402 966 372 L974 452 C860 492 740 492 626 452Z')
lapis='<g transform="translate(752 1395) rotate(-76)">%s</g>'
# ---------- biscoito
silh=o.mask(CAB%(espf(orelha)+P(cabeca)+chapeu%(copa+faixa))+corpo+espf(perna)+bracoE+bracoD+etiqueta+paof)
d=edt(silh<.5)/esc
bis=np.clip((46-d+1.6*o.ruido(26,3,3))*esc+.5,0,1).astype(np.float32)
# fecha os vaos pequenos
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(70*esc)|1,)*2); bis=np.maximum(bis,cv2.morphologyEx(bis,cv2.MORPH_CLOSE,k)); bis=cv2.GaussianBlur(bis,(0,0),1)
d=edt(bis>.5)/esc
n1,n2,n3=o.ruido(60,4,11),o.ruido(9,3,12),o.ruido(260,3,13)
assado=np.clip(1-d/30,0,1)**1.5
c0=np.array([226,172,104])/255.;c1=np.array([168,98,44])/255.
f=np.clip(assado*.85+.10*n3+.07*n1+.04*n2,0,1)[...,None]
o.poe(bis,(c0*(1-f)+c1*f).astype(np.float32),alt=24,raio=20,brilho=.10,assenta=0)
o.alt+=bis*(1.1*n2+1.3*n1)
poros=np.clip(o.ruido(7,2,21)-2.0,0,1)*bis; o.alt-=poros*7; o.cor*=(1-.35*np.clip(poros*2,0,1))[...,None]
SIL=bis
# ---------- pelo
def radial(cx,cy,dy=0): return lambda x,y:np.arctan2(y-cy+dy,x-cx)
baixo=lambda x,y:np.pi/2+(800-x)/900
# pernas
for t in (0,1):
    g=perna if t==0 else f'<g transform="matrix(-1 0 0 1 1600 0)">{perna}</g>'
    m=o.treme(o.mask(g),2,40,30+t); o.poe(m,CHOC,20,30)
    o.pelo(m,baixo,CHOC2,passo=27,comp=46,larg=10)
for x,y in((478,1828),(534,1840),(594,1844),(654,1840),(708,1828)):
    for q in(x,1600-x):
        td=o.mask(f'<ellipse cx="{q}" cy="{y-10}" rx="29" ry="34"/>'); o.poe(td,CHOC,13,24,assenta=9); o.pelo(td,baixo,CHOC2,passo=18,comp=28,larg=7,alt=3,borda=5)
garras=''.join(f'<path d="M{x-11} {y+6} C{x-11} {y-6} {x+11} {y-6} {x+11} {y+6} C{x+12} {y+20} {x+6} {y+31} {x} {y+37} C{x-6} {y+31} {x-12} {y+20} {x-11} {y+6}Z"/>' for x,y in((478,1834),(534,1846),(594,1850),(654,1846),(708,1834)))
o.poe(o.mask(espf(garras)),CREME,9,10,.7,assenta=6)
m=o.treme(o.mask(corpo),2,50,40); o.poe(m,CHOC,24,40); o.pelo(m,baixo,CHOC2,passo=27,comp=48,larg=10)
# peito creme do urso-de-oculos
peito=o.treme(o.mask(P('M660 880 C650 960 690 1040 800 1060 C910 1040 950 960 940 880Z')),4,30,44); o.poe(peito,CREME,7,14,.5); o.pelo(peito,baixo,'#f7e8c8',passo=24,comp=44,larg=9,varia=.07)
# ---------- avental
alca=T('M655 1040 C640 980 640 930 665 890',34)+T('M945 1040 C960 980 960 930 935 890',34)
o.poe(o.mask(alca),FRUTA,9,16,.6,assenta=8)
av=P('M650 1022 C740 1046 860 1046 950 1022 C962 1100 990 1170 1050 1214 C1110 1300 1120 1450 1090 1560 C1000 1606 600 1606 510 1560 C480 1450 490 1300 550 1214 C610 1170 638 1100 650 1022Z')
mav=o.treme(o.mask(av),1.5,60,50); o.poe(mav,FRUTA,15,22,.65,assenta=14)
# poa molhado no molhado (fica rente)
nome='<text x="800" y="1160" text-anchor="middle" font-family="Pacifico" font-size="92">Gabriel</text>'
tapa=o.mask(P('M600 1372 C660 1384 740 1384 800 1372 L794 1484 C780 1520 620 1520 606 1484Z')+T('M548 1216 C660 1262 940 1262 1052 1216',26)+bracoD+paof+T('M668 1380 L655 1290',110)+T('M745 1400 L784 1270',34)+T('M500 1556 C620 1604 980 1604 1100 1556',62)+'<circle cx="885" cy="1290" r="70"/>')
dn=(edt(tapa<.5)/esc>14)&(edt(mav>.5)/esc>34)&(edt(o.mask(nome)<.5)/esc>26)
pts=''
for j in range(12):
    for i in range(14):
        x=476+i*54+(27 if j%2 else 0);y=1070+j*47
        if y>1180 and dn[int((y+OY)*esc),int((x+OX)*esc)]: pts+=f'<circle cx="{x}" cy="{y}" r="8.5"/>'
o.poe(o.mask(pts),BRANCO,2.5,9,.6,assenta=1)
# babado e cintura
bab=''.join(f'<circle cx="{510+i*36.3:.1f}" cy="{1560+34*np.sin(np.pi*i/16):.1f}" r="25"/>' for i in range(17))
o.poe(o.mask(bab),BRANCO,10,20,.6,assenta=8)
o.poe(o.mask(''.join(f'<circle cx="{510+i*36.3:.1f}" cy="{1566+34*np.sin(np.pi*i/16):.1f}" r="7"/>' for i in range(17))),FRUTA,5,7,.7,assenta=3)
o.poe(o.mask(T('M548 1216 C660 1262 940 1262 1052 1216',26)),BRANCO,10,13,.6,assenta=6)
o.poe(o.mask(T('M656 1030 C740 1054 860 1054 944 1030',12)),BRANCO,7,6,.6,assenta=4)
o.poe(o.mask(nome),BRANCO,9,6.5,.7,assenta=4)
# bolso com fouet
fou='<g transform="translate(668 1395) rotate(-10)">%s</g>'
o.poe(o.mask(fou%(T('M0 40 L0 -44',16))),CROSTA,9,8,.5,assenta=4)
o.poe(o.mask(fou%(T('M0 -40 C-54 -90 -40 -150 0 -152 C40 -150 54 -90 0 -40 M0 -40 C-22 -90 -18 -140 0 -152 C18 -140 22 -90 0 -40',6))),'#d9dcdc',6,3,.9,assenta=3)
o.poe(o.mask(lapis%'<rect x="-40" y="-13" width="120" height="26" rx="2"/>'),'#e0a02c',10,13,.65,assenta=6)
o.poe(o.mask(lapis%P('M78 -13 L122 0 L78 13Z')),'#f0d3a0',9,12,.4,assenta=5)
o.poe(o.mask(lapis%P('M106 -5 L124 0 L106 5Z')),PRETO,6,5,.5,assenta=3)
o.poe(o.mask(P('M600 1372 C660 1384 740 1384 800 1372 L794 1484 C780 1520 620 1520 606 1484Z')),FRUTA2,14,16,.65,assenta=16)
o.poe(o.mask(T('M602 1378 C660 1390 740 1390 798 1378',11)),BRANCO,6,5.5,.6,assenta=3)

def ombro(m,x,y,cobre=None):
    D=np.hypot(X0-x,Y0-y); f=np.clip((D-55)/110,0,1); f=f*f*(3-2*f)
    if cobre is not None: f=np.maximum(f,cobre)
    return (m*f).astype(np.float32)
Y0,X0=np.mgrid[0:o.h,0:o.w].astype(np.float32)/esc; X0-=OX; Y0-=OY
# ---------- pao
m=o.treme(o.mask(paof),3,40,60)
g=np.clip(.5+.22*o.ruido(70,4,61),0,1)[...,None]; dd=np.clip(edt(m>.5)/esc/70,0,1)[...,None]
cp=np.array([150,80,30])/255*(1-dd)+np.array([214,146,66])/255*dd; cp=cp*(.86+.28*g)
o.poe(m,cp.astype(np.float32),34,85,.35); o.alt+=m*o.ruido(8,2,62)*.7
cortes=pao%''.join(P(f'M{x-34} 50 C{x-30} 8 {x+4} -36 {x+38} -60 C{x+46} -24 {x+14} 26 {x-34} 50Z') for x in(-78,4,86,160))
o.poe(o.mask(cortes),'#f0cf95',5,9,.2,assenta=5)
far=np.clip(o.ruido(5,2,63)-.9,0,1)*np.clip(o.ruido(90,2,64)+.6,0,1)*m*dd[...,0]
o.poe(np.clip(far*1.6,0,.85),'#fff8ea',1.5,2,.1,assenta=0)
# ---------- braco direito (segura o pao)
m=o.treme(o.mask(bracoD),2,50,70); mp=np.maximum(o.mask(paof),1-o.mask(corpo)); o.poe(ombro(m,1010,975,mp),CHOC,24,36,.45,forma=m)
def dirD(x,y): return 1.15 if y<1190 else np.pi-(.15 if x<1060 else -.5)
o.pelo(m,dirD,CHOC2,passo=27,comp=46,larg=10)
gd=''.join(f'<g transform="translate({x} {y}) rotate({a})"><path d="M-9 0 C-10 -8 10 -8 9 0 C10 14 5 25 0 30 C-5 25 -10 14 -9 0Z"/></g>' for x,y,a in((897,1229,122),(866,1265,104),(858,1306,90),(873,1352,72)))
for x,y,a in((908,1222,122),(880,1262,104),(872,1306,90),(886,1348,72)):
    td=o.mask(f'<g transform="translate({x} {y}) rotate({a})"><ellipse cx="0" cy="-18" rx="25" ry="38"/></g>'); o.poe(td,CHOC,12,17,assenta=9); o.pelo(td,lambda x,y:np.pi,CHOC2,passo=17,comp=26,larg=7,alt=3,borda=5)
o.poe(o.mask(gd),CREME,9,9,.7,assenta=5)
# ---------- etiqueta de preco
o.grupo='braco'
o.poe(o.mask(etq%T('M296 540 C268 516 262 480 296 478 C332 478 332 516 304 540',9)),FRUTA,7,4.5,.4,assenta=3)
m=o.mask(etiqueta); o.poe(m,BRANCO,18,22,.6)
o.poe(o.mask(etq%T('M242 532 L358 532 L412 610 L412 868 L188 868 L188 610Z',7)),AZUL,5,3.5,.6,assenta=3)
o.poe(o.mask(etq%'<circle cx="300" cy="572" r="19"/>'),AZUL,7,8,.7,assenta=3)
o.poe(o.mask(etq%'<circle cx="300" cy="572" r="9"/>'),PRETO,0,9,.2,assenta=3)
o.poe(o.mask(etq%T('M299 570 C295 540 288 516 276 498 M301 570 C305 540 314 518 324 500',8)),FRUTA,6,4,.5,assenta=3)
rs=T('M212 800 L212 680 L240 680 C276 680 276 738 240 738 L212 738 M242 738 L270 800',19)+T('M382 700 C366 672 308 674 310 708 C312 742 384 730 386 768 C388 806 322 808 304 776 M347 660 L347 820',19)
o.poe(o.mask(etq%rs),FRUTA,10,9.5,.75,assenta=3)
# ---------- braco esquerdo (levanta a etiqueta)
m=o.treme(o.mask(bracoE),2,50,80); o.poe(ombro(m,590,975,1-o.mask(corpo)),CHOC,24,36,.45,forma=m)
def dirE(x,y): return -np.pi/2-.1 if x<400 else np.pi-.75
m=m*(edt(np.maximum(o.mask(alca),mav)<.5)/esc>3); o.pelo(m,dirE,CHOC2,passo=27,comp=46,larg=10)
ge=''.join(f'<g transform="translate({x} {y}) rotate({a})"><path d="M-9 0 C-10 -8 10 -8 9 0 C10 14 5 25 0 30 C-5 25 -10 14 -9 0Z"/></g>' for x,y,a in((246,892,158),(278,872,170),(314,866,182),(350,876,196)))
for x,y,a in((240,898,158),(277,878,170),(317,872,182),(356,884,196)):
    td=o.mask(f'<g transform="translate({x} {y}) rotate({a})"><ellipse cx="0" cy="-14" rx="22" ry="31"/></g>'); o.poe(td,CHOC,13,20,assenta=9); o.pelo(td,dirE,CHOC2,passo=17,comp=26,larg=7,alt=3,borda=5)
o.poe(o.mask(ge),CREME,9,9,.7,assenta=5)
# ---------- cabeca
o.grupo='cabeca'
m=o.treme(o.mask(CAB%espf(orelha)),2,40,90); o.poe(m,CHOC,20,28); o.pelo(m,radial(800,640),CHOC2,passo=25,comp=40,larg=9)
o.poe(o.mask(CAB%espf(orin)),'#b98a63',6,14,.5)
mc=o.treme(o.mask(CAB%P(cabeca)),2,50,92); o.poe(mc,CHOC,32,70)
o.pelo(mc,radial(790,690),CHOC2,passo=25,comp=46,larg=9.5)
# oculos creme: arco sobre o olho, desce pela bochecha e encontra o focinho
oc='M764 612 C752 570 724 548 684 548 C632 550 598 590 594 644 C592 700 614 752 648 784 C672 806 700 822 726 828 L760 780 C726 770 706 752 702 730 C664 726 636 698 638 654 C642 612 668 590 700 592 C728 594 744 606 764 612Z'
mo=o.treme(o.mask(CAB%esp(oc)),3,26,94); o.poe(mo,CREME,6,14,.5)
o.pelo(mo,radial(790,690),'#f8e9ca',passo=21,comp=38,larg=8,varia=.07,borda=3)
# focinho
foc=P('M800 672 C858 672 902 706 914 762 C924 826 880 886 800 888 C720 886 676 826 686 762 C698 706 742 672 800 672Z')
mf=o.treme(o.mask(CAB%foc),2,30,96); o.poe(mf,'#ecd2a2',24,60,.55)
o.pelo(mf,radial(800,725),'#f6e4c0',passo=22,comp=32,larg=8,alt=3,varia=.07)
o.poe(o.mask(CAB%P('M800 690 C842 688 866 704 862 728 C856 756 824 770 800 772 C776 770 744 756 738 728 C734 704 758 688 800 690Z')),PRETO,18,26,.95)
o.poe(o.mask(CAB%esp('M770 736 C762 724 776 716 788 724 C792 734 782 744 770 736Z')),'#050302',0,6,.1,assenta=2)
if humor=='preocupa':
    o.poe(o.mask(CAB%T('M800 772 L800 804 M740 838 C764 812 836 812 860 838',10)),CHOC,6,5,.6,assenta=3)
elif humor=='feliz':
    o.poe(o.mask(CAB%P('M716 800 C770 822 830 822 884 800 C880 880 846 896 800 896 C754 896 720 880 716 800Z')),'#5a1a1f',5,10,.5,assenta=3)
    o.poe(o.mask(CAB%P('M752 868 C770 846 830 846 848 868 C834 890 766 890 752 868Z')),FRUTA,5,9,.7,assenta=3)
    o.poe(o.mask(CAB%T('M800 772 L800 812 M706 794 C760 822 840 822 894 794',10)),CHOC,6,5,.6,assenta=3)
else:
    o.poe(o.mask(CAB%T('M800 772 L800 806 C786 842 728 842 708 790 M800 806 C814 842 872 842 892 790',10)),CHOC,6,5,.6,assenta=3)
    o.poe(o.mask(CAB%P('M766 834 C786 834 794 822 800 812 C806 822 814 834 834 834 C830 874 770 874 766 834Z')),FRUTA,5,9,.7,assenta=3)
# olhos: ambar, pupila, palpebra
olho=lambda s,dx=0,dy=0:CAB%''.join(s%(x+dx,646+dy) for x in(694,906))
if humor in('feliz','pisca'):
    o.poe(o.mask(CAB%(T('M656 662 C668 618 722 618 734 662',15)+T('M866 662 C878 618 932 618 944 662',15)) if humor=='feliz' else CAB%(T('M656 640 C668 670 722 670 734 640',14)+T('M866 640 C878 670 932 670 944 640',14))),PRETO,8,7,.8,assenta=4)
else:
    o.poe(o.mask(olho('<ellipse cx="%d" cy="%d" rx="37" ry="41"/>')),PRETO,13,26,.95,assenta=6)
    o.poe(o.mask(olho('<ellipse cx="%d" cy="%d" rx="26" ry="30"/>',-2,1)),'#9a5a22',2,10,.95,assenta=5)
    o.poe(o.mask(olho('<ellipse cx="%d" cy="%d" rx="18" ry="22"/>',-4,1)),'#0c0605',2,10,.95,assenta=5)
    o.poe(o.mask(olho('<circle cx="%d" cy="%d" r="9"/>',-13,-13)),'#ffffff',4,8,.8,assenta=2)
    o.poe(o.mask(olho('<circle cx="%d" cy="%d" r="4.5"/>',6,14)),'#ffffff',2,4,.8,assenta=2)
    o.poe(o.mask(CAB%esp('M650 640 C654 596 724 584 740 634 C716 608 678 610 650 640Z')),CHOC2,9,8,.6,assenta=3)
if humor=='preocupa': o.poe(o.mask(CAB%(T('M640 612 C668 580 700 570 734 566',15)+T('M960 612 C932 580 900 570 866 566',15))),CHOC2,9,7,.6,assenta=3)
# chapeu
H_=lambda s:CAB%(chapeu%s)
o.poe(o.treme(o.mask(H_(copa)),2,60,100),BRANCO,34,64,.55)
for q,(d_,w_) in enumerate((('M664 184 C650 214 652 250 676 268',12),('M944 180 C954 214 950 250 926 268',12),('M716 384 C704 330 706 290 724 244',11),('M800 392 C796 330 796 280 802 214',11),('M884 384 C896 330 894 290 876 244',11))):
    o.poe(o.mask(H_(T(d_,w_))),'#efe5d2',5,6,.55,assenta=4)
o.poe(o.mask(H_(faixa)),BRANCO,16,20,.6)
o.poe(o.mask(H_(T('M632 440 C740 478 860 478 968 440',11))),FRUTA,6,5.5,.7,assenta=3)
o.poe(o.mask(H_(T('M638 388 C740 418 862 418 962 388',11))),FRUTA,6,5.5,.7,assenta=3)
trigo=''.join(f'<ellipse cx="{800+sx*(18+i*17)}" cy="{432-i*2.2+(-7 if u else 7)}" rx="11" ry="5.5" transform="rotate({sx*(-28 if u else 28)*1} {800+sx*(18+i*17)} {432-i*2.2+(-7 if u else 7)})"/>' for sx in(-1,1) for i in range(5) for u in(0,1))
o.poe(o.mask(H_(trigo)),CROSTA,6,5,.7,assenta=2)
if saida.endswith('.webp'):   # recorte para o jogo: sombra curta assada junto, sem a toalha
    from forno import Bisc
    if CAMADA in('braco','cabeca'): o.recorte=recorte
    o.sil=SIL.astype(np.float32); Bisc.assa(o,saida,corta=True,larg=int(sys.argv[4]) if len(sys.argv)>4 else 760); sys.exit()
# ---------- pano de linho
Y,X=np.mgrid[0:o.h,0:o.w].astype(np.float32)/esc
wx=X+3*o.ruido(300,2,201); wy=Y+3*o.ruido(300,2,202); p=5.2
fx,fy=np.sin(2*np.pi*wx/p/2),np.sin(2*np.pi*wy/p/2)
tr=np.where(fx*fy>0,np.abs(np.sin(np.pi*wx/p)),np.abs(np.sin(np.pi*wy/p)))
base=np.array([126,160,164])/255.; fio=1+.10*o.ruido(5,1,203)+.05*o.ruido(200,3,204)
cf=np.ones((o.h,o.w,3))*base
for x0 in(60,96,1484,1520): cf[(np.abs(wx-x0)<(11))]=np.array([238,230,212])/255.
cf=cf*(fio*(.86+.18*tr))[...,None]
fa=o.ruido(3,2,205)*.5+.5; reg=np.clip(o.ruido(330,3,206)-.55,0,1)
flour=np.clip(np.clip(o.ruido(330,3,206)-.35,0,1.4)*.42*(.72+.28*o.ruido(14,3,208))+np.clip(o.ruido(4,1,209)-2.1,0,1)*.8,0,.8)*(.55+.45*tr)
cf=cf*(1-flour[...,None])+np.array([.97,.95,.9])*flour[...,None]
fal=tr*1.6+5*o.ruido(420,2,207)+flour*1.5
# migalhas
r=np.random.default_rng(5); mig=''
for _ in range(46):
    x,y=r.uniform(30,1570),r.uniform(30,1970); s=r.uniform(3,10)
    mig+='<path d="M'+' L'.join(f'{x+s*r.uniform(.6,1.2)*np.cos(a):.1f} {y+s*r.uniform(.6,1.2)*np.sin(a):.1f}' for a in np.linspace(0,5.6,8))+'Z"/>'
mm=o.mask(mig)*(1-SIL); fal+=np.sqrt(edt(mm>.5)/esc)*4*(mm>.3); cf=cf*(1-mm[...,None])+np.array([.80,.56,.29])*mm[...,None]
img=o.luz((np.clip(cf,0,1)**2.2).astype(np.float32),fal.astype(np.float32),SIL)
vin=1-.16*(((X/W-.45)**2+(Y/H-.42)**2)*2)
img=img*vin[...,None]
cv2.imwrite(saida,(np.clip(img,0,1)[...,::-1]*255+np.random.default_rng(1).uniform(0,1,img.shape)).clip(0,255).astype(np.uint8))
b=(np.clip(img/vin[...,None],0,1)[...,::-1]*255).astype(np.uint8)
cv2.imwrite(saida.replace('.png','-recorte.png'),np.dstack([b,(SIL*255).astype(np.uint8)]))
