// Bear.price: sair com a tabela. CSV (abre no Excel e no Google Planilhas) e folha para imprimir, feitos no próprio aparelho.
import { L } from './i18n.js';
import { h, limpar } from './ui.js';
import { reais, pct, lembrete } from './bancada.js';
import { sobraCheia as sobra } from './contas.js';

// linhas = [{nome, custo, margem, preco, imposto, app?: {preco, pct}}]
export const COL = () => [L('Produto', 'Product'), L('Custo', 'Cost'), L('Meta', 'Target'), L('Preço', 'Price'), L('Sobra por venda', 'Left per sale'), L('Preço no aplicativo', 'App price')];
export function baixarCsv(linhas, nome) {
  const dec = v => (v == null || !Number.isFinite(v) ? '' : v.toFixed(2).replace('.', L(',', '.')));
  // célula que começa com = + - @ viraria fórmula na planilha: entra com um apóstrofo na frente
  const cel = v => { const s = String(v ?? ''); return `"${(/^[=+\-@\t\r]/.test(s) ? `'${s}` : s).replace(/"/g, '""')}"`; }, sep = L(';', ',');
  const corpo = [COL(), ...linhas.map(l => [l.nome, dec(l.custo), l.margem == null ? '' : `${dec(l.margem)}%`, dec(l.preco), dec(sobra(l.preco, l.custo, l.imposto)), l.app ? dec(l.app.preco) : ''])].map(r => r.map(cel).join(sep));
  corpo.push('', cel(`${L('Lembrete do Gabriel', 'Gabriel\'s reminder')}: ${lembrete().textContent.replace(/^[^:]+: /, '')}`));
  const url = URL.createObjectURL(new Blob(['\ufeff', corpo.join('\r\n')], { type: 'text/csv;charset=utf-8' }));
  const a = h('a', { href: url, download: `${nome}.csv` }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 4000);
}
export function folha(linhas, titulo) {
  const C = COL();
  return h('section', { class: 'folha-tabela' }, h('p', { class: 'ft-tit' }, titulo), h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': titulo }, h('table', { class: 'tab-papel empilha' },
    h('thead', {}, h('tr', {}, COL().map(c => h('th', { scope: 'col' }, c)))),
    h('tbody', {}, linhas.map(l => h('tr', {}, h('th', { scope: 'row' }, l.nome), h('td', { 'data-rot': C[1] }, reais(l.custo)), h('td', { 'data-rot': C[2] }, l.margem == null ? '—' : pct(l.margem)), h('td', { class: 'preco', 'data-rot': C[3] }, reais(l.preco)), h('td', { 'data-rot': C[4] }, reais(sobra(l.preco, l.custo, l.imposto))), h('td', { 'data-rot': C[5] }, l.app ? reais(l.app.preco) : '—')))))), lembrete());
}
export const acoesTabela = (linhas, nome) => h('div', { class: 'acoes' }, h('button', { type: 'button', class: 'btn menta', onclick: () => baixarCsv(linhas(), nome) }, L('Baixar CSV', 'Download CSV')), h('button', { type: 'button', class: 'btn creme', onclick: () => print() }, L('Imprimir', 'Print')));
export { limpar };
