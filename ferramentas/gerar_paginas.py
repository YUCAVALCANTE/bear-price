"""Gera as páginas do Bear.price a partir do conteúdo: index.html (a casca do jogo), ementa/, aulas/ e 404.html.
As páginas estáticas trazem português e inglês (data-l); js/pagina.js mostra o idioma escolhido. Sem JavaScript, fica o português.
Uso: python3 ferramentas/gerar_paginas.py [--conferir]"""
import html, json, re, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "conteudo/jogo.json").read_text(encoding="utf-8"))
S = json.loads((RAIZ / "conteudo/site.json").read_text(encoding="utf-8"))["mundos"]
V = 5  # versão do CSS: suba ao mudar css/
URL = "https://yucavalcante.com/bear-price/"
HORAS = 15
CSP = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; "
       "connect-src 'self' https://mssudkzjvzbbdnlwnxso.supabase.co https://*.goatcounter.com; object-src 'none'; base-uri 'self'; form-action 'none'")
e = lambda s: html.escape(str(s), quote=False)
def neg(s): return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e(s)).replace("R$ ", "R$\u00a0")
def rico(s):
    sai, lista = [], []
    for l in s.split("\n") + [""]:
        if l.startswith("- "): lista.append(f"<li>{neg(l[2:])}</li>"); continue
        if lista: sai.append("<ul>" + "".join(lista) + "</ul>"); lista = []
        if l.strip(): sai.append(f"<p>{neg(l)}</p>")
    return "".join(sai)
def duas(tag, pt, en, cls="", f=neg):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-l="pt">{f(pt)}</{tag}><{tag}{c} data-l="en" lang="en" hidden>{f(en)}</{tag}>'
def d(tag, o, cls="", f=neg):
    if isinstance(o, str): return f"<{tag}>{f(o)}</{tag}>"
    return duas(tag, o["pt"], o["en"], cls, f)
vai = lambda pt, en: f'<span data-l="pt">{neg(pt)}</span><span data-l="en" lang="en" hidden>{neg(en)}</span>'
QUEM = {"gabriel": ("Gabriel", "Gabriel"), "tito": ("Tito", "Tito"), "alba": ("Dona Alba", "Dona Alba"), "rosario": ("Rosário", "Rosário"), "anselmo": ("Seu Anselmo", "Seu Anselmo")}
ATO = [("Massa", "Dough", "Quanto custa de verdade.", "What it really costs."), ("Forno", "Oven", "Do custo ao preço.", "From cost to price."), ("Vitrine", "Window", "O preço encontra gente.", "The price meets people.")]
img = lambda r, nome, w, h, cls="", extra=' loading="lazy"': f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="{r}img/{nome}" alt="" width="{w}" height="{h}"{extra}>'
PROV = {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"}

def cabeca(r, cam, titulo, desc, ld, tipo="website", jogo=False):
    assert len(titulo) <= 60 and len(desc) <= 155, (titulo, len(titulo), len(desc))
    u = URL + cam
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>{e(titulo)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#8d2433">
<link rel="canonical" href="{u}">
<link rel="alternate" hreflang="pt-BR" href="{u}">
<link rel="alternate" hreflang="en" href="{u}?lang=en">
<link rel="icon" href="{r}img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{r}img/apple-touch-icon.png">
<link rel="manifest" href="{r}manifest.webmanifest">
<meta property="og:type" content="{tipo}">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{URL}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preload" href="{r}fontes/baloo-2-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}css/base.css?v={V}">
<link rel="stylesheet" href="{r}css/{"jogo" if jogo else "paginas"}.css?v={V}">
{"".join(f'<link rel="preload" href="img/{i}.webp" as="image">' for i in ("btn-morango", "btn-creme", "logo")) if jogo else ""}{f'<link rel="modulepreload" href="{r}js/jogo/app.js">' if jogo else f'<script src="{r}js/pagina.js" type="module"></script>'}
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
'''
def topo(r):
    return f'''<body>
<a class="pular" href="#conteudo">{vai("Pular para o conteúdo", "Skip to content")}</a>
<header class="topo"><div class="topo-in">
  <a class="voltar-cf" href="/code-fauna/" aria-label="Code Fauna"><span aria-hidden="true">‹</span><span class="vt">Code Fauna</span></a>
  <a class="marca" href="{r}">Bear.price</a>
  <div class="lang" role="group" aria-label="Idioma / Language"><button type="button" data-lang="pt" aria-pressed="true" aria-label="PT, português">PT</button><button type="button" data-lang="en" aria-pressed="false" aria-label="EN, English">EN</button></div>
</div></header>
<main id="conteudo" tabindex="-1">
'''
def pe(r):
    return f'''</main>
<footer class="rodape">
  <p>{vai("Bear.price faz parte da Code Fauna: jogos educacionais gratuitos e de código aberto, por Yury Cavalcante.", "Bear.price is part of Code Fauna: free, open source educational games by Yury Cavalcante.")}</p>
  <p class="links"><a href="{r}">{vai("Jogar", "Play")}</a><a href="{r}ementa/">{vai("Ementa", "Syllabus")}</a><a href="{r}aulas/">{vai("Aulas para ler", "Lessons to read")}</a><a href="/code-fauna/">{vai("Todos os jogos", "All games")}</a><a href="https://github.com/YUCAVALCANTE/bear-price">GitHub</a><a href="/code-fauna/privacidade/">{vai("Privacidade", "Privacy")}</a><a href="/code-fauna/termos/">{vai("Termos", "Terms")}</a></p>
</footer>
</body>
</html>
'''
def curso(u):
    return {"@context": "https://schema.org", "@type": "Course", "name": "Bear.price · Curso de precificação grátis", "url": u, "image": URL + "img/og.jpg",
      "description": "Precificação do zero, jogando, na padaria do urso Gabriel: ficha técnica, custos fixos e variáveis, perdas, margem e markup, imposto e taxas, ponto de equilíbrio, concorrência, descontos, reajuste e tabela de preços.",
      "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "educationalLevel": "Iniciante",
      "teaches": ["ficha técnica", "custos fixos e variáveis", "margem e markup", "formação de preço de venda", "ponto de equilíbrio", "descontos e combos", "reajuste de preços"],
      "provider": PROV, "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
      "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": f"PT{HORAS}H"},
      "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
      "syllabusSections": [{"@type": "Syllabus", "name": f"Mundo {m['numero']} · {S[m['numero'] - 1]['nome_pt']}", "description": m["tema"]["pt"]} for m in C["mundos"]]}

saida = {}
# ---------- o jogo
lista = "\n".join(f'      <li><a href="aulas/{m["numero"]:02d}/">{e(S[m["numero"] - 1]["nome_pt"])}: {e(m["tema"]["pt"])}</a> ' + "; ".join(e(C["missoes"][i]["titulo"]["pt"]) for i in m["missoes"]) + "</li>" for m in C["mundos"])
saida["index.html"] = cabeca("", "", "Curso de precificação grátis, do zero · Bear.price", "Aprenda a pôr preço no que você vende, jogando na padaria do urso Gabriel: custos, margem, markup, taxas, descontos e reajuste. Grátis.", curso(URL), jogo=True) + f'''<body>
<a class="pular" href="#app">Pular para o conteúdo / Skip to content</a>
<header id="topo" class="topo"></header>
<main id="app" tabindex="-1">
  <div class="carregando">
    <h1>Bear.price: curso de precificação grátis, do zero e jogando</h1>
    <p>O Gabriel, um urso-de-óculos confeiteiro, trabalha muito e não vê a cor do dinheiro. Ajude o urso a descobrir quanto custa cada bolo, a pôr o preço certo e a escrever a tabela da padaria. São {len(C["mundos"])} mundos, {len(C["ordem"])} missões, um projeto final e certificado gratuito, em português e inglês, sem instalar nada.</p>
    <p>Abrindo a padaria…</p>
    <ol>
{lista}
    </ol>
    <p><a href="ementa/">Ver a ementa completa</a></p>
  </div>
</main>
<noscript><p class="carregando">O jogo precisa de JavaScript. As <a href="aulas/">aulas para ler</a> funcionam sem ele.</p></noscript>
<script type="module" src="js/jogo/app.js"></script>
</body>
</html>
'''
# ---------- a ementa: um caderno de receitas, uma ficha por mundo
def ficha(m):
    n = m["numero"]; w = S[n - 1]
    itens = "".join(f"<li>{d('span', C['missoes'][i]['titulo'])}</li>" for i in m["missoes"])
    return f'''<li class="ficha-mundo" id="mundo-{n}">
  <div class="fm-arte">{img("../", f"canto-{n:02d}-pronto.webp", 620, 451)}</div>
  <article class="papel"><p class="kicker">{vai(f"Mundo {n}", f"World {n}")}</p>
    <h3>{vai(w["nome_pt"], w["nome"])}</h3>
    {duas("p", m["tema"]["pt"], m["tema"]["en"], "fm-tema")}
    <ul class="fm-missoes">{itens}</ul>
    <div class="fm-sabe"><b>{vai("Você sai sabendo", "You'll be able to")}</b>{d("p", m["sabe"])}</div>
    <a class="fm-aula" href="../aulas/{n:02d}/">{vai(f"Ler a aula de {w['nome_pt']}", f"Read the {w['nome']} lesson")}</a>
  </article></li>'''
andares = ""
for a in (1, 2, 3):
    ms = [m for m in C["mundos"] if m["ato"] == a]
    andares += f'<section class="ato" aria-labelledby="ato-{a}"><h2 class="faixa-ato" id="ato-{a}">{vai(f"Parte {a} · {ATO[a-1][0]}", f"Part {a} · {ATO[a-1][1]}")}</h2>{duas("p", ATO[a-1][2], ATO[a-1][3], "ato-frase")}<ol class="fichas-mundo" start="{ms[0]["numero"]}">{"".join(ficha(m) for m in ms)}</ol></section>'
gente = [("tito", 420, 480, "Tito, o olinguito", "Tito, the olinguito", "Forneiro. Conta tudo o que entra e sai do forno, e às vezes anota errado.", "Oven hand. Counts everything in and out of the oven, and sometimes writes it down wrong."),
 ("alba", 420, 377, "Dona Alba, a anta‑da‑montanha", "Dona Alba, the mountain tapir", "Traz a farinha. É ela quem avisa quando o preço muda.", "Brings the flour. She's the one who tells you when prices change."),
 ("rosario", 420, 535, "Rosário, a galo‑da‑serra", "Rosário, the cock-of-the-rock", "Cliente de todo dia. Diz o que paga com gosto e o que acha caro.", "A daily customer. Says what she pays gladly and what feels expensive."),
 ("anselmo", 420, 541, "Seu Anselmo, o quati‑da‑montanha", "Seu Anselmo, the mountain coati", "O vizinho da outra padaria. Vende mais barato, e nem sempre sabe por quê.", "The neighbour with the other bakery. Sells cheaper, and doesn't always know why.")]
cast = "".join(f'<li>{img("../", f"{g[0]}.webp", g[1], g[2])}<div><h3>{vai(g[3], g[4])}</h3>{duas("p", g[5], g[6])}</div></li>' for g in gente)
perg = [("Preciso saber matemática?", "Do I need to know maths?", "Somar, multiplicar e dividir já bastam, e a bancada faz as contas longas com você. Porcentagem é explicada desde o começo.", "Adding, multiplying and dividing are enough, and the bench does the long sums with you. Percentages are explained from scratch."),
 ("Serve se eu não vendo comida?", "Is it useful if I don't sell food?", "Serve. A padaria é o exemplo, mas ficha de custo, divisor, taxa por canal e ponto de equilíbrio valem para artesanato, serviço e loja.", "Yes. The bakery is the example, but cost cards, divisors, channel fees and break-even work for crafts, services and shops too."),
 ("O jogo diz qual imposto eu pago?", "Does the game tell me which tax I pay?", "Não. Ele ensina onde o imposto entra na conta e deixa a porcentagem para você preencher. A regra brasileira está mudando aos poucos; quem confirma a sua é um contador.", "No. It teaches where tax goes in the sums and lets you fill in the percentage. Brazilian rules are changing gradually; an accountant can confirm yours."),
 ("Posso fazer com os meus produtos?", "Can I use my own products?", "Pode. A Cozinha livre monta a sua tabela de preços e guarda tudo só no seu aparelho.", "Yes. The Open kitchen builds your own price list and keeps everything only on your device."),
 ("Tem certificado?", "Is there a certificate?", f"Tem, gratuito, de {HORAS} horas, depois das 30 missões e do projeto final. O Porão, que é o nível avançado, é opcional. Com a conta opcional, ele ganha um código de verificação.", f"Yes, a free {HORAS}-hour one, after the 30 missions and the final project. The Cellar, the advanced level, is optional. With the optional account it gets a verification code.")]
porao = "".join(f'<li>{img("../", f"porao/{i}.webp", 120, 120, "", "")}<div><b>{d("span", C["avancado"]["missoes"][i]["titulo"])}</b><span class="pl-mundo">{vai("Abre com o mundo " + str(C["avancado"]["missoes"][i]["mundo"]), "Opens with world " + str(C["avancado"]["missoes"][i]["mundo"]))}</span></div></li>' for i in C["avancado"]["ordem"])
saida["ementa/index.html"] = cabeca("../", "ementa/", "Ementa do curso de precificação grátis · Bear.price", "Os 10 mundos do Bear.price: ficha técnica, custos, margem, markup, taxas, ponto de equilíbrio, descontos, reajuste e tabela de preços.", curso(URL + "ementa/")) + topo("../") + f'''<section class="capa">
  <div class="capa-tx">
    <h1>{img("../", "logo.webp", 900, 339, "capa-logo", "")}<span class="visualmente-oculto">Bear.price: </span><span class="capa-h1">{vai("Curso de precificação, do zero", "Pricing course, from scratch")}</span></h1>
    <div class="papel">
      {duas("p", "Conheça o custo. Ponha o preço. Asse de novo.", "Know the cost. Set the price. Bake again.", "slogan")}
      {duas("p", "O Gabriel acorda cedo, vende tudo e não vê a cor do dinheiro. Em 10 mundos você descobre com ele quanto custa cada bolo, por que a fatia sumiu e que preço escrever na lousa.", "Gabriel gets up early, sells everything and never sees the money. Across 10 worlds you find out with him what each cake costs, why his slice went missing and which price to write on the board.")}
      <p class="acoes"><a class="btn morango grande" href="../">{vai("Entrar na padaria", "Enter the bakery")}</a><a class="btn creme" href="#receitas">{vai("Ver os 10 mundos", "See the 10 worlds")}</a></p>
      <ul class="fatos"><li><b>30</b> {vai("missões", "missions")}</li><li><b>+14</b> {vai("avançadas", "advanced")}</li><li><b>{HORAS} h</b> {vai("de curso", "of course")}</li><li><b>PT · EN</b> {vai("nos dois idiomas", "in both languages")}</li><li><b>R$ 0</b> {vai("com certificado", "certificate included")}</li></ul>
    </div>
  </div>
  {img("../", "gabriel-feliz.webp", 480, 748, "capa-urso", "")}
</section>
<section class="prova papel" aria-labelledby="prova-t">
  <h2 id="prova-t">{vai("Prove a conta: que preço você poria?", "Try the sums: what price would you set?")}</h2>
  {duas("p", "O bolo de pote custa R$ 6,00 para fazer e o imposto leva 4% do preço. Mexa na etiqueta e veja o que sobra.", "The cake jar costs R$ 6.00 to make and tax takes 4% of the price. Move the tag and see what's left.")}
  <div class="prova-caixa" data-prova><label for="prova-preco">{vai("Preço na etiqueta", "Price on the tag")}</label><input id="prova-preco" type="range" min="4" max="16" step="0.5" value="8"><div data-biscoito></div><p data-frase aria-live="polite"></p></div>
  <noscript><p>R$ 10,00 − R$ 6,00 − R$ 0,40 = <strong>R$ 3,60</strong></p></noscript>
</section>
<div id="receitas" class="receitas">{andares}</div>
<section class="papel projeto-em"><div>
  <p class="kicker">{vai("Projeto final", "Final project")}</p><h2>{vai("A padaria é sua", "The bakery is yours")}</h2>
  {duas("p", "Dez passos sem dica: ficha, contas do mês, preços por canal, um combo e um reajuste. No fim, você entrega a **tabela completa** e recebe o parecer do Gabriel. Com 75 pontos e as quatro etapas de cálculo certas, o certificado é seu.", "Ten steps with no hints: a cost card, the monthly bills, prices by channel, a combo and a price change. At the end you hand over the **full price list** and get Gabriel's verdict. With 75 points and all four calculation steps right, the certificate is yours.")}
  {duas("p", "**E os seus produtos?** Na Cozinha livre você monta a sua tabela, baixa e imprime. Nada sai do seu aparelho.", "**What about your own products?** In the Open kitchen you build your own list, download it and print it. Nothing leaves your device.")}</div>
  {img("../", "selos/projeto.webp", 260, 260)}
</section>
<section class="porao-em" id="porao" aria-labelledby="porao-t"><div class="papel porao-tx">
  <p class="kicker">{vai("Nível avançado, opcional", "Advanced level, optional")}</p><h2 id="porao-t">{vai("O Porão", "The Cellar")}</h2>
  {duas("p", "Embaixo da casa ficam as contas difíceis que o avô do Gabriel guardava. São **13 missões e um projeto avançado**, com dez bancadas novas. Cada uma abre quando você termina o mundo ligado a ela, na ordem que quiser.", "Under the house are the hard sums Gabriel's grandfather kept. There are **13 missions and an advanced project**, with ten new benches. Each one opens when you finish the world it's linked to, in any order.")}
  {duas("p", "O Porão tem contagem e selo próprios. O certificado e as 15 horas do curso não dependem dele.", "The Cellar has its own count and badge. The certificate and the 15 course hours don't depend on it.")}</div>
  {img("../", "porao/cena.webp", 1040, 460, "porao-cena", "")}
  <ol class="porao-lista papel">{porao}</ol>
</section>
<section class="turma" aria-labelledby="turma-t"><h2 class="faixa-ato" id="turma-t">{vai("Quem passa pela padaria", "Who drops by the bakery")}</h2><ul>{cast}</ul></section>
<section class="papel perguntas"><h2>{vai("Perguntas de balcão", "Questions at the counter")}</h2>{"".join(f"<details><summary>{vai(q[0], q[1])}</summary>{duas('p', q[2], q[3])}</details>" for q in perg)}
  <p class="acoes"><a class="btn morango grande" href="../">{vai("Começar pelo mundo 1", "Start with world 1")}</a></p></section>
''' + pe("../")

# ---------- aulas para ler
def aula(m):
    n = m["numero"]; w = S[n - 1]; nome = w["nome_pt"]; corpo = ""
    for k, i in enumerate(m["missoes"], 1):
        x = C["missoes"][i]; q = x["quem"]
        et = next(t for t in x["etapas"] if t["tipo"] == "escolha" or t["tipo"] == "lab" or t["tipo"] == "numero")
        termos = "".join(f'<dt>{d("span", t["t"])}</dt><dd>{d("span", t["d"])}</dd>' for t in x["termos"])
        corpo += f'''<section class="papel aula-parte" id="{i}">
  <p class="kicker">{vai(f"Parte {k} de {len(m['missoes'])}", f"Part {k} of {len(m['missoes'])}")}</p><h2>{d("span", x["titulo"])}</h2>
  <div class="fala"><img class="fala-ret" src="../../img/retrato-{q}.webp" alt="" width="200" height="200" loading="lazy"><div class="fala-papel"><p class="fala-quem">{vai(*QUEM[q])}</p>{d("div", x["abertura"], "", rico)}</div></div>
  {d("div", x["ideia"], "aula-ideia", rico)}
  <details class="aula-conta"><summary>{vai("Tente antes de abrir: ", "Try before opening: ")}{d("span", et["enunciado"])}</summary>{d("div", et["explica"], "", rico)}</details>
  <div class="aula-termos"><h3>{vai("Palavras novas", "New words")}</h3><dl>{termos}</dl></div>
  <p class="aula-regra"><b>{vai("Para levar no bolso", "To keep in your pocket")}</b> {d("span", x["regra"])}</p>
  <p><a class="btn creme mini" href="../../#/missao/{i}">{vai("Fazer esta conta no jogo", "Do this one in the game")}</a></p>
</section>'''
    ant = f'<a class="btn creme" href="../{n-1:02d}/">{vai("‹ " + S[n-2]["nome_pt"], "‹ " + S[n-2]["nome"])}</a>' if n > 1 else ""
    prox = f'<a class="btn morango" href="../{n+1:02d}/">{vai(S[n]["nome_pt"] + " ›", S[n]["nome"] + " ›")}</a>' if n < 10 else f'<a class="btn morango" href="../../">{vai("Entrar na padaria", "Enter the bakery")}</a>'
    u = f"aulas/{n:02d}/"
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": f"{nome}: {m['tema']['pt']}", "url": URL + u, "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True, "learningResourceType": "Aula", "teaches": m["tema"]["pt"], "image": URL + "img/og.jpg",
          "isPartOf": {"@type": "Course", "name": "Bear.price · Curso de precificação grátis", "url": URL, "description": "Curso gratuito de precificação, do zero.", "provider": PROV}, "provider": PROV}
    tit = f"{nome}: {m['tema']['pt'].rstrip('.')} · Bear.price"
    if len(tit) > 60: tit = f"{nome} · Aula de precificação · Bear.price"
    desc = f"Aula grátis de precificação, {n} de 10. " + w["missao"]["pt"].replace("**", "")
    saida[u + "index.html"] = cabeca("../../", u, tit, desc[:155], ld, "article") + topo("../../") + f'''<div class="pagina larga">
  <a class="voltar" href="../">{vai("‹ Todas as aulas", "‹ All lessons")}</a>
  <header class="aula-capa papel"><div><p class="kicker">{vai(f"Aula {n} de 10", f"Lesson {n} of 10")}</p><h1>{vai(nome, w["nome"])}</h1>{duas("p", m["tema"]["pt"], m["tema"]["en"], "lead")}{d("p", w["missao"])}</div>{img("../../", f"canto-{n:02d}-pronto.webp", 620, 451, "", "")}</header>
{corpo}
  <p class="acoes aula-nav">{ant}{prox}</p>
</div>''' + pe("../../")
for m in C["mundos"]: aula(m)
indice = "".join(f'<li><a href="{m["numero"]:02d}/">{img("../", f"canto-{m['numero']:02d}-pronto.webp", 620, 451)}<b>{m["numero"]}. {vai(S[m["numero"]-1]["nome_pt"], S[m["numero"]-1]["nome"])}</b>{duas("small", m["tema"]["pt"], m["tema"]["en"])}</a></li>' for m in C["mundos"])
saida["aulas/index.html"] = cabeca("../", "aulas/", "Aulas grátis de precificação para ler · Bear.price", "As 10 aulas do Bear.price em texto: ficha técnica, custos, margem e markup, taxas, ponto de equilíbrio, descontos e tabela de preços.",
    {"@context": "https://schema.org", "@type": "ItemList", "name": "Aulas do Bear.price", "itemListElement": [{"@type": "ListItem", "position": m["numero"], "name": S[m["numero"]-1]["nome_pt"], "url": f"{URL}aulas/{m['numero']:02d}/"} for m in C["mundos"]]}) + topo("../") + f'''<div class="pagina larga"><header class="papel"><h1>{vai("O livro de receitas do Gabriel", "Gabriel's recipe book")}</h1>{duas("p", "As mesmas lições do jogo, para ler com calma ou imprimir. As contas de verdade você faz na bancada.", "The same lessons as the game, to read at your own pace or print. The real sums happen at the bench.", "lead")}<p class="acoes"><a class="btn morango" href="../">{vai("Entrar na padaria", "Enter the bakery")}</a><a class="btn creme" href="../ementa/">{vai("Ver a ementa", "See the syllabus")}</a></p></header>
<ol class="indice">{indice}</ol></div>''' + pe("../")
# ---------- 404 (caminhos absolutos: ela aparece em qualquer endereço)
B = "/bear-price/"
saida["404.html"] = cabeca(B, "404.html", "Página não encontrada · Bear.price", "Esta página não existe.", {"@context": "https://schema.org", "@type": "WebPage", "name": "404"}).replace('<link rel="canonical" href="' + URL + '404.html">', '<meta name="robots" content="noindex">') + topo(B) + f'''<div class="pagina"><section class="papel perdida">{img(B, "gabriel-preocupa.webp", 480, 748, "", "")}<div><p class="kicker">404</p><h1>{vai("Este biscoito não saiu do forno", "This cookie never left the oven")}</h1>{duas("p", "O endereço pode ter um erro de digitação. O Gabriel procurou na despensa inteira.", "There may be a typo in the address. Gabriel looked through the whole pantry.")}<p class="acoes"><a class="btn morango" href="{B}">{vai("Voltar à padaria", "Back to the bakery")}</a><a class="btn creme" href="{B}aulas/">{vai("Ver as aulas", "See the lessons")}</a></p></div></section></div>''' + pe(B)

errado = []
for cam, txt in saida.items():
    f = RAIZ / cam
    if "--conferir" in sys.argv:
        if not f.exists() or f.read_text(encoding="utf-8") != txt: errado.append(cam)
    else:
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text(txt, encoding="utf-8")
if errado: sys.exit("fora de dia (rode python3 ferramentas/gerar_paginas.py): " + ", ".join(errado))
print(f"{len(saida)} páginas " + ("em dia" if "--conferir" in sys.argv else "geradas"))
