"""Monta img/ a partir das peças renderizadas (gabriel, ajudantes, cantos e peças de interface): tamanhos de tela, retratos, ícones e a
imagem de compartilhamento. Uso: python3 montar.py PASTA_BICHOS_E_CANTOS PASTA_PECAS ../../img"""
import sys, os, shutil, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
F, P, D = sys.argv[1:4]; os.makedirs(f'{D}/selos', exist_ok=True)
def ab(f):
    # a sombra some antes da borda do arquivo, sem corte reto; a massa (alfa alto) não muda
    im = Image.open(f).convert('RGBA'); a = np.asarray(im).copy(); h, w = a.shape[:2]; f_ = max(6, w * .018)
    y, x = np.mgrid[0:h, 0:w]; r = np.clip(np.minimum.reduce([x, y, w - 1 - x, h - 1 - y]) / f_, 0, 1); so = a[..., 3] < 150
    a[..., 3] = np.where(so, a[..., 3] * r, a[..., 3]); return Image.fromarray(a)
def larg(im, w): return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
def sv(im, n, q=84): im.save(f'{D}/{n}', quality=q, method=6)
for a, n in (('normal', 'gabriel'), ('feliz', 'gabriel-feliz'), ('preocupa', 'gabriel-preocupa')): sv(larg(ab(f'{F}/gabriel-{a}.webp'), 480), n + '.webp')
# camadas do Gabriel vivo (CAMADA=base|braco|cabeca python3 urso.py ...), todas do mesmo tamanho, uma sobre a outra
for a in ('base', 'braco', 'cabeca-normal', 'cabeca-pisca', 'cabeca-feliz', 'cabeca-preocupa'): sv(larg(ab(f'{F}/vivo-{a}.webp') if a == 'base' else Image.open(f'{F}/vivo-{a}.webp').convert('RGBA'), 480), f'vivo-{a}.webp', 86)
B = {'tito': 'olinguito', 'alba': 'anta', 'rosario': 'galo', 'anselmo': 'quati'}
for q, f in B.items(): sv(larg(ab(f'{F}/{f}.webp'), 420), q + '.webp')
# retratos: a cabeça dentro de um biscoito redondo com glacê da cor de cada um
CAB = {'gabriel': ('gabriel-normal', .545, .295, .66, '#f7c9d2'), 'gabriel-feliz': ('gabriel-feliz', .545, .295, .66, '#f7c9d2'), 'gabriel-preocupa': ('gabriel-preocupa', .545, .295, .66, '#f7c9d2'),
       'tito': ('olinguito', .45, .235, .72, '#bfe6d6'), 'alba': ('anta', .20, .36, .52, '#cfe3ef'), 'rosario': ('galo', .33, .20, .74, '#fbe39a'), 'anselmo': ('quati', .30, .20, .74, '#d5e6c4')}
def retrato(f, cx, cy, r, cor):
    im = ab(f'{F}/{f}.webp'); L = int(im.width * r); x, y = int(im.width * cx - L / 2), int(im.height * cy - L / 2); S = 400
    fundo = Image.new('RGBA', (S, S), cor); fundo.alpha_composite(im.crop((x, y, x + L, y + L)).resize((S, S), Image.LANCZOS))
    m = Image.new('L', (S * 2, S * 2), 0); ImageDraw.Draw(m).ellipse((44, 44, S * 2 - 44, S * 2 - 44), fill=255); m = m.resize((S, S), Image.LANCZOS)
    base = Image.new('RGBA', (S, S)); d = Image.new('RGBA', (S * 2, S * 2)); g = ImageDraw.Draw(d)
    g.ellipse((6, 6, S * 2 - 6, S * 2 - 6), fill='#c98a45'); g.ellipse((14, 10, S * 2 - 14, S * 2 - 22), fill='#e3aa62'); g.ellipse((32, 32, S * 2 - 32, S * 2 - 32), fill='#fffaf2')
    base.alpha_composite(d.resize((S, S), Image.LANCZOS)); base.paste(fundo, (0, 0), m); return base
for n, a in CAB.items(): sv(retrato(*a).resize((200, 200), Image.LANCZOS), f'retrato-{n}.webp', 88)
for f in glob.glob(f'{F}/canto-*.webp'): sv(larg(ab(f), 620), os.path.basename(f), 78)
for f in glob.glob(f'{P}/*.webp'): sv(Image.open(f) if 'toalha' in f or 'massa' in f else ab(f), os.path.basename(f), 84)
for f in glob.glob(f'{P}/selos/*.webp'): sv(ab(f), 'selos/' + os.path.basename(f), 86)
# parede: a borda se desfaz na massa do fundo (img/massa.webp), sem emenda
w = np.asarray(ab(f'{P}/parede.webp')).copy(); n = w.shape[0]; y, x = np.mgrid[0:n, 0:n]; k = np.minimum.reduce([x, y, n - 1 - x, n - 1 - y])
w[..., 3] = w[..., 3] * np.clip((50 - k) / 10, 0, 1); sv(Image.fromarray(w), 'parede.webp')
g = retrato(*CAB['gabriel'])
for s, n in ((32, 'favicon-32.png'), (192, 'icone-192.png'), (512, 'icone-512.png')): g.resize((s, s), Image.LANCZOS).save(f'{D}/{n}', optimize=True)
at = Image.new('RGB', (180, 180), '#fbeedb'); r = g.resize((164, 164), Image.LANCZOS); at.paste(r, (8, 8), r); at.save(f'{D}/apple-touch-icon.png', optimize=True)
# compartilhamento 1200 × 630: toalha, telhado, cantos prontos e o Gabriel
def toalha(w, h):
    t = Image.open(f'{P}/toalha.webp').convert('RGB'); o = Image.new('RGB', (w, h))
    for x in range(0, w, t.width):
        for y in range(0, h, t.height): o.paste(t, (x, y))
    return o
o = toalha(1200, 630); cola = lambda im, x, y: o.paste(im, (x, y), im)
for i, k in enumerate((1, 4, 6, 7, 8, 10)): cola(larg(ab(f'{F}/canto-{k:02d}-pronto.webp'), 225), 52 + (i % 3) * 235, 290 + (i // 3) * 166)
cola(larg(ab(f'{P}/logo.webp'), 600), 105, 24)
cola(larg(ab(f'{F}/gabriel-normal.webp'), 385), 795, 20); o.save(f'{D}/og.jpg', quality=88, optimize=True)
