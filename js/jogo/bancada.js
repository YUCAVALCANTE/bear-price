// Bear.price: a bancada (ficha, etiqueta e caixa). À esquerda o papel da receita com o que se mexe; à direita o biscoito do preço
// ou o caixa, refeitos a cada toque. A conta vem sempre de contas.js. Nada exige arrastar: tudo é campo, botão ou caixa de marcar.
import { t, tx, L, getLang } from './i18n.js';
import { h, rico } from './ui.js';
import { MODELOS, cumpre, inicial, arred } from './contas.js';

const loc = () => (getLang() === 'en' ? 'en-US' : 'pt-BR');
export const reais = v => (Number.isFinite(v) ? `${v < -0.004 ? '−' : ''}R$\u00a0${Math.abs(arred(v)).toLocaleString(loc(), { minimumFractionDigits: 2, maximumFractionDigits: 2 })}` : '—');
export const num = (v, c = 0) => (Number.isFinite(v) ? v.toLocaleString(loc(), { maximumFractionDigits: c }) : '—');
export const pct = v => (Number.isFinite(v) ? `${num(v, 1)}%` : '—');
export function lerNumero(s) {
  s = String(s).replace(/[^\d.,-]/g, '');
  if (/,\d{1,3}$/.test(s) && /\./.test(s)) s = s.replace(/\./g, ''); else if (/\.\d{1,2}$/.test(s) && /,/.test(s)) s = s.replace(/,/g, '');
  else if (/^\d{1,3}(\.\d{3})+$/.test(s)) s = s.replace(/\./g, '');
  return parseFloat(s.replace(',', '.'));
}
let serie = 0;

// ---------- o biscoito do preço: um biscoito inteiro partido em pedaços ----------
// pedacos = [{nome, valor, tipo: custo|taxa|sobra}]; em prejuízo os pedaços passam do biscoito e o jogo avisa
export function biscoito(preco, pedacos, rotulo) {
  // tudo em centavos fechados e a sobra por diferença: os pedaços somam exatamente a etiqueta
  pedacos = pedacos.map(p => ({ ...p, exato: p.valor, valor: arred(p.valor) })); // a porcentagem vem do valor exato: 4% digitado aparece como 4%
  { const so = pedacos.find(p => p.tipo === 'sobra'); if (so) so.valor = arred(preco - pedacos.reduce((s, p) => s + (p === so ? 0 : p.valor), 0)); }
  const soma = pedacos.filter(p => p.tipo !== 'sobra').reduce((s, p) => s + p.valor, 0), perda = soma > preco + 0.004, base = Math.max(preco, soma);
  const barra = h('div', { class: `bisc${perda ? ' perda' : ''}`, 'aria-hidden': 'true' }, pedacos.filter(p => p.valor > 0.004).map(p => {
    const el = h('span', { class: `ped ped-${p.tipo}` }, p.valor / base > 0.13 ? h('b', {}, reais(p.valor)) : null); el.style.flexGrow = String(p.valor / base); return el;
  }));
  if (perda) { const m = h('span', { class: 'bisc-fim' }, L('o preço acaba aqui', 'the price ends here')); m.style.left = `${preco / base * 100}%`; barra.append(m); }
  return h('div', { class: 'bisc-bloco' }, rotulo ? h('p', { class: 'bisc-rot' }, rotulo, ' ', h('b', {}, reais(preco))) : null, barra,
    h('ul', { class: 'bisc-lista' }, pedacos.map(p => h('li', { class: `bl-${p.tipo}` }, h('span', { class: 'bl-n' }, p.nome), h('span', { class: 'bl-v' }, reais(p.valor)), h('span', { class: 'bl-p' }, preco > 0 ? pct(p.exato / preco * 100) : '—')))),
    perda ? h('p', { class: 'bisc-aviso' }, L('Prejuízo: os pedaços somam mais que o biscoito. A diferença sai do bolso do Gabriel.', 'A loss: the pieces add up to more than the cookie. The difference comes out of Gabriel\'s pocket.')) : null);
}
const linha = (rot, val, cls = '') => h('div', { class: `cx-linha ${cls}` }, h('dt', {}, rot), h('dd', {}, val));
const cupom = (tit, ...ls) => h('div', { class: 'cupom' }, tit ? h('p', { class: 'cupom-tit' }, tit) : null, h('dl', {}, ls));
const selHip = () => h('p', { class: 'hipotese' }, h('b', {}, L('Hipótese', 'Hypothesis')), ' ', L('quantos clientes compram ninguém sabe antes: por isso é uma faixa.', 'nobody knows in advance how many customers will buy: that\'s why it\'s a range.'));
export const lembrete = () => h('p', { class: 'lembrete' }, h('b', {}, L('Lembrete do Gabriel: ', 'Gabriel\'s reminder: ')), t('lembreteImposto'));

const VISTAS = {
  ficha: (c, o) => [cupom(L('Quanto custa', 'What it costs'),
    c.itens.map(it => linha(tx(it.nome), reais(o[`l_${it.id}`]), o[`l_${it.id}`] ? '' : 'zero')), linha(L('Fornada inteira', 'Whole batch'), reais(o.fornada), 'total'),
    linha(L('Por unidade assada', 'Per unit baked'), reais(o.assado)), (c.vende != null || c.campos.some(k => k.id === 'vende')) ? linha(L('Por unidade vendida', 'Per unit sold'), reais(o.vendido), 'total') : null)],
  preco: (c, o) => [biscoito(o.preco, [...(c.junto ? [{ nome: L('Custo do produto', 'Product cost'), valor: o.custo, tipo: 'custo' }] : o.partes.map(p => ({ nome: tx(p.nome), valor: p.v, tipo: 'custo' }))),
    ...(o.imposto ? [{ nome: `${L('Imposto da venda', 'Sales tax')} (${pct(o.imposto)})`, valor: o.vImposto, tipo: 'taxa' }] : []), ...(o.taxa ? [{ nome: `${tx(c.nomeTaxa) || L('Taxas', 'Fees')} (${pct(o.taxa)})`, valor: o.vTaxa, tipo: 'taxa' }] : []),
    { nome: L('Sobra', 'What\'s left'), valor: o.sobra, tipo: 'sobra' }], L('O biscoito do preço:', 'The price cookie:')),
    c.mostra?.length ? cupom(null, c.mostra.map(m => ({ margem: () => linha(L('Sobra sobre o preço (margem de contribuição)', 'Left over on price (contribution margin)'), pct(o.margem)), bruta: () => linha(L('Margem bruta: sobre o PREÇO', 'Gross margin: on the PRICE'), pct(o.bruta)), markup: () => linha(L('Markup: sobre o CUSTO', 'Markup: on the COST'), pct(o.markup)),
      piso: () => linha(L('Chão: abaixo disto, prejuízo', 'Floor: below this, a loss'), reais(o.piso)), equilibrio: () => linha(L(`Para pagar ${reais(c.fixos)} de contas fixas`, `To pay ${reais(c.fixos)} of fixed bills`), Number.isFinite(o.equilibrio) ? L(`${num(o.equilibrio)} por mês`, `${num(o.equilibrio)} a month`) : L('nunca paga', 'never pays'), 'total'),
      porDia: () => linha(L(`Por dia, em ${c.dias} dias abertos`, `Per day, over ${c.dias} open days`), num(Math.ceil(o.equilibrio / c.dias))) }[m]())) ) : null],
  contas: (c, o) => [cupom(L('O mês da padaria', 'The bakery\'s month'), linha(L('Contas separadas', 'Bills sorted'), `${c.contas.length - o.faltam}/${c.contas.length}`), linha(L('Contas fixas do mês', 'Fixed bills this month'), reais(o.fixos), 'total'))],
  semana: (c, o) => [cupom(L('O caixa da semana', 'This week\'s till'), o.dias.map(d => linha(`${tx(d.nome)} (${d.n}×): ${L('vende', 'sells')} ${num(d.vende)}/${num(d.f)}`, reais(d.r * d.n), d.r < 0 ? 'neg' : '')),
    linha(L(`Foi para o cesto de sobras: ${num(o.lixo)}`, `Went to the leftovers basket: ${num(o.lixo)}`), reais(-o.custoLixo), 'nota'), linha(L('Ficou no caixa', 'Left in the till'), reais(o.resultado), 'total'))],
  mes: (c, o) => [biscoito(o.preco, [{ nome: L('Custo do produto', 'Product cost'), valor: c.custo, tipo: 'custo' }, { nome: `${L('Imposto da venda', 'Sales tax')} (${pct(c.imposto)})`, valor: o.preco * c.imposto / 100, tipo: 'taxa' }, { nome: L('Sobra', 'What\'s left'), valor: o.sobra, tipo: 'sobra' }]),
    h('table', { class: 'faixa' }, h('caption', {}, L('Se abrir o mês com este preço', 'If you open the month at this price')), h('thead', {}, h('tr', {}, h('td', {}), ...[L('pior', 'worst'), L('meio', 'middle'), L('melhor', 'best')].map(x => h('th', { scope: 'col' }, x)))),
      h('tbody', {}, h('tr', {}, h('th', { scope: 'row' }, L('Vende', 'Sells')), ['pior', 'meio', 'melhor'].map(k => h('td', {}, num(o[`q_${k}`])))), h('tr', {}, h('th', { scope: 'row' }, L('Depois das contas', 'After bills')), ['pior', 'meio', 'melhor'].map(k => h('td', { class: o[`r_${k}`] < 0 ? 'neg' : 'pos' }, reais(o[`r_${k}`])))))), selHip()],
  forno: (c, o) => { const b = h('i'); b.style.width = `${Math.min(100, o.horas / c.horas * 100)}%`; return [h('div', { class: `assadeira${o.horas > c.horas + 1e-6 ? ' cheia' : ''}` }, h('p', {}, L('Horas usadas', 'Hours used'), ' ', h('b', {}, `${num(o.horas, 2)} / ${num(c.horas)} h`)), h('span', { class: 'ass-trilho' }, b)),
    cupom(null, c.produtos.map(p => linha(`${tx(p.nome)}: ${L('por hora', 'per hour')}`, reais(o[`h_${p.id}`]))), o.estouro ? linha(L('Assado sem comprador', 'Baked with no buyer'), num(o.estouro), 'neg') : null, linha(L('O dia deixa', 'The day leaves'), reais(o.ganho), 'total'))]; },
  combo: (c, o) => [h('p', { class: 'cx-nota' }, L(`Separados: ${reais(o.separado)}. A cada 100 que levam o combo, ${num(o.ambos ?? c.ambos)} já comprariam os dois.`, `Separately: ${reais(o.separado)}. Out of every 100 combo buyers, ${num(o.ambos ?? c.ambos)} would already buy both.`)),
    cupom(L('O que muda em cada cliente', 'What changes per customer'), linha(L('Já levava os dois', 'Already bought both'), `${o.dAmbos > 0 ? '+' : ''}${reais(o.dAmbos)}`, o.dAmbos < 0 ? 'neg' : 'pos'), linha(L(`Só levava ${tx(c.a.nome).toLowerCase()}`, `Only bought ${tx(c.a.nome).toLowerCase()}`), `${o.dSo > 0 ? '+' : ''}${reais(o.dSo)}`, o.dSo < 0 ? 'neg' : 'pos'),
      linha(L('Sem combo, 100 clientes deixam', 'Without the combo, 100 customers leave'), reais(o.antes)), linha(L('Com combo, deixam', 'With the combo, they leave'), reais(o.depois)), linha(L('Diferença', 'Difference'), `${o.dif > 0 ? '+' : ''}${reais(o.dif)}`, 'total'))],
  tabela: (c, o) => [h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Tabela de preços', 'Price list') }, h('table', { class: 'tab-papel lousa' }, h('thead', {}, h('tr', {}, [L('Produto', 'Product'), L('Meta', 'Target'), L('Margem', 'Margin'), L('Sobra', 'Left'), ...(c.app ? [L('Sobra no app', 'Left on app')] : [])].map(x => h('th', { scope: 'col' }, x)))),
    h('tbody', {}, o.linhas.map(l => h('tr', {}, h('th', { scope: 'row' }, tx(l.nome)), h('td', {}, pct(l.margem)), h('td', { class: l.m < l.margem - 0.05 ? 'neg' : 'pos' }, pct(l.m)), h('td', {}, reais(l.sobra)), c.app ? h('td', { class: l.app && l.sobraApp < l.sobra - 0.0101 ? 'neg' : '' }, l.app ? reais(l.sobraApp) : '—') : null)))))],
};

const OPC_CONTA = () => [['', L('escolha', 'choose')], ['fixo', L('Fixa', 'Fixed')], ['var', L('Variável', 'Variable')], ['mista', L('Mista', 'Mixed')], ['casa', L('É da casa', 'Household')]];

export function bancada(ex) {
  const c = ex.cenario, modelo = MODELOS[ex.modelo], id = `bn${++serie}`;
  let v = inicial(c), mexeu = false, aberto = !ex.abrir, travado = false;
  const saida = h('div', { class: 'bn-saida' }), vivo = h('p', { class: 'visualmente-oculto', role: 'status' });
  const metas = h('ul', { class: 'bn-metas' }), entradas = {};
  const calc = () => ({ ...modelo(c, v), aberto });
  const temImposto = c.imposto != null || c.app != null || c.campos.some(k => k.id === 'imposto');

  function campo(k) {
    const cid = `${id}-${k.id}`;
    if (k.tipo === 'liga') { const i = h('input', { type: 'checkbox', id: cid, onchange: () => muda(k, i.checked) }); entradas[k.id] = { i, por: x => { i.checked = !!x; } }; return h('div', { class: 'bn-liga' }, i, h('label', { for: cid }, tx(k.rot))); }
    if (k.tipo === 'conta') { const i = h('select', { id: cid, onchange: () => { muda(k, i.value); } }, OPC_CONTA().map(([a, b]) => h('option', { value: a }, b))); entradas[k.id] = { i, por: x => { i.value = x || ''; } }; return h('div', { class: 'bn-campo' }, h('label', { for: cid }, tx(k.rot)), i); }
    const casas = k.tipo === 'dinheiro' ? 2 : k.casas ?? 0;
    const mostra = x => x.toLocaleString(loc(), { minimumFractionDigits: k.tipo === 'dinheiro' ? 2 : 0, maximumFractionDigits: casas, useGrouping: false });
    const i = h('input', { type: 'text', inputmode: 'decimal', id: cid, autocomplete: 'off', 'aria-describedby': k.nota ? `${cid}-n` : null, oninput: () => { const x = lerNumero(i.value); if (Number.isFinite(x)) muda(k, Math.min(k.max ?? 1e6, Math.max(k.min ?? 0, x)), true); }, onblur: () => { i.value = mostra(v[k.id]); } });
    const passo = d => () => { const x = arred(Math.min(k.max ?? 1e6, Math.max(k.min ?? 0, v[k.id] + d * k.passo)), 4); i.value = mostra(x); muda(k, x); };
    const menos = h('button', { type: 'button', class: 'bn-mm', 'aria-label': `${L('Menos', 'Less')}: ${tx(k.rot)}`, onclick: passo(-1) }, '−'), mais = h('button', { type: 'button', class: 'bn-mm', 'aria-label': `${L('Mais', 'More')}: ${tx(k.rot)}`, onclick: passo(1) }, '+');
    entradas[k.id] = { i, extra: [menos, mais], por: x => { i.value = mostra(x); } };
    return h('div', { class: 'bn-campo' }, h('label', { for: cid }, tx(k.rot), k.nota ? h('small', { id: `${cid}-n` }, tx(k.nota)) : null),
      h('span', { class: 'bn-num' }, menos, h('span', { class: 'bn-caixa' }, k.tipo === 'dinheiro' ? h('span', { class: 'bn-un' }, 'R$') : null, i, k.tipo === 'pct' ? h('span', { class: 'bn-un' }, '%') : k.un ? h('span', { class: 'bn-un' }, tx(k.un)) : null), mais));
  }
  function muda(k, x) { v[k.id] = x; mexeu = true; if (ex.abrir) aberto = false; pinta(); el.dispatchEvent(new CustomEvent('bancada-mudou', { bubbles: true })); }
  const bAbrir = ex.abrir ? h('button', { type: 'button', class: 'btn menta bn-abrir', onclick: () => { aberto = true; mexeu = true; pinta(true); } }, L('Abrir a padaria', 'Open the bakery')) : null;

  function pinta(fala) {
    const o = calc();
    if (ex.abrir && !aberto) saida.replaceChildren(h('div', { class: 'bn-fechada' }, h('p', {}, L('A padaria está fechada. Ajuste e abra para ver o caixa.', 'The bakery is closed. Adjust and open it to see the till.')), bAbrir));
    else saida.replaceChildren(...VISTAS[ex.modelo](c, o).filter(Boolean));
    metas.replaceChildren(...ex.metas.map(m => { const ok = mexeu && aberto && cumpre(m.c, o); return h('li', { class: ok ? 'ok' : '' }, h('span', { class: 'mt-m', 'aria-hidden': 'true' }), h('span', {}, rico(m.t, 'span'), h('span', { class: 'visualmente-oculto' }, ok ? L(' (feito)', ' (done)') : L(' (falta)', ' (to do)')))); }));
    if (fala) vivo.textContent = saida.textContent;
  }
  const el = h('div', { class: `bancada bn-${ex.modelo}` },
    h('div', { class: 'bn-papel' }, h('p', { class: 'bn-tit' }, tx(c.titulo)), c.nota ? rico(c.nota, 'p', { class: 'bn-nota' }) : null, h('div', { class: 'bn-campos' }, c.campos.map(campo)), temImposto ? lembrete() : null),
    h('div', { class: 'bn-lado' }, saida, h('div', { class: 'bn-fazer' }, h('p', { class: 'bn-tit' }, L('O que fazer', 'What to do')), metas)), vivo);
  const por = nv => { v = { ...nv }; for (const [k, e] of Object.entries(entradas)) e.por(v[k]); };
  const resolver = s => { mexeu = true; aberto = true; por({ ...v, ...s }); pinta(); el.dispatchEvent(new CustomEvent('bancada-mudou', { bubbles: true })); };
  el.resolver = resolver; // os testes usam para aplicar a solução do conteúdo
  por(v); pinta();
  return {
    el, focar: () => el.querySelector('input,select'),
    recomecar: h('button', { type: 'button', class: 'btn creme', onclick: () => { if (travado) return; mexeu = false; aberto = !ex.abrir; por(inicial(c)); pinta(); } }, L('Recomeçar', 'Start over')),
    resolver,
    conferir() {
      if (!mexeu) return { vazio: L('Mexa na bancada antes de verificar.', 'Change something on the bench before checking.') };
      if (!aberto) return { vazio: L('Abra a padaria para ver o caixa antes de verificar.', 'Open the bakery to see the till before checking.') };
      const o = calc(), falta = ex.metas.filter(m => !cumpre(m.c, o));
      if (!falta.length) return { ok: true, detalhe: 'bancada' };
      return { ok: false, quase: falta.length === 1, porque: falta[0].erro, msg: L(`Falta: ${falta.map(m => tx(m.t).replace(/\*/g, '')).join('; ')}.`, `Still to do: ${falta.map(m => tx(m.t).replace(/\*/g, '')).join('; ')}.`), detalhe: `metas ${falta.length}` };
    },
    valores: () => ({ ...v }), saida: calc,
    travar() { travado = true; el.querySelectorAll('input,select,.bn-mm').forEach(x => { x.disabled = true; }); },
  };
}
