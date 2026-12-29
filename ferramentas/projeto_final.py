"""Projeto final: A tabela da padaria. Fichas incompletas, contas do mês, dois canais e uma mudança no meio do caminho.
Rubrica (GDD): custos 30, contas 30, decisões 25, explicação 15. Passa com 75 E com as quatro bancadas cumpridas (falha crítica
não se compensa com outros acertos). Números conferidos em testes/contas.mjs."""
from conteudo import L, lab, meta, tabela, liga, qtd, din

def op(t, p, porque): return {"texto": t, "pontos": p, "porque": porque}
def girar(k, ops):
    melhor = max(ops, key=lambda o: o["pontos"]); resto = [o for o in ops if o is not melhor]; a = (k + 1) % len(ops)
    return resto[:a] + [melhor] + resto[a:]
def bancada(tema, dim, pontos, laboratorio, ok, nao, essencial=True):
    return {"tema": tema, "dimensao": dim, "essencial": essencial, "pontos": pontos, "enunciado": laboratorio["enunciado"], "lab": laboratorio, "porque_ok": ok, "porque_nao": nao}
def decisao(k, tema, dim, enunciado, ops, contexto=None):
    return {"tema": tema, "dimensao": dim, "enunciado": enunciado, "opcoes": girar(k, ops), **({"contexto": contexto} if contexto else {})}
SEM = [L("Siga as metas da bancada.", "Follow the bench goals.")] * 2
conta = lambda i, r: {"id": i, "rot": r, "tipo": "conta", "ini": ""}

PROD = [
    {"id": "pao", "nome": L("Pão francês (kg)", "French rolls (kg)"), "custo": 8.10, "margem": 48},
    {"id": "pq", "nome": L("Pão de queijo", "Cheese bread"), "custo": 1.72, "margem": 55, "app": True},
    {"id": "bolo", "nome": L("Bolo de pote", "Cake jar"), "custo": 6.36, "margem": 36, "app": True},
    {"id": "cafe", "nome": L("Café coado", "Filter coffee"), "custo": 0.92, "margem": 70},
    {"id": "broa", "nome": L("Broa de milho", "Corn bread"), "custo": 1.00, "margem": 52},
    {"id": "enc", "nome": L("Bolo de encomenda", "Custom cake"), "custo": 40.00, "margem": 45},
]
n = lambda p: L(f"custo R$ {p['custo']:.2f}".replace(".", ",") + f", meta {p['margem']}%", f"cost R$ {p['custo']:.2f}, target {p['margem']}%")
INI = {"pao": 16.90, "pq": 4.00, "bolo": 10.00, "cafe": 3.50, "broa": 1.50, "enc": 75.00}

DECISOES = [
  bancada(L("A ficha da broa", "The corn bread card"), "custos", 15,
    lab(L("A broa de milho é nova e a ficha veio pela metade. Complete a ficha e descubra o custo por broa **vendida**", "Corn bread is new and its card came half done. Complete it and find the cost per loaf **sold**"), "ficha",
      {"titulo": L("Ficha: broa de milho", "Card: corn bread"), "nota": L("A fornada rende 25 e, nos testes, vendeu **20**. Aluguel e salário do Tito já estão nas contas do mês.", "The batch makes 25 and, in tests, sold **20**. Rent and Tito's salary are already in the monthly bills."),
       "itens": [{"id": "massa", "nome": L("Massa", "Dough"), "valor": 14.00}, {"id": "saco", "nome": L("Saquinhos e etiquetas", "Bags and labels"), "valor": 3.00}, {"id": "gas", "nome": L("Gás da fornada", "Gas for the batch"), "valor": 2.50}, {"id": "perda", "nome": L("Perda normal", "Normal loss"), "valor": 0.50}, {"id": "sal", "nome": L("Salário do Tito", "Tito's salary"), "valor": 80.00}, {"id": "alu", "nome": L("Aluguel", "Rent"), "valor": 66.00}], "rende": 25, "vende": 25,
       "campos": [liga("i_massa", L("Massa (R$ 14,00)", "Dough (R$ 14.00)"), True), liga("i_saco", L("Saquinhos e etiquetas (R$ 3,00)", "Bags and labels (R$ 3.00)")), liga("i_gas", L("Gás da fornada (R$ 2,50)", "Gas for the batch (R$ 2.50)")), liga("i_perda", L("Perda normal (R$ 0,50)", "Normal loss (R$ 0.50)")), liga("i_sal", L("Um dia do salário do Tito (R$ 80,00)", "One day of Tito's salary (R$ 80.00)")), liga("i_alu", L("Um dia de aluguel (R$ 66,00)", "One day of rent (R$ 66.00)")), qtd("vende", L("Broas que devem vender", "Loaves likely to sell"), 25, 1, min=1, max=25)]},
      [meta(L("Tudo o que vai embora com a fornada está na ficha", "Everything that goes with the batch is on the card"), ["fornada", ">=", 20]), meta(L("Nada contado duas vezes", "Nothing counted twice"), ["fornada", "<=", 20]), meta(L("O custo é por broa vendida", "The cost is per loaf sold"), ["vende", "=", 20])],
      {"i_saco": True, "i_gas": True, "i_perda": True, "vende": 20}, L("20,00 ÷ 20 = R$ 1,00.", "20.00 ÷ 20 = R$ 1.00."), SEM),
    L("Ficha completa: R$ 20,00 de fornada ÷ 20 vendidas = R$ 1,00 por broa, sem contar salário nem aluguel duas vezes.", "Complete card: R$ 20.00 per batch ÷ 20 sold = R$ 1.00 per loaf, with neither salary nor rent counted twice."),
    L("Volte aos mundos 01 e 03: entra o que vai embora com a fornada, e o custo se divide pelas vendidas.", "Go back to worlds 01 and 03: include what goes with the batch, and divide the cost by the ones sold.")),
  bancada(L("As contas do mês", "The monthly bills"), "custos", 15,
    lab(L("Separe as contas deste mês e feche o total das **fixas**", "Sort this month's bills and total up the **fixed** ones"), "contas",
      {"titulo": L("A gaveta das contas", "The drawer of bills"), "nota": L("A luz veio R$ 700,00. No mês em que a padaria fechou, vieram **R$ 250,00**.", "Power was R$ 700.00. In the month the bakery closed, it was **R$ 250.00**."),
       "contas": [{"id": "alu", "valor": 2000, "certo": "fixo"}, {"id": "ret", "valor": 3000, "certo": "fixo"}, {"id": "net", "valor": 400, "certo": "fixo"}, {"id": "app", "valor": 150, "certo": "fixo"}, {"id": "luz", "valor": 700, "certo": "mista"}, {"id": "pote", "valor": 500, "certo": "var"}, {"id": "bici", "valor": 280, "certo": "casa"}],
       "campos": [conta("c_alu", L("Aluguel: R$ 2.000,00", "Rent: R$ 2,000.00")), conta("c_ret", L("Retirada do Gabriel: R$ 3.000,00", "Gabriel's pay: R$ 3,000.00")), conta("c_net", L("Internet e contador: R$ 400,00", "Internet and accountant: R$ 400.00")), conta("c_app", L("Mensalidade do aplicativo: R$ 150,00", "App monthly fee: R$ 150.00")), conta("c_luz", L("Luz: R$ 700,00", "Power: R$ 700.00")), din("m_luz", L("Pedaço fixo da luz", "Fixed part of the power bill"), 0, 50, max=700), conta("c_pote", L("Potes e etiquetas: R$ 500,00", "Jars and labels: R$ 500.00")), conta("c_bici", L("Conserto da bicicleta do sobrinho: R$ 280,00", "Repair of his nephew's bike: R$ 280.00"))]},
      [meta(L("As sete contas no lugar certo", "All seven bills in the right place"), ["certas", "=", 7]), meta(L("O pedaço fixo da luz está separado", "The fixed part of the power bill is split out"), ["m_luz", "=", 250])],
      {"c_alu": "fixo", "c_ret": "fixo", "c_net": "fixo", "c_app": "fixo", "c_luz": "mista", "m_luz": 250, "c_pote": "var", "c_bici": "casa"}, L("Fixas: R$ 5.800,00.", "Fixed: R$ 5,800.00."), SEM),
    L("Contas fixas de R$ 5.800,00, com a retirada e a mensalidade do aplicativo dentro, e a bicicleta fora.", "Fixed bills of R$ 5,800.00, with the owner's pay and the app's monthly fee in, and the bike out."),
    L("Volte ao mundo 02: a retirada do dono é fixa, a luz é mista e a bicicleta é da casa.", "Go back to world 02: the owner's pay is fixed, power is mixed and the bike belongs to home.")),
  bancada(L("A tabela completa", "The full price list"), "contas", 15,
    lab(L("Preencha a tabela: seis produtos no balcão e dois no aplicativo", "Fill in the list: six products at the counter and two on the app"), "tabela",
      {"titulo": L("A tabela da padaria", "The bakery's price list"), "nota": L("Imposto de 4% no balcão. No aplicativo saem 19,2%, e cada produto deve deixar **os mesmos reais** do balcão.", "Tax is 4% at the counter. The app takes 19.2%, and each product must leave **the same reais** as at the counter."), "imposto": 4, "app": 19.2, "produtos": PROD,
       "campos": [din(f"p_{p['id']}", p["nome"], INI[p["id"]], 0.5 if p["id"] == "enc" else 0.1, max=300, nota=n(p)) for p in PROD] + [din("a_pq", L("Pão de queijo no app", "Cheese bread on the app"), 4.00, 0.1, max=60), din("a_bolo", L("Bolo de pote no app", "Cake jar on the app"), 10.00, 0.1, max=60)]},
      [meta(L("Os seis produtos alcançam a própria meta", "All six products reach their own target"), ["folga", ">=", 0]), meta(L("O aplicativo deixa os mesmos reais do balcão", "The app leaves the same reais as the counter"), ["folgaApp", ">=", -0.01]), meta(L("Nenhum preço passa de 10% acima da conta", "No price is more than 10% above the sum"), ["exagero", "<=", 0.10])],
      {"p_pao": 16.90, "p_pq": 4.20, "p_bolo": 10.60, "p_cafe": 3.60, "p_broa": 2.30, "p_enc": 78.50, "a_pq": 5.00, "a_bolo": 12.60}, L("Custo ÷ divisor em cada linha.", "Cost ÷ divisor on each line."), SEM),
    L("Seis metas e dois canais, todos fechando de trás para a frente.", "Six targets and two channels, all working backwards."),
    L("Volte aos mundos 04, 05 e 10: custo ÷ (100% − o que sai − a meta), e no aplicativo os mesmos reais ÷ 0,808.", "Go back to worlds 04, 05 and 10: cost ÷ (100% − what goes out − the target), and on the app the same reais ÷ 0.808.")),
  decisao(3, L("Clientes para fechar o mês", "Customers to meet the month"), "contas", L("As contas fixas são R$ 5.800,00 e cada cliente deixa, em média, **R$ 5,80**. Com 25 dias abertos, qual é a meta de clientes?", "Fixed bills are R$ 5,800.00 and each customer leaves, on average, **R$ 5.80**. With 25 open days, what is the customer goal?"), [
    op(L("40 por dia", "40 a day"), 5, L("5.800 ÷ 5,80 = 1.000 no mês; 1.000 ÷ 25 = 40 por dia.", "5,800 ÷ 5.80 = 1,000 a month; 1,000 ÷ 25 = 40 a day.")),
    op(L("1.000 por dia", "1,000 a day"), 2, L("1.000 é a meta do mês inteiro. Faltou dividir pelos dias.", "1,000 is the whole month's goal. You didn't divide by the days.")),
    op(L("232 por dia", "232 a day"), 0, L("R$ 232,00 é quanto as contas pedem por dia, em reais, não em clientes.", "R$ 232.00 is what the bills ask for per day, in reais, not customers."))]),
  bancada(L("Mudou no meio do caminho", "A change halfway through"), "contas", 10,
    lab(L("O aplicativo avisou: a comissão sobe de 12% para **15%**. Refaça a coluna dele", "The app sent word: commission rises from 12% to **15%**. Redo its column"), "tabela",
      {"titulo": L("A coluna do aplicativo, de novo", "The app column, again"), "nota": L("Agora saem **22,2%**: 15% + 3,2% + 4%. O balcão não muda.", "Now **22.2%** goes out: 15% + 3.2% + 4%. The counter doesn't change."), "imposto": 4, "app": 22.2, "produtos": PROD[1:3], "fixo": {"p_pq": 4.20, "p_bolo": 10.60},
       "campos": [din("a_pq", L("Pão de queijo no app", "Cheese bread on the app"), 5.00, 0.1, max=60, nota=L("balcão R$ 4,20", "counter R$ 4.20")), din("a_bolo", L("Bolo de pote no app", "Cake jar on the app"), 12.60, 0.1, max=60, nota=L("balcão R$ 10,60", "counter R$ 10.60"))]},
      [meta(L("O aplicativo volta a deixar os mesmos reais", "The app leaves the same reais again"), ["folgaApp", ">=", -0.01]), meta(L("Nenhum preço passa de 8% acima da conta", "No price is more than 8% above the sum"), ["exagero", "<=", 0.08])],
      {"a_pq": 5.20, "a_bolo": 13.10}, L("4,032 ÷ 0,778 e 10,176 ÷ 0,778.", "4.032 ÷ 0.778 and 10.176 ÷ 0.778."), SEM),
    L("Três pontos a mais de comissão viraram R$ 0,20 no pão de queijo e R$ 0,50 no bolo. A tabela respondeu sem começar do zero.", "Three more points of commission became R$ 0.20 on cheese bread and R$ 0.50 on the cake. The list responded without starting over."),
    L("Volte à missão do bolo que viaja de moto: (custo + sobra do balcão) ÷ (100% − 22,2%).", "Go back to the cake that rides a motorbike: (cost + counter's amount left) ÷ (100% − 22.2%).")),
  decisao(5, L("A broa do vizinho", "The neighbour's corn bread"), "decisoes", L("O Seu Anselmo pôs broa na vitrine por **R$ 1,90**. A do Gabriel sai a R$ 2,30 e custa R$ 1,00. O que fazer?", "Seu Anselmo put corn bread in his window for **R$ 1.90**. Gabriel's is R$ 2.30 and costs R$ 1.00. What to do?"), [
    op(L("Comparar peso e receita, manter R$ 2,30 e deixar provar", "Compare weight and recipe, keep R$ 2.30 and offer a taste"), 10, L("Informação antes de reação, e o cliente percebe o valor. Se as vendas caírem, os números da semana mostram.", "Information before reaction, and customers notice the value. If sales drop, the week's numbers will show it.")),
    op(L("Igualar em R$ 1,90 hoje mesmo, já que ainda fica acima do chão", "Match R$ 1.90 today, since it's still above the floor"), 4, L("Não é prejuízo por unidade, mas a sobra cai de R$ 1,21 para R$ 0,82 sem saber se o cliente saiu por isso.", "It's not a loss per unit, but what's left falls from R$ 1.21 to R$ 0.82 without knowing whether customers left because of it.")),
    op(L("Ligar para o Seu Anselmo e combinarem os dois a R$ 2,30", "Call Seu Anselmo and agree on R$ 2.30 for both"), 0, L("Combinar preço com concorrente é infração à ordem econômica (Lei 12.529/2011).", "Agreeing prices with a competitor breaks competition law (Law 12.529/2011)."))]),
  decisao(6, L("A promoção de estreia", "The launch promotion"), "decisoes", L("O Tito quer estrear a broa com uma promoção. Qual você aprova?", "Tito wants to launch the corn bread with a promotion. Which do you approve?"), [
    op(L("Café só para quem comprar broa", "Coffee only for those who buy corn bread"), 0, L("Condicionar um produto a outro é venda casada (CDC, art. 39).", "Making one product depend on another is a tied sale (Consumer Code, art. 39).")),
    op(L("Broa de brinde para quem levar o bolo de pote, por uma semana", "Free corn bread with every cake jar, for one week"), 8, L("Custa R$ 1,00 de uma sobra de R$ 3,82, apresenta o produto e tem data para acabar.", "It costs R$ 1.00 out of R$ 3.82 left, introduces the product and has an end date.")),
    op(L("Leve 3 broas e pague 2, sem data para acabar", "Three corn breads for the price of two, with no end date"), 3, L("Entram R$ 4,60 e saem R$ 3,18: sobra pouco mais que em uma broa sozinha, e sem prazo vira o preço normal.", "R$ 4.60 comes in and R$ 3.18 goes out: barely more than a single one leaves, and with no end date it becomes the normal price."))]),
  decisao(7, L("O forno de sábado", "Saturday's oven"), "decisoes", L("No sábado o forno lota. Falta **1 hora** para encher, e tudo o que assar será vendido. O que entra?", "On Saturday the oven is full. There's **1 hour** left to fill, and everything baked will sell. What goes in?"), [
    op(L("Meia encomenda, que deixa R$ 35,36 inteira", "Half a custom cake, which leaves R$ 35.36 when whole"), 2, L("Ela pede 2 horas: são R$ 17,68 por hora, e meio bolo não se entrega.", "It takes 2 hours: R$ 17.68 an hour, and you can't deliver half a cake.")),
    op(L("10 bolos de pote, que deixam R$ 3,82 cada", "10 cake jars, leaving R$ 3.82 each"), 4, L("R$ 38,16 na hora: bom, mas há algo melhor.", "R$ 38.16 for the hour: good, but there's something better.")),
    op(L("20 pães de queijo, que deixam R$ 2,31 cada", "20 cheese breads, leaving R$ 2.31 each"), 7, L("R$ 46,24 na hora, a maior sobra do que está faltando: forno.", "R$ 46.24 for the hour, the most left from what's scarce: the oven."))]),
  decisao(8, L("O aviso na porta", "The notice on the door"), "explicacao", L("O bolo de pote passa de R$ 10,00 para R$ 10,60 na segunda. Que aviso a Rosário vai ler?", "The cake jar goes from R$ 10.00 to R$ 10.60 on Monday. Which notice will Rosário read?"), [
    op(L("Nenhum: se alguém perguntar, a gente explica", "None: if anyone asks, we'll explain"), 0, L("Esconder a mudança do cliente é a falha mais cara: a da confiança.", "Hiding the change from customers is the costliest mistake: trust.")),
    op(L("“Por causa do governo, tudo ficou mais caro.”", "“Because of the government, everything got dearer.”"), 2, L("Avisa, mas não diz quanto nem quando, e o motivo não é esse: foi o custo dos ingredientes.", "It warns, but doesn't say how much or when, and that's not the reason: it was the ingredients' cost.")),
    op(L("“Farinha e ovos subiram. Segunda, o bolo de pote passa a R$ 10,60.”", "“Flour and eggs went up. On Monday the cake jar goes to R$ 10.60.”"), 8, L("Motivo, data e valor, antes de valer.", "Reason, date and amount, before it takes effect."))]),
  decisao(9, L("O que ainda não sabemos", "What we don't know yet"), "explicacao", L("O Gabriel vai guardar a tabela com uma frase sua embaixo. Qual é a mais honesta?", "Gabriel will keep the list with a sentence of yours below it. Which is the most honest?"), [
    op(L("“Preços garantidos: as contas estão certas e as vendas vão acompanhar.”", "“Guaranteed prices: the sums are right and sales will follow.”"), 2, L("As contas estão certas. As vendas, ninguém garante.", "The sums are right. Sales, nobody can guarantee.")),
    op(L("“Os custos e as taxas são de hoje; quanto vai vender é hipótese. Rever todo mês e quando o imposto mudar.”", "“Costs and fees are today's; how much will sell is a hypothesis. Review monthly and when tax changes.”"), 7, L("Separa conta de palpite, e diz quando voltar a ela.", "It separates sums from guesses, and says when to come back to it.")),
    op(L("“Não dá para saber nada antes de vender, então são só palpites.”", "“You can't know anything before selling, so these are just guesses.”"), 0, L("Dá para saber, sim: custo, imposto, taxas e o chão são conta.", "You can: cost, tax, fees and the floor are sums."))]),
]
PROJETO = {
  "id": "projeto-final", "minimo": 75, "quem": "gabriel", "titulo": L("A tabela da padaria", "The bakery's price list"),
  "cenario": L("Hoje a padaria é sua. Eu vou ficar do outro lado do balcão, só olhando. Tem ficha pela metade, conta misturada, custo novo e um produto que ninguém precificou ainda. No fim, você me entrega a **tabela completa**, e eu, a Rosário e as contas do mês damos o parecer.",
                "Today the bakery is yours. I'll stay on the other side of the counter, just watching. There's a half-finished card, bills all mixed up, new costs and a product nobody has priced yet. At the end you hand me the **full price list**, and Rosário, the monthly bills and I give our verdict."),
  "como": L("São dez passos: quatro bancadas e seis decisões, sem dicas. Passa com 75 de 100 **e** com as quatro bancadas cumpridas. Dá para refazer, e vale a melhor nota.", "There are ten steps: four benches and six decisions, with no hints. You pass with 75 out of 100 **and** all four benches met. You can redo it, and your best score counts."),
  "decisoes": DECISOES,
}
_p = lambda d: d.get("pontos") or max(o["pontos"] for o in d["opcoes"])
_d = {}
for d in DECISOES: _d[d["dimensao"]] = _d.get(d["dimensao"], 0) + _p(d)
assert _d == {"custos": 30, "contas": 30, "decisoes": 25, "explicacao": 15}, _d
