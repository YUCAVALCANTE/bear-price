// Bear.price: o Gabriel vivo. O mesmo biscoito em camadas (massa e corpo, braço da etiqueta e cabeça em quatro expressões): o CSS
// balança a cabeça, acena a etiqueta, pisca e respira. Com "reduzir movimento" ele fica parado e só troca a expressão.
import { h, bicho, nomeQuem, BICHOS } from './ui.js';

const [W, H] = BICHOS.gabriel;
export function gabrielVivo(classe = '') {
  const peca = (n, c) => h('img', { class: c, src: `img/${n}.webp`, alt: '', width: W, height: H, decoding: 'async' });
  const caras = ['normal', 'pisca', 'feliz', 'preocupa'].map(n => peca(`vivo-cabeca-${n}`, `gv-${n}`)), base = peca('vivo-base', 'gv-base'), braco = peca('vivo-braco', 'gv-braco');
  const el = h('div', { class: `gabriel-vivo carregando ${classe}`, 'aria-hidden': 'true' }, base, braco, h('div', { class: 'gv-cabeca' }, caras));
  // só aparece inteiro: sem isso, a cabeça poderia chegar depois do corpo. Se faltar uma peça, entra o biscoito de uma peça só.
  Promise.all([base, braco, caras[0]].map(i => i.decode())).catch(() => el.replaceChildren(peca('gabriel', 'gv-base'))).finally(() => el.classList.remove('carregando'));
  let tempo = null;
  const reagir = tipo => {
    clearTimeout(tempo); el.classList.remove('feliz', 'preocupa');
    if (!tipo) return;
    void el.offsetWidth; el.classList.add(tipo);
    if (tipo === 'preocupa') tempo = setTimeout(() => el.classList.remove(tipo), 2600);
  };
  // tocar nele é só um agrado: ele pula e sorri por um instante
  el.addEventListener('click', () => { reagir('feliz'); tempo = setTimeout(() => el.classList.remove('feliz'), 2600); });
  return { el, reagir };
}
// O guia das telas focadas: retrato (celular) ou corpo inteiro (computador) com o balão. dizer(texto) troca a fala.
export function guia(limpar, rico) {
  const vivo = gabrielVivo('no-palco'), balao = h('div', { class: 'balao', role: 'status' });
  const ret = h('span', { class: 'guia-ret', 'aria-hidden': 'true' }, ['', '-feliz', '-preocupa'].map(s => h('img', { class: `gr${s || '-normal'}`, src: `img/retrato-gabriel${s}.webp`, alt: '', width: 200, height: 200 })));
  const el = h('div', { class: 'guia' }, h('div', { class: 'guia-fala' }, ret, balao), vivo.el);
  return { el, balao, dizer(txt) { limpar(balao).append(rico(txt)); }, reagir(x) { vivo.reagir(x); el.dataset.humor = x || ''; } };
}
export { bicho, nomeQuem };
