"""Bear.price: peças para escrever o conteúdo das missões em Python (PT e EN lado a lado).
Os arquivos ato1.py … ato3.py usam estas funções; gerar_conteudo.py junta tudo em conteudo/jogo.json."""

def L(pt, en):
    return {"pt": pt, "en": en}

# ---------- contextos ----------
def recibos(*itens):
    return {"tipo": "recibos", "itens": [{"rot": r, "val": v} for r, v in itens]}
def tabela(colunas, linhas, legenda=None):
    return {"tipo": "tabela", "colunas": colunas, "linhas": linhas, **({"legenda": legenda} if legenda else {})}
def nota(texto, titulo=None):
    return {"tipo": "nota", "texto": texto, **({"titulo": titulo} if titulo else {})}
def ficha(titulo, *linhas):
    return {"tipo": "ficha", "titulo": titulo, "linhas": [list(x) for x in linhas]}
def fluxo(colunas, legenda=None):
    """colunas = [[nó, nó], [nó], ...]; nó = L(...) ou (L(...), True) para destacar"""
    cols = [[{"t": n[0], "destaque": True} if isinstance(n, tuple) else {"t": n} for n in c] for c in colunas]
    return {"tipo": "fluxo", "colunas": cols, **({"legenda": legenda} if legenda else {})}

# ---------- exercícios ----------
def _base(tipo, enunciado, explica, pistas, contexto=None, **extra):
    assert len(pistas) == 2, enunciado
    d = {"tipo": tipo, "enunciado": enunciado, "explica": explica, "pistas": pistas}
    if contexto: d["contexto"] = contexto if isinstance(contexto, list) else [contexto]
    d.update({k: v for k, v in extra.items() if v is not None})
    return d

_giro = [0]

def _girar(opcoes):
    """Põe a certa numa posição que gira (A, B, C, A...), mantendo a ordem das erradas.
    Sem isso, quem escreve tende a pôr a certa sempre no começo."""
    certa = next(o for o in opcoes if o[1])
    erradas = [o for o in opcoes if not o[1]]
    alvo = _giro[0] % len(opcoes)
    _giro[0] += 1
    return erradas[:alvo] + [certa] + erradas[alvo:]

def escolha(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa, porque)]: exatamente uma certa; o porquê aparece quando a pessoa escolhe aquela ficha."""
    assert sum(1 for o in opcoes if o[1]) == 1, enunciado
    opcoes = _girar(opcoes)
    return _base("escolha", enunciado, explica, pistas, contexto, apoio=apoio,
                 opcoes=[{"texto": t, "certa": c, "porque": p} for t, c, p in opcoes])

def multipla(enunciado, opcoes, explica, pistas, contexto=None, apoio=None):
    """opcoes = [(texto, certa)]"""
    assert any(c for _, c in opcoes) and not all(c for _, c in opcoes), enunciado
    return _base("multipla", enunciado, explica, pistas, contexto, apoio=apoio, opcoes=[{"texto": t, "certa": c} for t, c in opcoes])

def classificar(enunciado, categorias, itens, explica, pistas, contexto=None, apoio=None):
    """categorias = [(id, nome)]; itens = [(texto, id)]"""
    ids = {c[0] for c in categorias}
    assert all(i[1] in ids for i in itens), enunciado
    return _base("classificar", enunciado, explica, pistas, contexto, apoio=apoio,
                 categorias=[{"id": i, "nome": n} for i, n in categorias], itens=[{"texto": t, "cat": c} for t, c in itens])

def ordenar(enunciado, itens, explica, pistas, contexto=None, apoio=None):
    """itens já na ordem certa; o jogo embaralha"""
    return _base("ordenar", enunciado, explica, pistas, contexto, apoio=apoio, itens=itens)

def meta(t, c, erro=None):
    """Uma meta da bancada: c = [saída do modelo, operador, valor] (js/jogo/contas.js); erro = o que dizer quando falta."""
    d = {"t": t, "c": list(c)}
    if erro: d["erro"] = erro
    return d

MODELOS = {"ficha", "preco", "contas", "semana", "mes", "forno", "combo", "tabela",
           "servir", "acaso", "prazo", "cascata", "pedido", "degraus", "troca", "curva", "teste", "clientes"}  # a segunda linha é do porão
def din(id, rot, ini, passo=0.1, **k): return {"id": id, "rot": rot, "tipo": "dinheiro", "ini": ini, "passo": passo, **k}
def qtd(id, rot, ini, passo=1, un=None, **k): return {"id": id, "rot": rot, "tipo": "num", "ini": ini, "passo": passo, **({"un": un} if un else {}), **k}
def perc(id, rot, ini, passo=1, **k): return {"id": id, "rot": rot, "tipo": "pct", "ini": ini, "passo": passo, "casas": 1, "max": 90, **k}
def liga(id, rot, ini=False): return {"id": id, "rot": rot, "tipo": "liga", "ini": ini}

def opc(id, rot, ops): return {"id": id, "rot": rot, "tipo": "opc", "ini": "", "ops": [list(o) for o in ops]}

def lab(enunciado, modelo, cenario, metas, solucao, explica, pistas, apoio=None, abrir=False):
    """A bancada: um modelo de contas.js com campos para mexer. solucao = {campo: valor} que cumpre as metas (o CI confere)."""
    assert modelo in MODELOS, modelo
    ids = {c["id"] for c in cenario["campos"]}
    assert set(solucao) <= ids, (enunciado, set(solucao) - ids)
    return _base("lab", enunciado, explica, pistas, None, apoio=apoio, modelo=modelo, cenario=cenario, metas=metas, solucao=solucao, abrir=abrir or None)

def numero(enunciado, resposta, explica, pistas, contexto=None, unidade=None, tolerancia=0.05, rotulo=None, dica_erro=None, apoio=None):
    return _base("numero", enunciado, explica, pistas, contexto, apoio=apoio, resposta=resposta, unidade=unidade, tolerancia=tolerancia,
                 rotulo=rotulo, dicaErro=dica_erro)

def termo(t, d):
    return {"t": t, "d": d}

def missao(id, mundo, titulo, quem, abertura, ideia, termos, etapas, transf, regra, revisao, resumo=None, desafio=False, aparte=None):
    assert quem in ("gabriel", "tito", "alba", "rosario", "anselmo")
    assert all(r["tipo"] == "escolha" for r in revisao) and revisao, id
    d = {"id": id, "mundo": mundo, "titulo": titulo, "quem": quem, "abertura": abertura, "ideia": ideia, "termos": termos,
         "etapas": etapas, "transf": transf, "regra": regra, "revisao": revisao}
    if resumo: d["resumo"] = resumo
    if desafio: d["desafio"] = True
    if aparte:  # uma fala curta de outro personagem na abertura (quem é dono do caso e ainda não apareceu)
        assert aparte[0] in ("gabriel", "tito", "alba", "rosario", "anselmo") and aparte[0] != quem, id
        d["aparte"] = {"quem": aparte[0], "texto": aparte[1]}
    return d

# ---------- mundos e atos (a ordem e os atos vêm do GDD e de conteudo/site.json) ----------
ATOS = [
    {"nome": L("Massa", "Dough")},
    {"nome": L("Forno", "Oven")},
    {"nome": L("Vitrine", "Window")},
]
MUNDOS = [
    (1, "Recipe", "receita", L("Ficha técnica e custo por unidade", "Recipe costing and cost per unit")),
    (2, "Bills", "contas", L("Custos fixos e variáveis", "Fixed and variable costs")),
    (3, "Crumbs", "sobras", L("Perdas, sobras e hora de trabalho", "Waste, leftovers and working time")),
    (4, "Slice", "fatia", L("Margem, markup e preço por divisor", "Margin, markup and pricing by divisor")),
    (5, "Fees", "taxas", L("Impostos, cartão e aplicativos", "Taxes, cards and delivery apps")),
    (6, "Batch", "fornada", L("Ponto de equilíbrio e capacidade", "Break-even and capacity")),
    (7, "Window", "vitrine", L("Concorrência e valor percebido", "Competition and perceived value")),
    (8, "Basket", "cesta", L("Descontos, combos e brindes", "Discounts, combos and freebies")),
    (9, "Flour", "farinha", L("Reajuste quando o custo sobe", "Adjusting prices when costs rise")),
    (10, "Price List", "tabela", L("A tabela de preços completa", "The complete price list")),
]
