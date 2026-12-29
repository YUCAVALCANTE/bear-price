// Bear.price: telas de leitura (o urso-de-óculos e o imposto em mudança) e a cozinha livre, com a calculadora para os produtos de quem joga.
// O que se digita na cozinha fica só neste aparelho: não vai para a conta, nem para as métricas.
import { t, tx, L, getLang } from './i18n.js';
import { h, s, limpar, rico, rodape, bicho, anunciar } from './ui.js';
import * as E from './estado.js';
import { IMPOSTO, LEIS, CONFERIDO } from './parametros.js';
import { precoPorDivisor, precoPorSobra, sobraCheia as sobra, sobra as sobraExata, arred, piso, equilibrio } from './contas.js';
import { biscoito, reais, num, lerNumero, lembrete } from './bancada.js';
import { folha, acoesTabela } from './tabela.js';

const dataCurta = d => new Intl.DateTimeFormat(getLang() === 'en' ? 'en-GB' : 'pt-BR', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }).format(new Date(d));
const voltar = () => h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante'));
const fonte = ([n, u]) => h('p', { class: 'fonte' }, L('Fonte: ', 'Source: '), h('a', { href: u, rel: 'noopener' }, n));

export function telaImposto(raiz) {
  limpar(raiz).append(h('div', { class: 'pagina' }, voltar(), h('article', { class: 'papel' }, h('h1', { tabindex: '-1' }, t('imposto')),
    h('p', { class: 'lead' }, L('No jogo, o imposto é sempre um campo que você troca. Aqui está o que vale hoje, com fonte e data, para conferir antes de usar.', 'In the game, tax is always a field you can change. Here is what applies today in Brazil, with source and date, to check before you use it.')),
    h('p', { class: 'lembrete' }, h('b', {}, L('Conferido em ', 'Checked on '), dataCurta(CONFERIDO), '. '), L('O jogo não calcula o seu imposto nem substitui o seu contador.', 'The game does not work out your tax or replace your accountant.')),
    IMPOSTO.map(x => h('section', { class: 'verbete' }, h('h2', {}, tx(x.t)), rico(x.d), fonte(x.f))),
    h('h2', { class: 'sep' }, L('As leis que aparecem nas missões', 'The laws that appear in the missions')), h('ul', { class: 'lista-leis' }, LEIS.map(x => h('li', {}, h('b', {}, tx(x.t)), fonte(x.f))))), rodape()));
  raiz.querySelector('h1').focus();
}

export function telaUrso(raiz) {
  const V = [
    [L('O único da América do Sul', 'The only one in South America'), L('O urso-de-óculos (*Tremarctos ornatus*) vive nos Andes, da Venezuela à Bolívia. Não é nativo do Brasil.', 'The spectacled bear (*Tremarctos ornatus*) lives in the Andes, from Venezuela to Bolivia. It is not native to Brazil.')],
    [L('Os óculos são só dele', 'The glasses are all its own'), L('As manchas claras em volta dos olhos mudam de um urso para outro, e há ursos quase sem elas. As do Gabriel são de glacê.', 'The pale markings around the eyes differ from bear to bear, and some have almost none. Gabriel\'s are made of icing.')],
    [L('Louco por bromélias', 'Mad about bromeliads'), L('Come sobretudo plantas, e bromélias estão entre as preferidas. Daí o nome da vila onde fica a padaria: Vila Bromélia.', 'It mostly eats plants, and bromeliads are among its favourites. Hence the name of the bakery\'s village: Vila Bromélia.')],
    [L('Não hiberna', 'It doesn\'t hibernate'), L('Há comida o ano todo onde ele vive. O Gabriel também não fecha no inverno.', 'There is food all year round where it lives. Gabriel doesn\'t close in winter either.')],
    [L('Está ameaçado', 'It is under threat'), L('A lista vermelha da IUCN o classifica como **Vulnerável**: perde floresta e é caçado.', 'The IUCN Red List classes it as **Vulnerable**: it is losing forest and is hunted.')]];
  limpar(raiz).append(h('div', { class: 'pagina' }, voltar(), h('article', { class: 'papel urso' }, h('div', { class: 'urso-topo' }, h('div', {}, h('p', { class: 'kicker' }, 'Tremarctos ornatus'), h('h1', { tabindex: '-1' }, t('urso')), h('p', { class: 'lead' }, L('O Gabriel faz biscoito. O bicho de verdade faz mais: espalha sementes e ajuda a floresta dos Andes a crescer.', 'Gabriel bakes cookies. The real animal does more: it spreads seeds and helps the Andean forest grow.'))), bicho('gabriel')),
    V.map(([a, b]) => h('section', { class: 'verbete' }, h('h2', {}, a), rico(b))), fonte(['National Geographic Brasil, 08/2024', 'https://www.nationalgeographicbrasil.com/animais/2024/08/qual-e-o-unico-urso-que-vive-na-america-do-sul-veja-4-fatos-sobre-esta-especie-que-nao-hiberna']), h('p', { class: 'fonte' }, L('Conferido em ', 'Checked on '), dataCurta(CONFERIDO), '.')), rodape()));
  raiz.querySelector('h1').focus();
}

// ---------- cozinha livre ----------
const CHAVE = 'bear-price:cozinha';
const ler = () => { try { const j = JSON.parse(localStorage.getItem(CHAVE)); if (j && Array.isArray(j.itens)) return { ...base(), ...j }; } catch { /* sem armazenamento */ } return base(); };
const base = () => ({ itens: [], imposto: 4, app: 0, fixos: 0, bisc: { forma: 'redondo', cor: 'morango', enf: 'granulado', tx: '' } });
const CORES = { morango: ['#d8434f', 'Morango', 'Strawberry'], menta: ['#8fd3bd', 'Menta', 'Mint'], creme: ['#fff6e2', 'Baunilha', 'Vanilla'], choco: ['#6b4029', 'Chocolate', 'Chocolate'], azul: ['#8fc3dd', 'Anis', 'Aniseed'], ouro: ['#f2bd4b', 'Maracujá', 'Passion fruit'] };
const FORMAS = { redondo: ['Redondo', 'Round', 'M150 30a120 120 0 1 1 0 240a120 120 0 1 1 0-240Z'], coracao: ['Coração', 'Heart', 'M150 268C40 190 24 130 38 88C56 36 122 32 150 82C178 32 244 36 262 88C276 130 260 190 150 268Z'], estrela: ['Estrela', 'Star', 'M150 26L186 106L272 116L208 174L226 262L150 218L74 262L92 174L28 116L114 106Z'], etiqueta: ['Etiqueta', 'Price tag', 'M96 40L204 40L262 110L262 262L38 262L38 110Z'] };
const ENF = { granulado: ['Granulado', 'Sprinkles', 0], perolas: ['Pérolas', 'Pearls', 2], listras: ['Listras', 'Stripes', 4], nada: ['Só o glacê', 'Just icing', 0] };

const dentro = (d, x, y) => { const p = new Path2D(d), c = dentro.c ||= document.createElement('canvas').getContext('2d'), n = (x - 15) / .9, m = (y - 15) / .9; return [[0, 0], [22, 0], [-22, 0], [0, 22], [0, -22]].every(([a, e]) => c.isPointInPath(p, n + a, m + e)); };
function desenho(b) {
  const [, , d] = FORMAS[b.forma], cor = CORES[b.cor][0], id = 'gl';
  const rnd = (k => () => (k = (k * 16807) % 2147483647) / 2147483647)(77);
  const enf = b.enf === 'granulado' ? Array.from({ length: 100 }, (_, i) => { const x = 24 + (i % 10) * 25 + rnd() * 15, y = 24 + Math.floor(i / 10) * 25 + rnd() * 15, cf = Math.floor(rnd() * 5), g = Math.floor(rnd() * 180); return !dentro(d, x + 7, y + 3) ? null : s('rect', { x, y, width: 15, height: 6, rx: 3, fill: ['#fffaf0', '#8fd3bd', '#f2bd4b', '#5b8fb0', '#f3a7b5'][cf], transform: `rotate(${g} ${x + 7} ${y + 3})` }); })
    : b.enf === 'perolas' ? Array.from({ length: 81 }, (_, i) => { const x = 30 + (i % 9) * 30, y = 30 + Math.floor(i / 9) * 30; return dentro(d, x, y) ? s('circle', { cx: x, cy: y, r: 7, fill: '#fffaf0' }) : null; })
      : b.enf === 'listras' ? Array.from({ length: 9 }, (_, i) => s('path', { d: `M${-60 + i * 48} 300L${60 + i * 48} 0`, stroke: '#fffaf0', 'stroke-width': 9, fill: 'none' })) : [];
  return s('svg', { viewBox: '0 0 300 300', class: 'meu-biscoito', role: 'img', 'aria-label': L(`Biscoito ${FORMAS[b.forma][0].toLowerCase()} com glacê de ${CORES[b.cor][1].toLowerCase()}`, `${FORMAS[b.forma][1]} cookie with ${CORES[b.cor][2].toLowerCase()} icing`) },
    s('defs', {}, s('filter', { id: 'relevo' }, s('feGaussianBlur', { in: 'SourceAlpha', stdDeviation: 1.6, result: 'b' }), s('feSpecularLighting', { in: 'b', surfaceScale: 4, specularConstant: .55, specularExponent: 34, 'lighting-color': '#fff', result: 'l' }, s('feDistantLight', { azimuth: 235, elevation: 45 })), s('feComposite', { in: 'l', in2: 'SourceAlpha', operator: 'in', result: 'li' }), s('feDropShadow', { in: 'SourceGraphic', dx: 1.5, dy: 2.5, stdDeviation: 1.2, 'flood-color': '#3a1a10', 'flood-opacity': .5, result: 'so' }), s('feMerge', {}, s('feMergeNode', { in: 'so' }), s('feMergeNode', { in: 'li' }))),
      s('filter', { id, x: '-10%', y: '-10%', width: '120%', height: '120%' }, s('feGaussianBlur', { in: 'SourceAlpha', stdDeviation: 5, result: 'b' }), s('feSpecularLighting', { in: 'b', surfaceScale: 6, specularConstant: .8, specularExponent: 22, 'lighting-color': '#fff', result: 'l' }, s('feDistantLight', { azimuth: 235, elevation: 42 })), s('feComposite', { in: 'l', in2: 'SourceAlpha', operator: 'in', result: 'li' }), s('feMerge', {}, s('feMergeNode', { in: 'SourceGraphic' }), s('feMergeNode', { in: 'li' }))),
      s('filter', { id: 'torto', x: '-10%', y: '-10%', width: '120%', height: '120%' }, s('feTurbulence', { type: 'fractalNoise', baseFrequency: .035, numOctaves: 2, seed: 4, result: 't' }), s('feDisplacementMap', { in: 'SourceGraphic', in2: 't', scale: 13, xChannelSelector: 'R', yChannelSelector: 'G' })),
      s('pattern', { id: 'massa', width: 300, height: 300, patternUnits: 'userSpaceOnUse' }, s('image', { href: 'img/massa.webp', width: 300, height: 300 })),
      s('clipPath', { id: 'corte' }, s('path', { d, transform: 'translate(15 15) scale(.9)' }))),
    s('g', { filter: `url(#${id})` }, s('path', { d, filter: 'url(#torto)', fill: 'url(#massa)', stroke: '#b8763a', 'stroke-width': 7, 'stroke-linejoin': 'round' })),
    s('g', { filter: `url(#${id})` }, s('path', { d, fill: cor, transform: 'translate(15 15) scale(.9)' })), s('g', b.enf === 'listras' ? { 'clip-path': 'url(#corte)' } : {}, s('g', { filter: 'url(#relevo)' }, enf)),
    b.tx ? s('text', { x: 150, y: 172, 'text-anchor': 'middle', class: 'mb-tx', fill: ['creme', 'menta', 'azul', 'ouro'].includes(b.cor) ? '#5a2d1c' : '#fffaf0', stroke: ['creme', 'menta', 'azul', 'ouro'].includes(b.cor) ? '#fffaf0' : cor, 'stroke-width': 7, 'paint-order': 'stroke' }, b.tx) : null);
}

export function telaCozinha(C, raiz) {
  const K = ler(), feitos = C.mundos.filter(m => m.missoes.every(id => E.estado().missoes[id]?.concluida)).length;
  const guardar = () => { try { localStorage.setItem(CHAVE, JSON.stringify(K, (k, v) => (k === '_pinta' ? undefined : v))); } catch { /* sem armazenamento */ } const n = K.itens.filter(i => i.nome && i.custo > 0).length; if (n > (E.estado().ajustes.cozinha || 0)) E.ajustar('cozinha', n); };
  const calc = i => { const fatias = K.imposto + (i.margem || 0); return fatias < 100 && i.custo > 0 ? arred(precoPorDivisor(i.custo, K.imposto, i.margem)) : NaN; };
  const numero = (rot, v, aoMudar, un, id) => { const i = h('input', { id, type: 'text', inputmode: 'decimal', autocomplete: 'off', value: v ? (un === 'R$' ? v.toFixed(2) : String(v)).replace('.', L(',', '.')) : v === 0 && un === '%' ? '0' : '', oninput: () => { const x = lerNumero(i.value); aoMudar(Number.isFinite(x) ? Math.max(0, x) : 0); guardar(); pintar(); } }); return h('div', { class: 'cz-campo' }, h('label', { for: id }, rot), h('span', { class: 'bn-caixa' }, un === 'R$' ? h('span', { class: 'bn-un' }, 'R$') : null, i, un === '%' ? h('span', { class: 'bn-un' }, '%') : null)); };
  const lista = h('div', { class: 'cz-itens' }), saida = h('div', { class: 'cz-saida' });
  let seq = 0;
  function cartao(i) {
    const k = `cz${++seq}`, res = h('div', { class: 'cz-res', role: 'status' });
    i._pinta = () => { const p = calc(i), usar = i.preco > 0 ? i.preco : p; res.replaceChildren(...(Number.isFinite(p) ? [h('p', {}, L('Preço da conta: ', 'Price from the sum: '), h('b', {}, reais(p)), ' · ', L('chão: ', 'floor: '), reais(piso(i.custo, K.imposto))), biscoito(usar, [{ nome: L('Custo', 'Cost'), valor: i.custo, tipo: 'custo' }, { nome: L('Imposto', 'Tax'), valor: usar * K.imposto / 100, tipo: 'taxa' }, { nome: L('Sobra', 'What\'s left'), valor: sobraExata(usar, i.custo, K.imposto), tipo: 'sobra' }], L('Seu preço:', 'Your price:')),
      K.app > 0 && K.app + K.imposto < 100 ? h('p', {}, L('No aplicativo, para a mesma sobra: ', 'On the app, for the same amount left: '), h('b', {}, reais(precoPorSobra(i.custo, K.app + K.imposto, sobra(usar, i.custo, K.imposto))))) : null,
      K.fixos > 0 ? h('p', {}, L('Sozinho, pagaria as contas do mês com ', 'On its own it would pay the month\'s bills with '), h('b', {}, (n => Number.isFinite(n) ? L(`${num(n)} vendas`, `${num(n)} sales`) : L('nenhuma quantidade: não sobra nada', 'no quantity: nothing is left'))(equilibrio(K.fixos, sobra(usar, i.custo, K.imposto))))) : null].filter(Boolean) : [h('p', { class: 'small' }, K.imposto + (i.margem || 0) >= 100 ? L('Imposto e sobra juntos precisam ficar abaixo de 100%.', 'Tax and what\'s left together must be under 100%.') : L('Escreva o custo para ver o preço.', 'Enter the cost to see the price.'))])); };
    const nome = h('input', { id: `${k}n`, type: 'text', maxlength: '40', autocomplete: 'off', value: i.nome || '', oninput: () => { i.nome = nome.value; guardar(); pintar(); } });
    return h('section', { class: 'cz-item', 'aria-label': L('Produto', 'Product') }, h('div', { class: 'cz-campos' }, h('div', { class: 'cz-campo largo' }, h('label', { for: `${k}n` }, L('Produto ou serviço', 'Product or service')), nome), numero(L('Custo de cada um', 'Cost of each'), i.custo, x => { i.custo = x; }, 'R$', `${k}c`), numero(L('Quanto quer que sobre', 'How much should be left'), i.margem, x => { i.margem = x; }, '%', `${k}m`), numero(L('Preço escolhido (opcional)', 'Chosen price (optional)'), i.preco, x => { i.preco = x; }, 'R$', `${k}p`)), res,
      h('button', { type: 'button', class: 'link-tirar', onclick: () => { K.itens.splice(K.itens.indexOf(i), 1); guardar(); montar(); } }, L('Tirar este produto', 'Remove this product')));
  }
  const linhas = () => K.itens.filter(i => i.custo > 0 && Number.isFinite(calc(i))).map(i => { const p = i.preco > 0 ? i.preco : calc(i); return { nome: i.nome || L('Sem nome', 'Unnamed'), custo: i.custo, margem: i.margem || 0, imposto: K.imposto, preco: p, app: K.app > 0 && K.app + K.imposto < 100 ? { preco: precoPorSobra(i.custo, K.app + K.imposto, sobra(p, i.custo, K.imposto)) } : null }; });
  function pintar() { K.itens.forEach(i => i._pinta?.()); const l = linhas(); saida.replaceChildren(...(l.length ? [folha(l, L('A minha tabela', 'My price list')), acoesTabela(linhas, L('minha-tabela', 'my-price-list'))] : [])); }
  function montar() { lista.replaceChildren(...K.itens.map(cartao)); pintar(); }
  if (!K.itens.length) K.itens.push({ nome: L('Brigadeiro', 'Brigadeiro truffle'), custo: 1.2, margem: 50, preco: 0 });
  const arte = h('div', { class: 'cz-arte' });
  const grupo = (rot, chave, ops) => h('fieldset', { class: 'cz-grupo' }, h('legend', {}, rot), Object.entries(ops).map(([k, v]) => { const falta = chave === 'enf' ? v[2] - feitos : 0, id = `d-${chave}-${k}`, r = h('input', { type: 'radio', name: `d-${chave}`, id, disabled: falta > 0, onchange: () => { K.bisc[chave] = k; guardar(); arte.replaceChildren(desenho(K.bisc)); } }); r.checked = K.bisc[chave] === k; const [pt, en] = chave === 'cor' ? [v[1], v[2]] : [v[0], v[1]]; return h('label', { for: id, class: 'cz-op' }, r, h('span', {}, L(pt, en), falta > 0 ? L(` (com ${v[2]} cantos prontos)`, ` (with ${v[2]} finished corners)`) : '')); }));
  const palavra = h('input', { id: 'd-tx', type: 'text', maxlength: '9', autocomplete: 'off', value: K.bisc.tx, oninput: () => { K.bisc.tx = palavra.value.slice(0, 9); guardar(); arte.replaceChildren(desenho(K.bisc)); } });
  arte.append(desenho(K.bisc));
  limpar(raiz).append(h('div', { class: 'pagina larga' }, voltar(), h('article', { class: 'papel' }, h('h1', { tabindex: '-1' }, t('cozinha')), h('p', { class: 'lead' }, L('Agora com os seus produtos: doce, conserto, aula, corte de cabelo. O que você escrever fica só neste aparelho.', 'Now with your own products: sweets, repairs, lessons, haircuts. What you type stays on this device only.')),
    h('section', { class: 'cz-comum' }, h('h2', {}, L('Vale para todos', 'Applies to all')), h('div', { class: 'cz-campos' }, numero(L('Imposto da venda', 'Sales tax'), K.imposto, x => { K.imposto = Math.min(90, x); }, '%', 'cz-imp'), numero(L('Taxas do aplicativo ou cartão', 'App or card fees'), K.app, x => { K.app = Math.min(90, x); }, '%', 'cz-app'), numero(L('Contas fixas do mês', 'Monthly fixed bills'), K.fixos, x => { K.fixos = x; }, 'R$', 'cz-fix')), lembrete()),
    h('h2', {}, L('Seus produtos', 'Your products')), lista, h('button', { type: 'button', class: 'btn creme', onclick: () => { K.itens.push({ nome: '', custo: 0, margem: 40, preco: 0 }); guardar(); montar(); lista.lastElementChild.querySelector('input').focus(); } }, L('Mais um produto', 'Add a product')), saida),
    h('article', { class: 'papel cz-decora' }, h('h2', {}, L('Decore um biscoito', 'Decorate a cookie')), h('div', { class: 'cz-duas' }, arte, h('div', {}, grupo(L('Formato', 'Shape'), 'forma', FORMAS), grupo(L('Glacê', 'Icing'), 'cor', CORES), grupo(L('Enfeite', 'Topping'), 'enf', ENF), h('div', { class: 'cz-campo' }, h('label', { for: 'd-tx' }, L('Escrever no biscoito', 'Write on the cookie')), palavra)))), rodape()));
  montar(); raiz.querySelector('h1').focus();
}
