"""Peças da interface em biscoito: botões, opções, pedaços do preço, telhado, paredes, placa do nome, selos e a toalha.
python3 pecas.py DESTINO [nome ...]"""
import sys
from forno import *
D = sys.argv[1] if len(sys.argv) > 1 else '../../img'

def nove(nome, cor, w=420, h=240, r=46, aro=None, alt=16, borda=15, extra=None, esc=1.0):
    """fatia de nove: a massa em volta, o glacê no meio; a borda da fatia tem 60 px"""
    o = Bisc(w, h, esc, sum(map(ord, nome)) % 97)
    o.massa(R(9, 6, w - 26, h - 26, r), 0, 18, 13, 1.8, assado=.9)
    d = o.g(R(9 + borda, 6 + borda, w - 26 - 2 * borda, h - 26 - 2 * borda, r - borda + 2), cor, alt, 15, .55, 1.0, 6, var=.012)
    if aro: o.g(o.anel(o.mask(R(9 + borda + 7, 6 + borda + 7, w - 40 - 2 * borda, h - 40 - 2 * borda, max(6, r - borda - 6))), 7), aro, 7, 4, .7, 0, 3)
    if extra: extra(o, d)
    o.assa(f'{D}/{nome}.webp', q=92)

def quebra(x, y0, y1, sem, lado):
    r = np.random.default_rng(sem); n = 9; pts = [(x + r.uniform(-9, 9), y0 + (y1 - y0) * i / n) for i in range(n + 1)]
    return pts if lado else pts[::-1]

def pedaco(nome, cor, granul=None):
    w, h = 420, 220; o = Bisc(w, h, 1, 5)
    def forma(m):
        a = quebra(16 + m, 10 + m, h - 26 - m, 4, 0); b = quebra(w - 26 - m, 10 + m, h - 26 - m, 9, 1)
        return P('M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in b + a) + 'Z')
    o.massa(forma(0), 0, 20, 11, 1.2, assado=.75); m = o.g(forma(14), cor, 13, 12, .55, .8, 5, var=.012)
    if granul:
        f = o.mask(R(20, 14, 62, h - 44) + R(w - 88, 14, 62, h - 44)) * m; o.confeito(f, 26, granul, 7)
    o.assa(f'{D}/{nome}.webp', q=92)

def telhado():
    w, h = 1640, 430; o = Bisc(w, h, 1, 3)
    cham = R(1240, 24, 130, 250, 10)
    tel = P('M820 40 C860 40 880 60 900 74 L1590 326 C1626 344 1610 396 1566 396 L74 396 C30 396 14 344 50 326 L740 74 C760 60 780 40 820 40Z')
    o.massa(cham + tel, 0, 24, 18, 2.4)
    o.g(R(1252, 40, 106, 226, 6), '#b9573f', 12, 14); o.g(''.join(R(1258 + i * 34 + (14 if j % 2 else 0), 62 + j * 26, 28, 18, 4) for j in range(8) for i in range(3) if 1258 + i * 34 + (14 if j % 2 else 0) < 1330), '#d0745a', 5, 6, treme=0)
    dentro = P('M820 66 C846 66 868 84 886 92 L1560 340 C1580 350 1574 372 1554 372 L86 372 C66 372 60 350 80 340 L754 92 C772 84 794 66 820 66Z')
    di = o.mask(dentro)
    # telhas de glacê em escama, de baixo para cima
    for j in range(8, -1, -1):
        y = 92 + j * 34; fs = ''.join(P(f'M{x} {y-20} L{x+78} {y-20} L{x+78} {y+14} C{x+78} {y+44} {x} {y+44} {x} {y+14}Z') for x in range(-40 + (39 if j % 2 else 0), 1660, 78))
        o.g(fs, (MORANGO, '#b8323e')[j % 2], 13, 15, .55, .8, 4, dentro=di)
    o.g(T('M62 356 L820 62 L1578 356', 30), BRANCO, 17, 15, .6, 2, 6)
    pingos = ''.join(P(f'M{x} 366 L{x+46} 366 C{x+48} {366 + a} {x+36} {376 + a} {x+23} {376 + a} C{x+10} {376 + a} {x-2} {366 + a} {x} 366Z') for x, a in zip(range(70, 1560, 46), [18, 34, 24, 42, 20, 30, 38, 22] * 5))
    o.g(pingos + R(60, 352, 1520, 26, 12), BRANCO, 14, 12, .6, .6, 5)
    o.g(P('M1236 40 C1236 14 1270 12 1286 22 C1306 8 1336 8 1346 24 C1376 18 1384 44 1370 52 L1240 52Z'), BRANCO, 14, 14)
    r = np.random.default_rng(4)
    for i, x in enumerate(range(160, 1500, 74)):
        y = 356 - (294 * (1 - abs(x - 820) / 758)); o.g(C(x, y, 11), (MENTA, OURO, ROSA, AZUL)[i % 4], 9, 9, .8, 0, 3)
    o.massa(P('M560 188 L1080 188 C1106 188 1112 206 1112 236 C1112 268 1104 282 1080 282 L560 282 C536 282 528 268 528 236 C528 206 534 188 560 188Z'), 0, 26, 14, 1.6)
    o.g(R(546, 204, 550, 64, 22), CHOC2, 10, 12); o.g(TX(820, 254, 'Padaria do Gabriel', 48, 'Pacifico'), BRANCO, 8, 6, .7, 0, 4)
    o.assa(f'{D}/telhado.webp', q=86)

def parede():
    o = Bisc(1100, 1100, 1, 8); o.massa(R(6, 6, 1078, 1078, 20), 0, 20, 16, 2)
    o.g(o.anel(o.mask(R(22, 22, 1046, 1046, 12)), 9), BRANCO, 9, 5, .6, 0, 3); o.sil[90:1010, 90:1010] = 0; o.assa(f'{D}/parede.webp', q=84, sombra=False)

def textura():
    # miolo de massa que se repete sem emenda: as bordas se fundem com o lado oposto
    from PIL import Image
    o = Bisc(1000, 1000, 1, 8); o.massa(R(4, 4, 992, 992, 1), 0, 20, 16, 2); o.assa(f'{D}/massa.webp', q=90)
    a = np.asarray(Image.open(f'{D}/massa.webp').convert('RGB')).astype(float)[180:860, 180:860]; n, f = 560, 120
    r = np.linspace(0, 1, f); a[:f] = a[:f] * r[:, None, None] + a[n:n + f] * (1 - r[:, None, None]); a = a[:n]
    a[:, :f] = a[:, :f] * r[None, :, None] + a[:, n:n + f] * (1 - r[None, :, None]); Image.fromarray(a[:, :n].clip(0, 255).astype('uint8')).save(f'{D}/massa.webp', quality=82)

def logo():
    o = Bisc(1100, 420, 1, 6); f = P('M120 60 C190 20 280 44 340 40 C520 20 700 24 800 44 C900 26 1000 50 1024 120 C1066 180 1060 270 1016 320 C960 386 860 366 780 372 C600 392 420 388 320 370 C220 390 110 372 72 300 C36 220 46 110 120 60Z')
    o.massa(f, 0, 26, 18, 2); o.g(o.mask(P('M130 82 C196 46 284 66 342 62 C520 44 700 48 798 66 C896 50 980 72 1002 130 C1038 184 1034 262 996 304 C948 360 858 342 780 350 C600 368 420 364 322 348 C226 366 126 350 94 290 C62 222 70 122 130 82Z')), MORANGO, 18, 26, .6, 1.4)
    o.g(TX(548, 262, 'Bear.price', 190, 'Pacifico'), BRANCO, 14, 11, .7, 0, 5)
    o.g(''.join(C(x, y, 8) for x, y in ((130, 140), (112, 200), (122, 262), (980, 140), (996, 200), (976, 262))), BRANCO, 6, 7, .7, 0, 3)
    o.assa(f'{D}/logo.webp', corta=True, larg=900)

def enfeites():
    def salva(o, n, l): o.assa(f'{D}/{n}.webp', corta=True, larg=l)
    o = Bisc(300, 300, 1, 2); cor = P('M150 250 C60 190 40 130 60 90 C84 50 136 60 150 100 C164 60 216 50 240 90 C260 130 240 190 150 250Z'); o.massa(cor, 16, 22, 15); m = o.g(cor, ROSA, 14, 20); o.confeito(m, 26); salva(o, 'enf-coracao', 200)
    o = Bisc(320, 340, 1, 4); b = P('M80 170 L240 170 L216 300 L104 300Z'); t = P('M70 176 C40 140 74 104 100 110 C104 60 160 40 180 74 C222 60 246 104 232 122 C270 130 268 176 246 180Z'); o.massa(b + t, 18, 22, 15); o.g(b, CHOC2, 14, 14); o.g(''.join(T(f'M{110 + i * 33} 186 L{120 + i * 26} 292', 6) for i in range(4)), '#8a5a3c', 5, 4, treme=0); m = o.g(t, MENTA, 18, 26); o.confeito(m, 22); o.g(C(166, 66, 17), MORANGO, 13, 14, .9); salva(o, 'enf-bolinho', 200)
    o = Bisc(320, 260, 1, 5); e = P('M60 60 L190 40 L270 130 L190 220 L60 200Z'); o.massa(e, 16, 22, 15); o.g(e, BRANCO, 14, 18); o.g(C(214, 130, 13), CHOC, 2, 9, treme=0); o.g(TX(122, 158, 'R$', 78, 'Baloo 2'), MORANGO, 9, 7, .7, 0, 3); salva(o, 'enf-etiqueta', 210)
    o = Bisc(300, 260, 1, 6); p = EL(150, 130, 110, 70); o.massa(p, 14, 18, 14); o.pao(p, EL(100, 118, 10, 36, 26) + EL(150, 112, 10, 38, 26) + EL(200, 116, 9, 34, 26)); salva(o, 'enf-pao', 200)
    # fio de rachadura consertada com glacê (GDD: o erro consertado continua visível)
    o = Bisc(520, 60, 1, 6); f = T('M10 30 L70 18 L120 42 L190 20 L250 40 L320 16 L380 40 L440 22 L510 32', 11); o.sil = o.mask(f); o.g(f, BRANCO, 9, 6, .7, 0, 0); salva(o, 'conserto', 420)

ICO = {
 'primeira': lambda: [(P('M150 86 L150 214 M108 128 L192 128'), BRANCO)] and [(G('rotate(-30 150 150)', R(96, 128, 108, 40, 18) + R(66, 140, 32, 16, 8) + R(202, 140, 32, 16, 8)), '#d9a463')],
 'ato-1': lambda: [(P('M84 178 C80 118 128 92 160 96 C206 96 232 132 220 178Z'), '#f0cf95'), (T('M118 140 C138 122 166 122 182 134', 8), '#d2a566')],
 'ato-2': lambda: [(P('M150 76 C196 116 208 146 200 178 C194 210 170 222 150 222 C130 222 106 210 100 178 C96 152 118 138 124 112 C138 122 144 130 146 142 C154 122 156 100 150 76Z'), '#e0702c'), (P('M150 150 C170 170 172 190 164 204 C158 214 142 214 136 204 C130 190 136 170 150 150Z'), OURO)],
 'ato-3': lambda: [(P('M76 112 L224 112 L212 216 L88 216Z'), '#cfe6ea'), (''.join(P(f'M{70 + i * 32} 86 L{102 + i * 32} 86 L{102 + i * 32} 112 C{102 + i * 32} 130 {70 + i * 32} 130 {70 + i * 32} 112Z') for i in (0, 2, 4)), MORANGO), (''.join(P(f'M{70 + i * 32} 86 L{102 + i * 32} 86 L{102 + i * 32} 112 C{102 + i * 32} 130 {70 + i * 32} 130 {70 + i * 32} 112Z') for i in (1, 3)), BRANCO), (EL(124, 184, 22, 14) + EL(174, 184, 22, 14), '#c98a4c')],
 'transferir': lambda: [(P('M80 128 L160 128 L160 96 L228 150 L160 204 L160 172 L80 172Z'), MENTA)],
 'calibrado': lambda: [(C(150, 150, 66), BRANCO), (C(150, 150, 44), MORANGO), (C(150, 150, 20), BRANCO)],
 'revisao': lambda: [(C(150, 150, 66), BRANCO), (T('M150 150 L150 108 M150 150 L180 164', 11), CHOC)],
 'sequencia': lambda: [(C(100, 160, 30), OURO), (C(150, 140, 30), ROSA), (C(200, 160, 30), MENTA)],
 'projeto': lambda: [(R(86, 80, 128, 144, 10), '#3b5a50'), (T('M106 112 L160 112 M106 140 L160 140 M106 168 L160 168 M106 196 L148 196', 8), BRANCO), (T('M178 112 L196 112 M178 140 L196 140 M178 168 L196 168 M178 196 L196 196', 8), OURO)],
 'cozinha': lambda: [(P('M96 176 C70 170 66 126 100 122 C106 86 194 86 200 122 C234 126 230 170 204 176Z'), BRANCO), (R(100, 178, 100, 30, 6), MORANGO)],
}
def selos():
    import os; os.makedirs(f'{D}/selos', exist_ok=True); fundos = (AZUL, CHOC2, MORANGO, '#4f9a7c')
    for k, (n, f) in enumerate(ICO.items()):
        o = Bisc(300, 300, .9, 10 + k); borda = ''.join(C(150 + 112 * np.cos(a), 150 + 112 * np.sin(a), 21) for a in np.linspace(0, 6.2832, 19)[:-1]) + C(150, 150, 116)
        o.massa(borda, 0, 22, 14, 1.4); o.g(C(150, 150, 104), fundos[k % 4], 13, 18)
        o.g(''.join(C(150 + 92 * np.cos(a), 150 + 92 * np.sin(a), 5) for a in np.linspace(0, 6.2832, 25)[:-1]), BRANCO, 5, 5, .7, 0, 2)
        for fr, c in f(): o.g(fr, c, 13, 13, .65, .6, 4)
        o.assa(f'{D}/selos/{n}.webp', larg=240)

def toalha():
    """linho azul que se repete sem emenda"""
    n = 416; p = 5.2; Y, X = np.mgrid[0:n, 0:n].astype(np.float32); r = np.random.default_rng(2)
    def rep(e):
        c = max(1, n // e); g = np.tile(r.standard_normal((c, c)).astype(np.float32), (3, 3)); return cv2.resize(g, (3 * n, 3 * n), interpolation=cv2.INTER_CUBIC)[n:2 * n, n:2 * n]
    wx, wy = X + rep(70) * 1.2, Y + rep(70) * 1.2; tr = np.where(np.sin(np.pi * wx / p) * np.sin(np.pi * wy / p) > 0, np.abs(np.sin(np.pi * wx / p)), np.abs(np.sin(np.pi * wy / p)))
    c = np.array([108, 146, 152]) * ((1 + .05 * rep(4) + .035 * rep(140)) * (.86 + .18 * tr))[..., None]
    f = np.clip(rep(120) - 1.1, 0, 1)[..., None] * .35; c = c * (1 - f) + np.array([240, 235, 224]) * f
    Image.fromarray(c.clip(0, 255).astype(np.uint8)).save(f'{D}/toalha.webp', quality=70, method=6)

F = {
 'botoes': lambda: (nove('btn-morango', '#a92c38'), nove('btn-menta', '#a5d9bf'), nove('btn-creme', '#f6e8cc')),
 'opcoes': lambda: (nove('opc', '#fbf2df', borda=12, r=36), nove('opc-sel', '#fbf2df', borda=12, r=36, aro=AZUL), nove('opc-certa', '#d8efe0', borda=12, r=36, aro=MENTA2), nove('opc-errada', '#f6d9d6', borda=12, r=36, aro=MORANGO)),
 'placa': lambda: (nove('placa', '#5b3423', 420, 200, 40, borda=11), nove('placa-creme', '#f6e8cc', 420, 200, 40, borda=10)),
 'pedacos': lambda: (pedaco('ped-custo', '#6a4029'), pedaco('ped-taxa', '#c23a45'), pedaco('ped-sobra', '#a5d9bf', (MORANGO, OURO, '#ffffff', AZUL)), pedaco('ped-massa', '#e9bb7c')),
 'telhado': telhado, 'parede': parede, 'textura': textura, 'logo': logo, 'enfeites': enfeites, 'selos': selos, 'toalha': toalha}
if __name__ == '__main__':
    for n in sys.argv[2:] or F: F[n]()
