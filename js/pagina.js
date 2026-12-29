// Bear.price: idioma das páginas de leitura (ementa, aulas e 404) e a etiqueta de mexer da ementa.
import { idiomaInicial, setLang, getLang, L } from './jogo/i18n.js';
import { biscoito, reais } from './jogo/bancada.js';
const prova = document.querySelector('[data-prova]');
function pintarProva() {
  if (!prova) return;
  const campo = prova.querySelector('input'), preco = +campo.value, imposto = preco * 0.04, sobra = preco - 6 - imposto;
  campo.setAttribute('aria-valuetext', reais(preco));
  prova.querySelector('[data-biscoito]').replaceChildren(biscoito(preco, [{ tipo: 'custo', nome: L('Ingredientes e embalagem', 'Ingredients and packaging'), valor: 6 }, { tipo: 'taxa', nome: L('Imposto', 'Tax'), valor: imposto }, { tipo: 'sobra', nome: L('Sobra para as contas', 'Left for the bills'), valor: sobra }], L('Etiqueta', 'Tag')));
  prova.querySelector('[data-frase]').textContent = sobra < 0 ? L('Quanto mais vende, mais perde.', 'The more it sells, the more it loses.') : sobra < 2.5 ? L('Sobra pouco. Será que dá para pagar as contas do mês?', 'Not much left. Will it pay the monthly bills?') : sobra < 4.5 ? L('Agora sim. No mundo 4 você acha este preço numa conta só.', 'That\'s more like it. In world 4 you find this price in a single sum.') : L('Sobra bastante! E a Rosário, pagaria? O mundo 7 responde.', 'Plenty left! But would Rosário pay it? World 7 answers.');
}
const TITULO = document.title;
function pintar() {
  const l = getLang(); document.documentElement.lang = l === 'en' ? 'en' : 'pt-BR';
  document.querySelectorAll('[data-l]').forEach(el => { el.hidden = el.dataset.l !== l; });
  document.querySelectorAll('[data-lang]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lang === l)));
  // em português fica o título completo da página (é o que a busca mostra); em inglês, o do topo da página
  const h = document.querySelector('h1'); document.title = l === 'pt' || !h ? TITULO : `${[...h.querySelectorAll(`[data-l=${l}]`)].map(x => x.textContent).join(' ')} · Bear.price`;
  pintarProva();
}
setLang(idiomaInicial());
document.querySelectorAll('[data-lang]').forEach(b => b.addEventListener('click', () => { setLang(b.dataset.lang, true); pintar(); }));
prova?.querySelector('input').addEventListener('input', pintarProva);
pintar();
