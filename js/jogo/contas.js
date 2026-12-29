// Bear.price: o único módulo de conta do jogo (GDD, seção 9). Missões, simulador, cozinha livre e testes usam estas funções.
// Entradas em reais; por dentro tudo é centavo. Só arredonda o que vira dinheiro de verdade: o meio da conta fica inteiro.
export const cent = v => Math.round(v * 100);
export const arred = (v, casas = 2) => { const f = 10 ** casas; return Math.round((v + Number.EPSILON * Math.sign(v)) * f) / f; };
const porCento = v => (v || 0) / 100;

// custo do que foi USADO: preço da embalagem ÷ quantidade da embalagem × quantidade da receita
export const custoUsado = (precoPacote, qtdPacote, usado) => cent(precoPacote) / qtdPacote * usado / 100;
export const piso = (custo, pct) => custo / (1 - porCento(pct));                       // a sobra é zero
export const precoPorDivisor = (custo, pct, margem) => custo / (1 - porCento(pct) - porCento(margem));
export const precoPorSobra = (custo, pct, sobra) => (custo + sobra) / (1 - porCento(pct));
export const sobra = (preco, custo, pct) => preco - custo - preco * porCento(pct);     // margem de contribuição, em reais
// sobra em centavos fechados: o que se vê na etiqueta é sempre custo + imposto + sobra = preço
export const sobraCheia = (preco, custo, pct) => arred(preco - custo - arred(preco * porCento(pct)));
export const equilibrio = (fixos, porUnidade) => (porUnidade > 0 ? Math.ceil(+(fixos / porUnidade).toFixed(6)) : Infinity);

// ---------- modelos da bancada: (cenario, valores) -> saídas ----------
export const MODELOS = {
  // ficha técnica: itens com embalagem {id, preco, qtd, un, usa?} ou valor pronto {id, valor}; u_<id> = usado, i_<id> = entra na conta?
  ficha(c, v) {
    const o = { ...v }; let total = 0;
    for (const it of c.itens) {
      const entra = !(`i_${it.id}` in v) || !!v[`i_${it.id}`];
      const x = !entra ? 0 : it.valor != null ? it.valor : custoUsado(it.preco, it.qtd, v[`u_${it.id}`] ?? it.usa ?? 0);
      o[`l_${it.id}`] = x; total += x;
    }
    const rende = v.rende ?? c.rende, vende = v.vende ?? c.vende ?? rende;
    o.fornada = total; o.assado = rende > 0 ? total / rende : NaN; o.vendido = vende > 0 ? total / vende : NaN;
    return o;
  },
  // o biscoito do preço: partes do custo {id, valor}; alta_<id> = quanto cada uma subiu (%)
  preco(c, v) {
    const o = { ...v };
    o.partes = c.partes.map(p => ({ ...p, v: p.valor * (1 + porCento(v[`alta_${p.id}`])) }));
    o.custo = o.partes.reduce((s, p) => s + p.v, 0);
    o.imposto = v.imposto ?? c.imposto ?? 0; o.taxa = v.taxa ?? c.taxa ?? 0;
    const pct = o.imposto + o.taxa; o.preco = v.preco;
    o.vImposto = v.preco * porCento(o.imposto); o.vTaxa = v.preco * porCento(o.taxa);
    o.sobra = sobra(v.preco, o.custo, pct); o.margem = o.sobra / v.preco * 100;
    o.bruta = (v.preco - o.custo) / v.preco * 100; o.markup = (v.preco - o.custo) / o.custo * 100; o.piso = piso(o.custo, pct);
    if (c.fixos) o.equilibrio = equilibrio(c.fixos, o.sobra);
    return o;
  },
  // contas do mês: c_<id> = fixo | var | casa | mista; m_<id> = parte fixa de uma conta mista
  contas(c, v) {
    const o = { ...v, fixos: 0, erradas: 0, faltam: 0 };
    for (const k of c.contas) {
      const e = v[`c_${k.id}`]; if (!e) o.faltam++; else if (e !== k.certo) o.erradas++;
      if (e === 'fixo') o.fixos += k.valor; else if (e === 'mista') o.fixos += Math.min(k.valor, v[`m_${k.id}`] ?? 0);
    }
    o.certas = c.contas.length - o.erradas - o.faltam; return o;
  },
  // semana com dias diferentes: f_<id> = quanto assar em cada tipo de dia; o que sobra vai para o lixo e já foi pago
  semana(c, v) {
    const o = { ...v, resultado: 0, lixo: 0, faltou: 0 };
    o.dias = c.dias.map(d => {
      const f = v[`f_${d.id}`], vende = Math.min(f, d.procura), r = vende * c.preco - f * c.custo;
      o.resultado += r * d.n; o.lixo += (f - vende) * d.n; o.faltou += Math.max(0, d.procura - f) * d.n;
      return { ...d, f, vende, r };
    });
    o.custoLixo = o.lixo * c.custo; return o;
  },
  // o mês com um preço novo. Quantos compram é HIPÓTESE: por isso sai uma faixa (pior, meio, melhor), nunca um número só
  mes(c, v) {
    const o = { ...v }, s = sobra(v.preco, c.custo, c.imposto);
    const q = Math.max(0, c.base.qtd * (1 - c.base.sensivel * (v.preco / c.base.preco - 1)));
    const lim = x => Math.round(Math.min(c.capacidade ?? Infinity, x));
    o.sobra = s; o.piso = piso(c.custo, c.imposto);
    [['pior', 1 - c.faixa], ['meio', 1], ['melhor', 1 + c.faixa]].forEach(([n, f]) => { o[`q_${n}`] = lim(q * f); o[`r_${n}`] = lim(q * f) * s - c.fixos; });
    return o;
  },
  // a hora do forno: q_<id> = quantos por dia; cada produto rende uma sobra por hora
  forno(c, v) {
    const o = { ...v, horas: 0, ganho: 0, estouro: 0 };
    for (const p of c.produtos) { const q = v[`q_${p.id}`] || 0; o.horas += q / p.porHora; o.ganho += Math.min(q, p.max) * p.sobra - Math.max(0, q - p.max) * p.custo; o.estouro += Math.max(0, q - p.max); o[`h_${p.id}`] = p.sobra * p.porHora; }
    o.horas = arred(o.horas, 4); return o;
  },
  // combo: a cada 100 que compram o combo, `ambos` já levariam os dois; o resto só levaria o item a
  combo(c, v) {
    const o = { ...v }, amb = porCento(v.ambos ?? c.ambos);
    o.sa = sobra(c.a.preco, c.a.custo, c.imposto); o.sb = sobra(c.b.preco, c.b.custo, c.imposto); o.separado = c.a.preco + c.b.preco;
    o.sc = sobra(v.preco, c.a.custo + c.b.custo, c.imposto);
    o.dAmbos = o.sc - o.sa - o.sb; o.dSo = o.sc - o.sa;
    o.antes = 100 * (amb * (o.sa + o.sb) + (1 - amb) * o.sa); o.depois = 100 * o.sc; o.dif = o.depois - o.antes;
    o.limite = o.dSo > 0 ? (o.dAmbos >= 0 ? 100 : 100 * o.dSo / (o.dSo - o.dAmbos)) : 0; return o;
  },
  // a tabela inteira: p_<id> = preço no balcão, a_<id> = preço no aplicativo
  tabela(c, v) {
    v = { ...c.fixo, ...v };
    const o = { ...v, folga: Infinity, folgaApp: Infinity, exagero: 0 };
    o.linhas = c.produtos.map(p => {
      const pr = v[`p_${p.id}`], s = sobra(pr, p.custo, c.imposto), m = s / pr * 100, l = { ...p, preco: pr, sobra: s, m };
      o.folga = Math.min(o.folga, m - p.margem);
      o.exagero = Math.max(o.exagero, pr / precoPorDivisor(p.custo, c.imposto, p.margem) - 1);
      if (p.app) { l.precoApp = v[`a_${p.id}`]; l.sobraApp = sobra(l.precoApp, p.custo, c.app); o.folgaApp = Math.min(o.folgaApp, l.sobraApp - s); o.exagero = Math.max(o.exagero, l.precoApp / precoPorSobra(p.custo, c.app, s) - 1); }
      return l;
    });
    return o;
  },
};
const EPS = 1e-6;
// meta = [saída, operador, valor]; dinheiro comparado em centavos, para 3,5999 valer 3,60
export function cumpre(m, o) {
  const [k, op, a, b] = m, x = o[k];
  if (typeof x === 'number' && !Number.isFinite(x)) return false;
  const v = typeof x === 'number' ? arred(x, 2) : x;
  return op === '>=' ? v >= a - EPS : op === '<=' ? v <= a + EPS : op === '=' ? v === a : op === 'entre' ? v >= a - EPS && v <= b + EPS : op === 'sim' ? !!x : op === 'nao' ? !x : false;
}
export const inicial = c => Object.fromEntries(c.campos.map(k => [k.id, k.ini]));
