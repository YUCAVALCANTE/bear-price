"""Forno: assa qualquer biscoito com a técnica de glace.py (relevo + luz) e devolve PNG/WebP com fundo transparente.
Cada peça é uma lista de camadas (forma SVG, cor, altura). Três pontos: massa crua, contorno e glacê completo."""
import numpy as np, cv2, glace
from glace import Obra, edt
from PIL import Image

CHOC, CHOC2, CREME, BRANCO = '#4b2a1b', '#6a4029', '#f1dcb4', '#fbf5e9'
MORANGO, MORANGO2, CROSTA, PRETO, AZUL = '#c23a45', '#8e2230', '#c47f34', '#1d100c', '#2f5d6b'
MENTA, MENTA2, ROSA, OURO, MASSA = '#8fcdb0', '#4f9a7c', '#eda9ad', '#e0a02c', '#dba760'
P = lambda d: f'<path d="{d}"/>'
T = lambda d, w: f'<path fill="none" stroke="#fff" stroke-width="{w}" d="{d}"/>'
C = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}"/>'
EL = lambda x, y, a, b, rot=0: f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" transform="rotate({rot} {x} {y})"/>'
R = lambda x, y, w, h, r=0: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>'
G = lambda t, s: f'<g transform="{t}">{s}</g>'
TX = lambda x, y, s, tam, fonte='Baloo 2', anc='middle': f'<text x="{x}" y="{y}" text-anchor="{anc}" font-family="{fonte}" font-size="{tam}">{s}</text>'


class Bisc(Obra):
    def __init__(s, w, h, esc=1.0, semente=7, ox=0, oy=0):
        glace.W, glace.H, glace.OX, glace.OY = w, h, ox, oy
        super().__init__(esc, semente); s.sil = np.zeros((s.h, s.w), np.float32)

    def massa(s, forma, borda=0, alt=24, raio=20, treme=1.6, fecha=0, assado=1.0, cor=(226, 172, 104)):
        """a base assada; borda = quanto a massa passa da forma"""
        m = s.mask(forma) if isinstance(forma, str) else forma
        d = edt(m < .5) / s.e - edt(m > .5) / s.e
        b = np.clip((borda - d + treme * s.ruido(26, 3, 3)) * s.e + .5, 0, 1).astype(np.float32)
        if fecha:
            k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(fecha * s.e) | 1,) * 2)
            b = np.maximum(b, cv2.morphologyEx(b, cv2.MORPH_CLOSE, k)); b = cv2.GaussianBlur(b, (0, 0), 1)
        d = edt(b > .5) / s.e
        n1, n2, n3 = s.ruido(60, 4, 11), s.ruido(9, 3, 12), s.ruido(260, 3, 13)
        c0, c1 = np.array(cor) / 255., np.array([168, 98, 44]) / 255.
        f = np.clip(np.clip(1 - d / 30, 0, 1) ** 1.5 * .85 * assado + .10 * n3 + .07 * n1 + .04 * n2, 0, 1)[..., None]
        s.poe(b, (c0 * (1 - f) + c1 * f).astype(np.float32), alt=alt, raio=raio, brilho=.10, assenta=0)
        s.alt += b * (1.1 * n2 + 1.3 * n1)
        poros = np.clip(s.ruido(7, 2, 21) - 2.0, 0, 1) * b; s.alt -= poros * 7
        s.cor *= (1 - .35 * np.clip(poros * 2, 0, 1))[..., None]
        s.sil = np.maximum(s.sil, b); return b

    def g(s, forma, cor, alt=12, raio=16, brilho=.6, treme=1.2, assenta=8, dentro=None, **k):
        """uma camada de glacê"""
        m = s.mask(forma) if isinstance(forma, str) else forma
        if treme: m = s.treme(m, treme, 46, int(m.sum()) % 89)
        if dentro is not None: m = m * dentro
        s.poe(m.astype(np.float32), cor, alt, raio, brilho, assenta=assenta, **k); return m

    def anel(s, forma, larg=5):
        m = s.mask(forma) if isinstance(forma, str) else forma
        d = edt(m > .5) / s.e
        return (np.clip(larg - d, 0, 1) * (m > .5)).astype(np.float32)

    def pao(s, forma, corte=None, sem=62):
        """crosta de pão: dourada no alto, escura na borda"""
        m = s.treme(s.mask(forma), 2, 40, 60)
        g = np.clip(.5 + .22 * s.ruido(70, 4, 61), 0, 1)[..., None]; dd = np.clip(edt(m > .5) / s.e / 34, 0, 1)[..., None]
        cp = np.array([150, 80, 30]) / 255 * (1 - dd) + np.array([222, 156, 76]) / 255 * dd
        s.poe(m, (cp * (.86 + .28 * g)).astype(np.float32), 22, 40, .35); s.alt += m * s.ruido(8, 2, sem) * .6
        if corte: s.poe(s.mask(corte), '#f0cf95', 4, 7, .2, assenta=4)

    def confeito(s, dentro, n=40, cores=(MORANGO, MENTA2, OURO, '#ffffff', AZUL), tam=9, sem=3):
        r = np.random.default_rng(sem); d = edt((s.mask(dentro) if isinstance(dentro, str) else dentro) > .5) / s.e
        ys, xs = np.where(d > tam); gr = {c: '' for c in cores}
        for i in r.integers(0, len(ys), n): 
            x, y = xs[i] / s.e, ys[i] / s.e; gr[cores[r.integers(len(cores))]] += G(f'translate({x:.0f} {y:.0f}) rotate({r.integers(180)})', R(-tam, -tam * .3, tam * 2, tam * .62, tam * .3))
        for c, f in gr.items():
            if f: s.poe(s.mask(f), c, 5, 3, .7, assenta=2)

    def assa(s, saida, sombra=True, larg=None, q=88, corta=False):
        f = np.full((s.h, s.w, 3), .55, np.float32); z = np.zeros((s.h, s.w), np.float32)
        img = (np.clip(s.luz(f, z, s.sil), 0, 1) * 255 + np.random.default_rng(1).uniform(0, 1, (s.h, s.w, 3))).clip(0, 255)
        a = s.sil.copy()
        if sombra:
            M = np.float32([[1, 0, 9 * s.e], [0, 1, 13 * s.e]])
            so = cv2.GaussianBlur(cv2.warpAffine(s.sil, M, (s.w, s.h)), (0, 0), 7 * s.e) * .42
            tot = a + so * (1 - a); img = img * (a / np.maximum(tot, 1e-3))[..., None] + np.array([40, 24, 14]) * (1 - a / np.maximum(tot, 1e-3))[..., None]; a = tot
        im = Image.fromarray(np.dstack([img, a * 255]).clip(0, 255).astype(np.uint8), 'RGBA')
        if getattr(s, 'recorte', None) is not None:   # camada que se move: só o glacê dela, com a sombra curta que faz na massa
            g = s.recorte; M = np.float32([[1, 0, 5 * s.e], [0, 1, 8 * s.e]]); so = cv2.GaussianBlur(cv2.warpAffine(g, M, (s.w, s.h)), (0, 0), 6 * s.e) * .5 * s.sil; t = g + so * (1 - g); k = (g / np.maximum(t, 1e-3))[..., None]
            caixa = im.getchannel('A').point(lambda v: 255 if v > 6 else 0).getbbox(); im = Image.fromarray(np.dstack([np.asarray(im)[..., :3] * k + np.array([52, 26, 12]) * (1 - k), t * 255]).clip(0, 255).astype(np.uint8), 'RGBA').crop(caixa); corta = False
        if corta: im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 6 else 0).getbbox())
        if larg: im = im.resize((larg, round(im.height * larg / im.width)), Image.LANCZOS)
        im.save(saida, **({'quality': q, 'method': 6} if str(saida).endswith('webp') else {})); return im
