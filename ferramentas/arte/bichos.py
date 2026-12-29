"""Os ajudantes do Gabriel em biscoito: olinguito, anta-da-montanha, galo-da-serra-andino (fêmea) e quati-da-montanha."""
import sys, numpy as np
from forno import *
baixo = lambda x, y: np.pi / 2
rad = lambda cx, cy: (lambda x, y: np.arctan2(y - cy, x - cx))

def olho(o, x, y, r, iris='#5a3316', branco=.24):
    o.poe(o.mask(C(x, y, r)), PRETO, 11, r * .8, .95, assenta=5)
    o.poe(o.mask(C(x, y, r * .74)), iris, 2, 8, .95, assenta=4)
    o.poe(o.mask(C(x, y, r * .5)), '#0c0605', 2, 8, .95, assenta=4)
    o.poe(o.mask(C(x - r * .3, y - r * .32, r * branco)), '#ffffff', 3, 6, .8, assenta=2)

def olinguito(esc, saida):
    """Bassaricyon neblina: cabeça redonda, focinho curto, orelha pequena, pelo lanoso castanho-alaranjado, cauda longa e cheia"""
    o = Bisc(1030, 1170, esc, ox=80, oy=40); PEL, FIO, CL = '#8a4a22', '#b56a34', '#dca468'
    cauda = 'M610 930 C760 960 850 870 836 740 C826 640 770 590 716 612 C668 634 690 690 726 716 C764 748 744 832 650 822 C606 818 590 850 586 880Z'
    corpo = 'M430 520 C310 540 250 690 262 840 C270 950 330 1000 430 1000 C540 1000 610 950 616 840 C624 690 560 540 430 520Z'
    cab = 'M430 190 C560 186 640 270 640 380 C640 490 550 560 430 560 C310 560 220 490 220 380 C220 270 300 186 430 190Z'
    ore = C(262, 246, 50) + C(598, 246, 50)
    be = 'M300 610 C240 640 190 700 176 770 C172 812 214 826 240 796 C262 760 300 730 340 712Z'
    bd = 'M560 610 C620 640 668 700 684 770 C688 812 646 826 620 796 C598 760 560 730 520 712Z'
    pes = EL(350, 1000, 74, 38) + EL(510, 1000, 74, 38)
    pa = R(150, 300, 26, 640, 10) + P('M92 120 C92 90 234 90 234 120 L240 320 C230 350 96 350 86 320Z')
    pa = G('rotate(-4 163 600) translate(34 10)', pa)
    len_ = 'M226 300 C260 190 340 150 430 150 C520 150 600 190 634 300 C540 256 320 256 226 300Z'
    o.massa(P(cauda) + P(corpo) + P(cab) + ore + P(be) + P(bd) + pes + pa + P(len_), 34, fecha=60)
    o.g(pa, '#c98f4e', 12, 12, .3); o.g(G('rotate(-4 163 600) translate(34 10)', T('M120 140 L120 310 M163 135 L163 312 M206 140 L206 310', 4)), '#a86f34', 2, 2, .2, treme=0)
    m = o.g(P(cauda), PEL, 20, 30, .45); o.pelo(m, lambda x, y: np.arctan2(y - 780, x - 720) + 1.9, FIO, passo=24, comp=48, larg=9)
    o.g(pes, PEL, 14, 20, .45)
    m = o.g(P(corpo), PEL, 24, 40, .45); o.pelo(m, baixo, FIO, passo=24, comp=44, larg=9)
    m = o.g(P('M430 560 C360 580 330 680 336 780 C342 870 380 900 430 900 C480 900 518 870 524 780 C530 680 500 580 430 560Z'), CL, 8, 20, .45); o.pelo(m, baixo, '#efc48c', passo=22, comp=38, larg=8, varia=.1)
    # avental menta curto
    av = 'M306 760 C390 790 470 790 554 760 L584 930 C500 970 360 970 276 930Z'
    o.g(P(av), MENTA, 13, 18); o.g(T('M306 762 C390 792 470 792 554 762', 16), BRANCO, 7, 8, treme=0)
    o.g(''.join(C(x, y, 7) for x, y in ((330, 850), (380, 875), (430, 884), (480, 875), (530, 850), (350, 910), (405, 925), (460, 925), (512, 910))), BRANCO, 3, 6, treme=0)
    m = o.g(ore, PEL, 16, 20, .45); o.g(C(264, 250, 28) + C(596, 250, 28), CL, 5, 10, .4)
    m = o.g(P(cab), PEL, 32, 70, .45); o.pelo(m, rad(430, 430), FIO, passo=23, comp=40, larg=9)
    m = o.g(P('M430 402 C500 402 540 440 536 486 C530 532 480 548 430 548 C380 548 330 532 324 486 C320 440 360 402 430 402Z'), CL, 18, 40, .5); o.pelo(m, rad(430, 440), '#efc48c', passo=21, comp=28, larg=7, alt=3, varia=.08)
    o.g(P('M430 410 C458 408 476 420 470 438 C464 458 444 466 430 466 C416 466 396 458 390 438 C384 420 402 408 430 410Z'), '#5b3428', 13, 16, .95, treme=0)
    o.g(T('M430 466 L430 488 C418 510 384 508 372 488 M430 488 C442 510 476 508 488 488', 8), CHOC, 5, 4, .6, treme=0)
    olho(o, 330, 366, 40); olho(o, 530, 366, 40)
    # lenço de padeiro
    o.g(P(len_), MORANGO, 16, 24); o.g(''.join(C(x, y, 8) for x, y in ((300, 236), (350, 200), (410, 186), (470, 190), (530, 206), (574, 240), (380, 236), (450, 232), (510, 246))), BRANCO, 3, 6, treme=0)
    for a, b in ((be, 210), (bd, 650)):
        m = o.g(P(a), PEL, 20, 26, .45); o.pelo(m, lambda x, y, b=b: 2.3 if b < 400 else .85, FIO, passo=22, comp=38, larg=8)
    o.g(''.join(G(f'translate({x} 806) rotate({r})', P('M-6 -6 C-7 -12 7 -12 6 -6 C6 6 3 14 0 18 C-3 14 -6 6 -6 -6Z')) for x, r in ((186, 20), (206, 8), (226, -8), (634, 8), (654, -8), (674, -20))), CREME, 6, 6, .7, treme=0)
    return o.assa(saida, corta=True, larg=640)

def anta(esc, saida):
    """Tapirus pinchaque: pelagem lanosa quase preta, tromba curta, lábios e bordas das orelhas brancos; carrega farinha"""
    o = Bisc(1290, 1040, esc, ox=40, oy=30); PEL, FIO = '#33241f', '#54403a'
    corpo = 'M330 400 C450 330 720 320 880 380 C1010 430 1060 540 1040 660 C1020 760 900 780 700 776 C500 780 370 760 320 660 C280 560 280 450 330 400Z'
    cab = 'M420 330 C360 250 250 230 180 290 C130 336 104 400 92 470 C84 530 100 580 128 584 C160 586 160 540 176 520 C220 560 300 570 370 540 C450 500 470 410 420 330Z'
    ps = ''.join(P(f'M{x} 680 L{x-8} 890 C{x-8} 918 {x+86} 918 {x+84} 890 L{x+92} 680Z') for x in (360, 480, 820, 930))
    ore = P('M330 280 C310 210 330 160 370 150 C410 170 420 230 396 290Z') + P('M250 262 C224 206 236 156 270 142 C308 158 322 210 312 262Z')
    rab = 'M1030 480 C1070 480 1086 510 1070 540 L1030 530Z'
    saco = 'M560 190 C600 170 830 170 870 190 C900 260 906 380 884 450 C800 474 640 474 548 450 C526 380 530 260 560 190Z'
    saco2 = 'M560 190 C600 160 630 120 620 96 C680 110 750 110 812 96 C800 120 830 160 870 190Z'
    o.massa(P(corpo) + P(cab) + ps + ore + P(rab) + P(saco) + P(saco2), 34, fecha=60)
    o.g(ps, '#2a1d19', 16, 24, .4); o.g(''.join(R(x + k * 28 - 6, 884, 25, 26, 8) for x in (360, 480, 820, 930) for k in range(3)), '#8f7a66', 6, 7, .5, treme=0)
    o.g(P(rab), PEL, 10, 14)
    m = o.g(P(corpo), PEL, 30, 70, .4); o.pelo(m, lambda x, y: .25 + (y - 400) / 420, FIO, passo=24, comp=44, larg=9, varia=.3)
    # sacos de farinha
    m = o.g(P(saco), '#ead9b6', 34, 60, .15); o.alt += m * o.ruido(7, 2, 8) * 1.2
    o.g(P(saco2), '#e0cca4', 20, 26, .15); o.g(T('M566 196 C640 214 790 214 866 196', 15), MORANGO, 9, 7, treme=0)
    o.g(TX(716, 350, 'FARINHA', 74), AZUL, 5, 5, .5, treme=0); o.g(T('M716 440 L716 372 M716 420 C690 418 684 398 684 390 C706 392 716 404 716 420 C742 418 748 398 748 390 C726 392 716 404 716 420', 8), CROSTA, 5, 4, treme=0)
    o.g(T('M548 440 C530 560 560 680 640 776 M884 440 C906 560 880 690 820 776', 20), '#8a5a34', 9, 9, .3)
    o.g(P('M380 280 C470 300 520 400 500 500 C486 570 430 610 350 610 C330 590 320 570 318 540 L400 330Z'), MENTA, 16, 22)
    o.g(''.join(C(x, y, 7) for x, y in ((452, 330), (480, 380), (490, 440), (478, 500), (446, 552), (396, 584))), BRANCO, 3, 6, treme=0)
    m = o.g(ore, PEL, 14, 16, .4); o.g(T('M330 280 C310 210 330 160 370 150 C410 170 420 230 396 290 M250 262 C224 206 236 156 270 142 C308 158 322 210 312 262', 13), BRANCO, 7, 6)
    m = o.g(P(cab), PEL, 34, 60, .4); o.pelo(m, lambda x, y: np.arctan2(y - 380, x - 330), FIO, passo=22, comp=36, larg=8, varia=.3)
    o.g(P('M92 500 C84 540 100 584 128 584 C160 586 160 540 178 520 C214 548 258 560 300 558 C262 590 200 590 172 566 C160 606 104 612 88 566 C82 540 84 516 92 500Z'), BRANCO, 9, 12)
    o.g(EL(104, 474, 9, 13, 10), '#120b09', 0, 5, .2, treme=0)
    o.g(T('M190 540 C230 566 270 566 306 548', 6), '#120b09', 2, 3, treme=0)
    olho(o, 262, 384, 27, '#6b431f'); o.g(T('M228 352 C246 334 282 334 298 352', 9), FIO, 7, 5, treme=0)
    # lenço no pescoço
    return o.assa(saida, corta=True, larg=820)

def galo(esc, saida):
    """Rupicola peruvianus, fêmea: castanho-avermelhada, crista pequena em leque sobre o bico, olho claro; com a cesta de compras"""
    o = Bisc(960, 1100, esc, ox=20, oy=40); PEL, FIO, ASA = '#97432b', '#b95c3d', '#6f3424'
    corpo = 'M300 420 C230 520 220 640 300 730 C380 800 500 790 580 720 C660 640 720 600 830 610 C850 570 800 530 720 510 C620 480 560 420 520 370Z'
    cab = 'M410 170 C520 170 580 260 566 360 C556 440 490 480 410 474 C330 468 280 410 286 320 C292 230 330 170 410 170Z'
    crista = 'M286 330 C240 290 220 220 256 160 C300 100 400 90 470 130 C500 150 500 180 480 200 C400 200 330 240 300 330Z'
    bico = 'M296 326 C250 326 210 344 196 376 C216 392 262 398 300 386Z'
    asa = 'M420 480 C520 470 640 540 740 600 C700 660 580 720 470 690 C380 660 360 560 420 480Z'
    cesta = 'M190 760 L620 760 C616 860 590 920 560 940 L250 940 C220 920 196 860 190 760Z'
    alca = T('M240 770 C250 620 560 620 570 770', 24)
    o.massa(P(corpo) + P(cab) + P(crista) + P(bico) + P(cesta) + alca + EL(300, 750, 70, 60) + EL(500, 740, 90, 50), 34, fecha=70)
    m = o.g(P(corpo), PEL, 26, 60, .45); o.pelo(m, lambda x, y: .5 + (x - 300) / 1200, FIO, passo=25, comp=40, larg=14, alt=4)
    m = o.g(P(asa), ASA, 14, 30, .5)
    for k, (d, c) in enumerate((('M450 520 C560 520 650 570 730 604', '#8b452f'), ('M430 566 C540 580 620 610 690 636', '#8b452f'), ('M436 616 C520 640 580 650 630 664', '#8b452f'))): o.g(T(d, 20), c, 7, 9, .5)
    m = o.g(P(crista), '#ab4f33', 24, 40, .45); o.pelo(m, lambda x, y: np.arctan2(y - 300, x - 420), '#cd7350', passo=20, comp=44, larg=8)
    m = o.g(P(cab), PEL, 30, 60, .45); o.pelo(m, rad(330, 350), FIO, passo=23, comp=36, larg=11, alt=4)
    o.g(P(bico), '#3b2a26', 16, 20, .8); o.g(P('M200 372 C220 350 250 336 290 334 C256 346 226 356 206 376Z'), '#d9a441', 4, 5, .6, treme=0); o.g(T('M202 378 C236 374 270 370 300 366', 5), '#120b09', 1, 3, treme=0)
    o.g(C(386, 306, 40), '#7c3522', 5, 10, .4, treme=0); olho(o, 386, 306, 32, '#cfe0e6', .2)
    # pés e cesta com pães
    o.pao(G('translate(330 750) rotate(-24)', EL(0, 0, 120, 38)), ''.join(G('translate(330 750) rotate(-24)', EL(x, -6, 7, 24, 26)) for x in (-60, -14, 32, 74)))
    o.pao(G('translate(480 744) rotate(14)', EL(0, 0, 104, 46)), G('translate(480 744) rotate(14)', EL(-30, -8, 7, 26, 30) + EL(10, -8, 7, 28, 30) + EL(48, -6, 6, 22, 30)))
    m = o.g(P(cesta), '#b98046', 20, 26, .25)
    for j in range(5):
        for i in range(12):
            x, y = 214 + i * 34 + (17 if j % 2 else 0), 790 + j * 33
            if x < 596 - j * 6 and x > 204 + j * 6: o.g(EL(x, y, 17, 11), '#d9a463', 6, 8, .3, treme=0)
    o.g(T('M186 768 L624 768', 26), '#9c6430', 12, 11, .3); o.g(alca, '#9c6430', 13, 11, .3)
    o.g(P('M250 770 L360 770 L330 850 L290 846Z'), MORANGO, 6, 10); o.g(''.join(C(x, y, 6) for x, y in ((284, 792), (320, 796), (302, 822))), BRANCO, 2, 5, treme=0)
    return o.assa(saida, corta=True, larg=640)

def quati(esc, saida):
    """Nasuella olivacea: pardo-acinzentado, focinho comprido e arrebitado, orelhas pequenas, cauda curta com anéis"""
    o = Bisc(1010, 1160, esc, ox=40, oy=40); PEL, FIO, CL = '#6e5a48', '#94795d', '#cdb390'
    cauda = 'M560 900 C680 900 760 820 770 700 C774 640 740 600 706 620 C680 640 700 700 680 760 C660 816 610 840 556 840Z'
    corpo = 'M430 500 C320 530 270 680 280 830 C290 950 340 1000 430 1000 C530 1000 590 950 596 830 C604 680 540 530 430 500Z'
    cab = 'M470 190 C560 190 620 260 616 350 C612 440 540 500 450 496 C390 494 350 470 320 440 C270 440 210 420 160 380 C130 350 126 310 150 300 C176 292 190 316 220 326 C260 336 300 320 330 290 C360 230 410 190 470 190Z'
    ore = C(560, 214, 44) + C(430, 186, 40)
    be = 'M330 600 C270 640 236 720 260 790 C276 826 320 820 326 780 C330 740 350 710 390 690Z'
    bd = 'M540 590 C620 610 690 560 700 480 C704 440 660 430 644 466 C630 510 590 530 530 520Z'
    pes = EL(350, 1002, 72, 36) + EL(516, 1002, 72, 36)
    placa = G('rotate(8 700 340)', R(610, 250, 200, 150, 18))
    o.massa(P(cauda) + P(corpo) + P(cab) + ore + P(be) + P(bd) + pes + placa + R(690, 390, 20, 80), 34, fecha=60)
    m = o.g(P(cauda), PEL, 18, 26, .4); 
    for d in ('M600 836 L616 900', 'M668 786 L712 836', 'M694 706 L768 726', 'M700 640 L752 630'): o.g(T(d, 30), '#3c2f27', 8, 12, .4, dentro=m)
    o.pelo(m, lambda x, y: -.9, FIO, passo=24, comp=34, larg=7, alt=3)
    o.g(pes, '#3c2f27', 14, 18, .4)
    m = o.g(P(corpo), PEL, 24, 44, .4); o.pelo(m, baixo, FIO, passo=24, comp=42, larg=9)
    av = 'M340 610 C400 636 470 636 530 610 C540 680 570 720 594 750 C606 830 600 900 586 940 C500 976 370 976 290 940 C274 900 270 830 284 750 C310 720 332 680 340 610Z'
    o.g(T('M348 620 C340 560 360 520 390 500 M522 620 C530 560 520 530 500 505', 20), AZUL, 8, 9); o.g(P(av), AZUL, 14, 20)
    o.g(T('M290 760 C380 790 500 790 588 760', 14), BRANCO, 7, 7, treme=0); o.g(TX(436, 890, 'Anselmo', 64, 'Pacifico'), BRANCO, 6, 5, treme=0)
    o.g(ore, PEL, 14, 18, .4); o.g(C(562, 216, 24) + C(430, 188, 21), CL, 4, 9, .4)
    m = o.g(P(cab), PEL, 32, 54, .4); o.pelo(m, rad(330, 370), FIO, passo=22, comp=34, larg=8)
    m = o.g(P('M330 436 C270 440 210 420 164 382 C140 356 136 326 152 312 C180 330 200 350 240 356 C300 364 350 360 400 390 C430 420 420 470 390 482 C366 474 346 458 330 436Z'), CL, 10, 20, .4); o.pelo(m, lambda x, y: .3, '#e3cca8', passo=20, comp=26, larg=7, alt=3, varia=.08)
    o.g(EL(144, 318, 27, 23, -30), PRETO, 15, 18, .95, treme=0); o.g(T('M196 396 C240 424 290 430 330 420', 7), CHOC, 3, 3, treme=0)
    o.g(EL(436, 270, 34, 15, 30) + EL(442, 366, 30, 13, -14), CL, 5, 8, .4); olho(o, 420, 318, 30, '#6b431f')
    m = o.g(P(be), PEL, 20, 26, .4); o.pelo(m, lambda x, y: 2, FIO, passo=22, comp=36, larg=8)
    o.g(R(690, 390, 20, 96, 6), '#a86f34', 9, 8, .3); o.g(placa, BRANCO, 14, 16); o.g(G('rotate(8 700 340)', T('M624 264 L796 264 L796 386 L624 386Z', 6)), MENTA2, 4, 3, treme=0)
    o.g(G('rotate(8 700 340)', TX(710, 350, 'R$ ?', 74)), MENTA2, 7, 6, .7, treme=0)
    m = o.g(P(bd), PEL, 20, 26, .4); o.pelo(m, lambda x, y: -.6, FIO, passo=22, comp=34, larg=8)
    return o.assa(saida, corta=True, larg=640)

if __name__ == '__main__':
    esc = float(sys.argv[1]); dest = sys.argv[2]
    for n in sys.argv[3:] or ('olinguito', 'anta', 'galo', 'quati'): globals()[n](esc, f'{dest}/{n}.webp'); print(n)
