// Bear.price: projeto final, "A tabela da padaria". Dez passos: quatro bancadas (essenciais) e seis decisões, sem dicas; no meio, o aplicativo
// muda a taxa e a coluna dele é refeita. No fim, o parecer por dimensão da rubrica e a tabela pronta em CSV e para imprimir.
// Aprovado, entra em missoes['projeto-final'] = { concluida, nota } (o banco confere no certificado).
import { t, tx, L } from './i18n.js';
import { h, rico, fala, anunciar, limpar, rodape, canto } from './ui.js';
import * as E from './estado.js';
import { abrirFoco } from './foco.js';
import { contexto, montarExercicio } from './exercicios.js';
import { guia } from './mascote.js';
import { som } from './sons.js';
import { ev } from './metricas.js';
import { totalFeitas, proximaMissao } from './progresso.js';
import { idsGanhas, novasDesde, avisoNovas } from './conquistas.js';
import { folha, acoesTabela } from './tabela.js';

const DIM = () => ({ custos: L('Custos completos', 'Complete costs'), contas: L('Contas certas', 'Correct sums'), decisoes: L('Decisões', 'Decisions'), explicacao: L('Explicação', 'Explanation') });

export function telaProjeto(C, raiz) {
  const P = C.projeto, N = P.decisoes.length;
  if (totalFeitas(C) < C.ordem.length) { fechado(C, raiz); return; }
  const F = abrirFoco(raiz, { rotuloFechar: L('Fechar o projeto', 'Close the project') });
  const G = guia(limpar, rico), dizer = G.dizer; F.lado.append(G.el);
  const escolhas = [], antes = idsGanhas(C, E.estado());
  let i = -1;
  const foco = () => { F.corpo.querySelector('h1').focus({ preventScroll: true }); scrollTo({ top: 0 }); };
  function abertura() {
    F.progresso(0, { atual: 0, total: N });
    limpar(F.corpo).append(h('p', { class: 'kicker' }, t('projeto')), h('h1', { tabindex: '-1' }, tx(P.titulo)), fala('gabriel', rico(P.cenario)),
      h('section', { class: 'ideia' }, h('h2', {}, L('Como funciona', 'How it works')), rico(P.como), h('ol', { class: 'pf-passos' }, P.decisoes.map(d => h('li', {}, tx(d.tema), d.lab ? h('small', {}, L('bancada', 'bench')) : null)))));
    dizer(L('Hoje eu fico quietinho. Quer dizer, vou tentar.', 'I\'ll keep quiet today. Well, I\'ll try.')); G.reagir('feliz');
    limpar(F.botoes).append(h('button', { type: 'button', class: 'btn morango', onclick: () => { i = 0; passo(); } }, L('Começar o projeto', 'Start the project'))); foco();
  }
  function passo() {
    F.progresso(i / N, { atual: i + 1, total: N }); F.pedirConfirmacao(true); G.reagir(null);
    const d = P.decisoes[i], x = montarExercicio(d.lab || { tipo: 'escolha', enunciado: d.enunciado, opcoes: d.opcoes });
    const aviso = h('p', { class: 'retorno aviso', hidden: true, role: 'status' });
    limpar(F.corpo).append(h('p', { class: 'kicker' }, `${t('projeto')} · ${tx(d.tema)}`), rico(d.enunciado, 'h1', { tabindex: '-1' }), (d.contexto || []).map(contexto), x.el, aviso);
    dizer(i === 4 ? L('Eu juro que não combinei isso com o aplicativo.', 'I swear I didn\'t arrange this with the app.') : d.lab ? L('Quando as metas estiverem marcadas, registre.', 'When the goals are ticked, record it.') : L('Pense na padaria daqui a um mês, não só hoje.', 'Think about the bakery a month from now, not just today.'));
    limpar(F.botoes).append(d.lab ? x.recomecar : null, h('button', { type: 'button', class: 'btn morango', onclick: () => {
      const r = x.conferir();
      if (r.vazio) { aviso.hidden = false; aviso.textContent = r.vazio; return; }
      escolhas[i] = d.lab ? { ok: !!r.ok, v: x.valores() } : [...F.corpo.querySelectorAll('input[type=radio]')].findIndex(y => y.checked);
      i++; i < N ? passo() : parecer();
    } }, L('Registrar', 'Record'))); foco();
  }
  function minhaTabela() {
    const k = P.decisoes.findIndex(d => d.lab?.modelo === 'tabela'), cen = P.decisoes[k].lab.cenario, v = { ...escolhas[k].v, ...escolhas[4].v }, app = P.decisoes[4].lab.cenario.app;
    return cen.produtos.map(p => ({ nome: tx(p.nome), custo: p.custo, margem: p.margem, imposto: cen.imposto, preco: v[`p_${p.id}`], app: p.app ? { preco: v[`a_${p.id}`], pct: app } : null }));
  }
  function parecer() {
    F.progresso(1, { atual: N, total: N, fim: true, concluido: L('Tabela entregue', 'List delivered') }); F.pedirConfirmacao(false);
    const max = d => d.pontos || Math.max(...d.opcoes.map(o => o.pontos)), pts = (d, k) => (d.lab ? (escolhas[k].ok ? d.pontos : 0) : d.opcoes[escolhas[k]].pontos);
    const nota = P.decisoes.reduce((s, d, k) => s + pts(d, k), 0), essenciais = P.decisoes.every((d, k) => !d.essencial || pts(d, k) === max(d)), ok = nota >= P.minimo && essenciais;
    ev('resposta', { licao: 'projeto-final', acertou: ok, detalhe: `nota ${nota}` });
    if (ok) { const m = E.missao('projeto-final'); m.nota = Math.max(m.nota || 0, nota); E.concluirMissao('projeto-final'); E.registrarAtividade(); E.salvar(); som.fim(); }
    G.reagir(ok ? 'feliz' : 'preocupa');
    const novas = novasDesde(C, E.estado(), antes), tab = minhaTabela(), D = DIM();
    limpar(F.corpo).append(h('p', { class: 'kicker' }, t('projeto')), h('h1', { tabindex: '-1' }, ok ? L('A lousa é sua!', 'The board is yours!') : L('Quase: a tabela volta para a bancada', 'Almost: the list goes back to the bench')),
      h('p', { class: 'fim-xp' }, L(`Nota: ${nota} de 100 (mínimo ${P.minimo})`, `Score: ${nota} out of 100 (minimum ${P.minimo})`)),
      essenciais ? null : h('p', { class: 'retorno aviso' }, L('Uma das quatro bancadas ficou incompleta. Elas são essenciais: um custo esquecido não se compensa com outros acertos.', 'One of the four benches is incomplete. They are essential: a forgotten cost isn\'t offset by other right answers.')), avisoNovas(novas),
      h('ul', { class: 'rubrica' }, Object.keys(D).map(dim => { const ds = P.decisoes.map((d, k) => [d, k]).filter(([d]) => d.dimensao === dim); return h('li', {}, h('span', {}, D[dim]), h('b', {}, `${ds.reduce((s, [d, k]) => s + pts(d, k), 0)}/${ds.reduce((s, [d]) => s + max(d), 0)}`)); })),
      ok ? folha(tab, L('A tabela da padaria', 'The bakery\'s price list')) : null, ok ? acoesTabela(() => tab, L('tabela-da-padaria', 'bakery-price-list')) : null,
      h('ol', { class: 'parecer' }, P.decisoes.map((d, k) => { const p = pts(d, k), m = max(d); return h('li', { class: p === m ? 'cheio' : 'parcial' }, h('p', { class: 'par-tit' }, h('b', {}, tx(d.tema)), h('span', {}, `${p === m ? '✓ ' : ''}${p}/${m}`)), rico(d.lab ? (p === m ? d.porque_ok : d.porque_nao) : d.opcoes[escolhas[k]].porque)); })));
    dizer(ok ? L('Eu, a Rosário e as contas do mês aprovamos. Agora faça a sua, na cozinha livre!', 'Rosário, the monthly bills and I approve. Now make your own, in the free kitchen!') : L('Leia o parecer de cada passo e tente de novo. Vale a melhor nota.', 'Read the verdict on each step and try again. Your best score counts.'));
    limpar(F.botoes).append(h('button', { type: 'button', class: 'btn creme', onclick: () => { escolhas.length = 0; abertura(); } }, L('Refazer', 'Redo')), ok ? h('a', { class: 'btn morango', href: '#/certificado' }, t('certificado')) : null);
    foco(); anunciar(F.corpo.querySelector('h1').textContent);
  }
  abertura();
}

function fechado(C, raiz) {
  const P = C.projeto, falta = C.ordem.length - totalFeitas(C), prox = proximaMissao(C);
  limpar(raiz).append(h('div', { class: 'pagina' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')), h('section', { class: 'papel' }, h('div', { class: 'cena-topo' }, canto(10, 'contorno')), h('p', { class: 'kicker' }, t('projeto')), h('h1', { tabindex: '-1' }, tx(P.titulo)),
    h('p', { class: 'lead' }, L(`Abre quando as ${C.ordem.length} missões estiverem prontas. ${falta === 1 ? 'Falta 1' : `Faltam ${falta}`}.`, `Opens when all ${C.ordem.length} missions are done. ${falta} to go.`)), fala('gabriel', rico(P.cenario)),
    h('ol', { class: 'pf-passos' }, P.decisoes.map(d => h('li', {}, tx(d.tema), d.lab ? h('small', {}, L('bancada', 'bench')) : null))),
    prox ? h('p', { class: 'acoes' }, h('a', { class: 'btn morango', href: `#/missao/${prox}` }, L('Ir para a próxima missão', 'Go to the next mission'))) : null), rodape()));
  raiz.querySelector('h1').focus();
}
