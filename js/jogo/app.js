// Bear.price: abertura do jogo, rotas e telas (a casa de biscoito, um canto por mundo, caderno, selos).
// Rotas: #/  #/porao  #/mundo/N  #/missao/ID  #/revisao  #/diagnostico[/N]  #/projeto  #/diario  #/conquistas  #/certificado  #/cozinha  #/urso  #/imposto
import { aindaFechada } from './cuidados.js';
import { t, tx, L, getLang, setLang, idiomaInicial, nomeMundo } from './i18n.js';
import { h, rico, fala, anunciar, limpar, rodape, canto, bicho, cliqueSeparado } from './ui.js';
import * as E from './estado.js';
import { gabrielVivo } from './mascote.js';
import { icone } from './icones.js';
import { ligarSons, vozLigada, vozDoBicho } from './sons.js';
import { andarNoMapa } from './caminho.js';
import { telaMissao } from './missao.js';
import { telaRevisao, itensDevidos } from './revisao.js';
import { telaDiagnostico } from './diagnostico.js';
import { telaProjeto } from './projeto.js';
import { telaCertificado } from './certificado.js';
import { telaCozinha, telaUrso, telaImposto } from './paginas.js';
import { calcularConquistas, selo } from './conquistas.js';
import { fecharFoco } from './foco.js';
import { situacao, mundoLiberado, feitasNoMundo, proximaMissao, totalFeitas, dominio, liberada, avancadasFeitas, daMissao, feita } from './progresso.js';
import { iniciarMetricas } from './metricas.js';
import { iniciarConta, botaoConta, usuario, telaDeConsulta } from './conta.js';

const raiz = document.getElementById('app');
const topo = document.getElementById('topo');
let C = null;

// clicar no bicho, em qualquer tela: ele dá um pulinho e fala
document.addEventListener('click', e => {
  const b = e.target.closest?.('.gabriel-vivo');
  if (!b) return;
  if (!document.documentElement.classList.contains('sem-movimento')) b.animate?.([{ transform: 'translateY(0)' }, { transform: 'translateY(-7%)' }, { transform: 'translateY(0)' }], { duration: 420, easing: 'ease-out', composite: 'add' });
  vozDoBicho();
});

const viajante = () => h('span', { class: 'marco-anda', 'aria-hidden': 'true' }, h('img', { src: 'img/gabriel.webp', alt: '', width: 480, height: 748 })); // quem anda pelo mapa até o mundo da vez
// ---------- ajustes visuais ----------
function aplicarAjustes() {
  const a = E.estado().ajustes;
  ligarSons(a.sons !== false, a.somBicho ?? a.sons !== false); // quem já jogava sem som continua sem som
  document.documentElement.classList.toggle('texto-maior', !!a.textoMaior);
  document.documentElement.classList.toggle('contraste', !!a.contraste);
  const reduz = a.animacoes === false || (a.animacoes == null && matchMedia('(prefers-reduced-motion: reduce)').matches);
  document.documentElement.classList.toggle('sem-movimento', reduz);
}

function abrirAjustes() {
  const voltar = document.activeElement;
  const a = E.estado().ajustes;
  const fechar = () => { dlg.close(); dlg.remove(); voltar?.focus?.(); };
  const alternar = (chave, rot, desc) => {
    const id = `aj-${chave}`;
    const c = h('input', { type: 'checkbox', id, role: 'switch', onchange: () => { if (chave === 'sons') E.ajustar('somBicho', vozLigada()); E.ajustar(chave, c.checked); aplicarAjustes(); if (chave === 'somBicho') vozDoBicho(); } });
    c.checked = chave === 'animacoes' ? !document.documentElement.classList.contains('sem-movimento') : chave === 'somBicho' ? vozLigada() : a[chave] !== false && !!a[chave];
    return h('div', { class: 'aj-linha' }, h('label', { for: id }, rot), c, desc ? h('p', { class: 'small' }, desc) : null);
  };
  let confirmar = false; const separado = cliqueSeparado();
  const apagar = h('button', { type: 'button', class: 'btn creme perigo', onclick: e => {
    if (!separado(e)) return;
    if (!confirmar) { confirmar = true; apagar.textContent = t('apagarQ'); return; }
    E.limparProgresso(usuario()?.id); anunciar(t('apagado')); fechar(); rota();
  } }, usuario() ? L('Apagar meu progresso neste aparelho e na conta', 'Delete my progress on this device and in the account') : t('apagar'));
  const dlg = h('dialog', { class: 'ajustes', 'aria-labelledby': 'aj-t' },
    h('div', { class: 'aj-cab' }, h('h2', { id: 'aj-t' }, t('ajustes')), h('button', { type: 'button', class: 'botao-icone', 'aria-label': t('fechar'), onclick: fechar }, '✕')),
    h('div', { class: 'aj-linha' }, h('span', { id: 'aj-idioma' }, t('idioma')),
      h('div', { class: 'seg', role: 'group', 'aria-labelledby': 'aj-idioma' }, ['pt', 'en'].map(l => h('button', { type: 'button', 'aria-pressed': String(getLang() === l), onclick: () => { trocarIdioma(l); fechar(); } }, l === 'pt' ? 'Português' : 'English')))),
    alternar('textoMaior', t('textoMaior')), alternar('contraste', t('contraste')), alternar('animacoes', t('animacoes')), alternar('sons', L('Sons do jogo', 'Game sounds')), alternar('somBicho', L('Som do bicho', 'Animal sounds')),
    alternar('metricas', t('metricas'), t('metricasTx')), h('hr'), apagar);
  dlg.addEventListener('cancel', e => { e.preventDefault(); fechar(); });
  document.body.append(dlg);
  dlg.showModal();
}

function trocarIdioma(l) {
  setLang(l, true);
  document.title = t('titulo');
  const u = new URL(location.href); u.searchParams.delete('lang'); history.replaceState(null, '', u);
  rota();
}

// ---------- topo ----------
function montarTopo() {
  limpar(topo).append(h('div', { class: 'topo-in' },
    h('a', { class: 'voltar-cf', href: '/code-fauna/', 'aria-label': t('voltarCf') }, h('span', { 'aria-hidden': 'true' }, '‹'), h('span', { class: 'vt', 'aria-hidden': 'true' }, ' Code Fauna')),
    h('a', { class: 'marca', href: '#/' }, 'Bear.price'),
    h('nav', { class: 'topo-acoes', 'aria-label': L('Atalhos', 'Shortcuts') },
      h('div', { class: 'lang', role: 'group', 'aria-label': L('Idioma', 'Language') }, ['pt', 'en'].map(l => h('button', { type: 'button', lang: l, 'aria-pressed': String(getLang() === l), 'aria-label': l === 'pt' ? 'PT, Português' : 'EN, English', onclick: () => { if (getLang() !== l) trocarIdioma(l); } }, l.toUpperCase()))),
      h('button', { type: 'button', class: 'botao-icone', 'aria-label': t('ajustes'), onclick: abrirAjustes }, icone('engrenagem')),
      botaoConta())));
}

// ---------- início: o biscoito com o nome, o Gabriel e a casa de biscoito, com um canto por mundo ----------
function telaInicio() {
  const st = E.estado(), prox = proximaMissao(C), novo = !Object.keys(st.missoes).length, vivo = gabrielVivo('na-porta');
  setTimeout(() => vivo.reagir(novo ? null : 'feliz'), 500);
  const destino = prox ? [`#/missao/${prox}`, novo ? t('comecar') : t('continuar')] : st.missoes[C.projeto.id]?.concluida ? ['#/certificado', t('certificado')] : ['#/projeto', t('projeto')];
  const entrada = h('section', { class: 'entrada', 'aria-labelledby': 'titulo' },
    h('div', { class: 'entrada-tx' },
      h('h1', { id: 'titulo', tabindex: '-1' }, h('img', { src: 'img/logo.webp', alt: 'Bear.price', width: 900, height: 339, fetchpriority: 'high' })),
      h('div', { class: 'papel receita' }, h('p', { class: 'slogan' }, t('slogan')), h('p', { class: 'lead' }, t('lead')),
        prox && !novo ? h('p', { class: 'proxima' }, t('proximaMissao'), ' ', h('b', {}, tx(C.missoes[prox].titulo))) : null,
        h('p', { class: 'acoes' }, h('a', { class: 'btn morango grande', href: destino[0] }, destino[1])),
        novo ? h('p', { class: 'small' }, t('primeiraVez'), ' ', h('a', { href: '#/diagnostico' }, t('jaSei'))) : null)),
    vivo.el);
  limpar(raiz).append(h('div', { class: 'casa-pag' }, entrada, casa(), totalFeitas(C) ? placar() : null, prateleira(), rodape()));
  andarNoMapa(raiz.querySelector('.marco-anda'), [...raiz.querySelectorAll('.mapa [data-mundo]')].map(el => ({ id: el.dataset.mundo, el })), String(prox ? C.missoes[prox].mundo : ''), { olha: 0 });
}

function casa() {
  const prox = proximaMissao(C), tudo = totalFeitas(C) >= C.ordem.length;
  const andar = k => h('li', { class: `andar andar-${k}` }, h('h3', { class: 'andar-placa' }, `${t('ato', { n: k })} · ${tx(C.atos[k - 1].nome)}`),
    h('ol', { class: 'comodos' }, C.mundos.filter(m => m.ato === k).map(m => {
      const lib = mundoLiberado(C, m), f = feitasNoMundo(m), n = m.missoes.length, nn = String(m.numero).padStart(2, '0'), aqui = prox && m.missoes.includes(prox);
      const estado = f === n ? 'pronto' : f > 0 || aqui ? 'contorno' : 'massa';
      const corpo = [canto(m.numero, estado), h('span', { class: 'cm-placa' }, h('b', {}, `${nn} · ${nomeMundo(m.numero)}`), h('span', { class: 'cm-tema' }, tx(m.tema)),
        h('span', { class: 'cm-bolas', 'aria-hidden': 'true' }, m.missoes.map((_, i) => h('i', { class: i < f ? 'cheia' : '' }))), h('span', { class: 'visualmente-oculto' }, `. ${lib ? t('missoesDe', { a: f, b: n }) : t('travado', { n: String(m.numero - 1).padStart(2, '0') })}`)),
        aqui ? h('span', { class: 'cm-aqui' }, f || Object.keys(E.estado().missoes).length ? L('você está aqui', 'you are here') : L('comece aqui', 'start here')) : null];
      return h('li', { class: `comodo ${lib ? estado : 'fechado'}`, 'data-mundo': m.numero }, lib ? h('a', { href: `#/mundo/${m.numero}` }, corpo) : h('div', { class: 'cm-in' }, corpo), aqui ? viajante() : null);
    })));
  return h('section', { class: 'mapa', 'aria-labelledby': 'mapa-t' }, h('div', { class: 'faixa-tit' }, h('h2', { id: 'mapa-t' }, t('estante')), h('p', {}, t('estanteTx'))),
    h('div', { class: 'casa' }, h('img', { class: 'telhado', src: 'img/telhado.webp', alt: '', width: 1640, height: 430 }), h('div', { class: 'paredes' }, h('ol', { class: 'andares' }, [1, 2, 3].map(andar)),
      h('a', { class: `porta${tudo ? ' aberta' : ''}`, href: '#/projeto' }, h('b', {}, `${t('projeto')}: ${tx(C.projeto.titulo)}`), h('span', {}, E.estado().missoes[C.projeto.id]?.concluida ? t('concluida') : tudo ? t('comecarMissao') : L(`Abre com as ${C.ordem.length} missões prontas`, `Opens with all ${C.ordem.length} missions done`))))), alcapao());
}

// a entrada do Porão fica no chão da casa, sempre à vista: aberta, conta as feitas; fechada, diz o que falta
function alcapao() {
  const abertas = C.avancado.ordem.filter(id => liberada(C, id)).length, f = avancadasFeitas(C), n = C.avancado.ordem.length;
  return h('a', { class: `alcapao${abertas ? ' aberto' : ''}`, href: '#/porao' }, h('img', { src: 'img/porao/alcapao.webp', alt: '', width: 760, height: 250, loading: 'lazy' }),
    h('span', { class: 'alc-tx' }, h('b', {}, `${t('porao')} · ${t('avancado')}`), h('span', {}, abertas ? L(`${f} de ${n} missões feitas, ${abertas} ${abertas > 1 ? 'abertas' : 'aberta'}`, `${f} of ${n} missions done, ${abertas} open`) : L('Espie. A primeira abre com o mundo 03 pronto', 'Take a peek. The first opens when world 03 is done'))));
}

// ---------- o Porão: um objeto na prateleira para cada missão avançada ----------
function telaPorao() {
  const A = C.avancado, f = avancadasFeitas(C), n = A.ordem.length;
  limpar(raiz).append(h('div', { class: 'porao' }, h('div', { class: 'porao-in' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')),
    h('header', { class: 'porao-topo' }, h('img', { class: 'porao-cena', src: 'img/porao/cena.webp', alt: '', width: 1040, height: 460 }),
      h('div', { class: 'papel' }, h('p', { class: 'kicker' }, t('avancado')), h('h1', { tabindex: '-1' }, t('porao')),
        h('p', { class: 'lead' }, L('Aqui embaixo o avô do Gabriel guardava as contas difíceis. São 13 casos de quem vive de pôr preço e um projeto, com menos ajuda.', 'Down here Gabriel\'s grandfather kept the hard sums. There are 13 cases from people who price for a living, plus a project, with less help.')),
        h('p', { class: 'small' }, L('Cada objeto abre quando o mundo dele fica pronto, e a ordem é sua. Vale XP e um selo próprio. Não muda o seu certificado.', 'Each object opens when its world is done, and the order is up to you. It earns XP and its own badge. It doesn\'t change your certificate.')),
        h('p', { class: 'porao-conta' }, h('b', {}, L(`${f} de ${n} feitas`, `${f} of ${n} done`))))),
    h('ol', { class: 'prateleiras' }, A.ordem.map((id, i) => { const mi = A.missoes[id], sit = situacao(C, id), d = dominio(C, id), m = String(mi.mundo).padStart(2, '0');
      const corpo = [h('img', { src: `img/porao/${id}.webp`, alt: '', width: 300, height: 300, loading: 'lazy' }), h('i', { class: 'av-tabua' }), h('span', { class: 'av-placa' }, h('b', {}, h('span', { class: 'av-n' }, String(i + 1)), ' ', tx(mi.titulo)),
        h('small', {}, sit === 'travada' ? L(`Abre com o mundo ${m} · ${nomeMundo(mi.mundo)}`, `Opens with world ${m} · ${nomeMundo(mi.mundo)}`) : `${t(sit)}${d ? ` · ${t(`nivel${d}`)}` : ''}`))];
      return h('li', { class: `av ${sit}` }, sit === 'travada' ? h('div', { class: 'av-in' }, corpo) : h('a', { class: 'av-in', href: `#/missao/${id}` }, corpo)); }))), rodape()));
  raiz.querySelector('h1').focus();
}

function placar() {
  const st = E.estado(), nv = E.nivel(), meta = st.meta?.porSemana || 0, frac = nv.prox ? Math.min(1, ((st.xp || 0) - nv.atual) / (nv.prox - nv.atual)) : 1, barra = h('i');
  barra.style.width = `${Math.max(3, frac * 100).toFixed(0)}%`;
  return h('section', { class: 'papel placar', 'aria-label': L('Seu placar', 'Your score') }, h('dl', {}, h('div', {}, h('dt', {}, t('nivel')), h('dd', {}, `${nv.n} · ${t(`nivelNome${nv.n}`)}`)), h('div', {}, h('dt', {}, 'XP'), h('dd', {}, String(st.xp || 0))), h('div', {}, h('dt', {}, t('sequencia')), h('dd', {}, String(E.sequencia())))),
    h('div', { class: 'regua', role: 'img', 'aria-label': nv.prox ? L(`Faltam ${nv.prox - (st.xp || 0)} XP para o próximo nível`, `${nv.prox - (st.xp || 0)} XP to the next level`) : L('Nível máximo', 'Top level') }, barra),
    h('div', { class: 'meta' }, h('span', { id: 'meta-rot' }, t('meta'), meta ? `: ${t('metaDias', { a: Math.min(E.diasNaSemana(), meta), b: meta })}` : ''), h('div', { class: 'seg', role: 'group', 'aria-labelledby': 'meta-rot' }, [2, 3, 5].map(n => h('button', { type: 'button', 'aria-pressed': String(meta === n), onclick: () => { E.definirMeta(meta === n ? 0 : n); rota(); } }, L(`${n} dias`, `${n} days`))))));
}

function prateleira() {
  const dev = itensDevidos(C).length, conq = calcularConquistas(C, E.estado());
  const item = (href, img, rot, sub) => h('li', {}, h('a', { href }, h('img', { src: `img/${img}.webp`, alt: '', width: 160, height: 160, loading: 'lazy' }), h('b', {}, rot), h('small', {}, sub)));
  return h('nav', { class: 'prateleira', 'aria-label': t('gavetas') }, h('ul', {},
    item('#/cozinha', 'selos/cozinha', t('cozinha'), t('cozinhaTx')), item('#/revisao', 'selos/revisao', t('revisao'), dev ? t('revisaoTx', { n: dev }) : t('revisaoNada')),
    item('#/diario', 'enf-pao', t('diario'), t('diarioTx', { n: totalFeitas(C) })), item('#/conquistas', 'selos/primeira', t('conquistas'), t('conquistasTx', { a: conq.filter(c => c.ganha).length, b: conq.length })),
    item('#/diagnostico', 'enf-bolinho', t('jaSei'), t('jaSeiTx')), item('#/certificado', 'selos/projeto', t('certificado'), t('certificadoTx', { a: totalFeitas(C), b: C.ordem.length }))));
}

// ---------- um mundo: o canto da padaria com as três missões ----------
function telaMundo(n) {
  const m = C.mundos[n - 1];
  if (!m || !mundoLiberado(C, m)) { if (m) aindaFechada(); location.replace('#/'); return; }
  const pronto = feitasNoMundo(m) === m.missoes.length;
  limpar(raiz).append(h('div', { class: 'pagina larga' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')),
    h('article', { class: 'papel mundo' }, h('div', { class: 'mundo-topo' }, h('figure', { class: 'mundo-fig', 'aria-hidden': 'true' }, canto(m.numero, pronto ? 'pronto' : 'contorno'), bicho(C.missoes[m.missoes[m.missoes.length - 1]].quem)),
      h('div', {}, h('p', { class: 'kicker' }, `${t('ato', { n: m.ato })} · ${tx(C.atos[m.ato - 1].nome)} · ${t('mundo', { n: String(m.numero).padStart(2, '0') })}`), h('h1', { tabindex: '-1' }, nomeMundo(m.numero)), h('p', { class: 'mundo-tema' }, tx(m.tema)), rico(m.missao, 'p', { class: 'lead' }))),
      h('ol', { class: 'sumario' }, m.missoes.map((id, i) => { const mi = C.missoes[id], sit = situacao(C, id), d = dominio(C, id), rot = t(sit === 'concluida' ? 'jogarDeNovo' : sit === 'emAndamento' ? 'retomar' : 'jogar');
        return h('li', { class: sit }, h('span', { class: 'cap-n', 'aria-hidden': 'true' }, String(i + 1)), h('div', { class: 'cap-tx' }, h('p', { class: 'cap-tit' }, tx(mi.titulo), mi.desafio ? h('span', { class: 'tag' }, t('desafioAto')) : null), h('p', { class: 'small' }, sit === 'travada' ? L('Abre depois da anterior', 'Opens after the previous one') : t(sit), d ? ` · ${t(`nivel${d}`)}` : '')),
          sit === 'travada' ? null : h('a', { class: `btn mini ${sit === 'concluida' ? 'creme' : 'morango'}`, href: `#/missao/${id}`, 'aria-label': `${rot}: ${tx(mi.titulo)}` }, rot)); })),
      h('section', { class: 'sabe' }, h('h2', {}, t('vaiSaber')), rico(m.sabe))), rodape()));
  raiz.querySelector('h1').focus();
}

// ---------- caderno de receitas: as regras das missões concluídas e as palavras de cada mundo ----------
function telaDiario() {
  const mundos = C.mundos.filter(m => m.missoes.some(feita));
  limpar(raiz).append(h('div', { class: 'pagina' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')), h('article', { class: 'papel' }, h('h1', { tabindex: '-1' }, t('diario')),
    mundos.length || avancadasFeitas(C) ? [...mundos, ...(avancadasFeitas(C) ? [{ av: true, missoes: C.avancado.ordem }] : [])].map(m => h('section', { class: 'receita-mundo' }, h('h2', {}, m.av ? h('img', { class: 'canto canto-mini', src: 'img/porao/av-01.webp', alt: '', width: 300, height: 300 }) : canto(m.numero, 'pronto', 'canto-mini'), m.av ? `${t('porao')} · ${t('avancado')}` : `${String(m.numero).padStart(2, '0')} · ${nomeMundo(m.numero)}`), h('ul', {}, m.missoes.filter(feita).map(id => h('li', {}, h('b', {}, tx(daMissao(C, id).titulo)), rico(daMissao(C, id).regra), h('details', {}, h('summary', {}, t('termos')), h('dl', {}, daMissao(C, id).termos.map(x => h('div', {}, h('dt', {}, tx(x.t)), h('dd', {}, rico(x.d, 'span')))))))))))
      : fala('gabriel', h('p', {}, L('O caderno está em branco e cheira a baunilha. Cada missão concluída deixa aqui a sua regra.', 'The notebook is blank and smells of vanilla. Each mission you complete leaves its rule here.')))), rodape()));
  raiz.querySelector('h1').focus();
}

function telaConquistas() {
  const lista = calcularConquistas(C, E.estado());
  limpar(raiz).append(h('div', { class: 'pagina larga' }, h('a', { class: 'voltar', href: '#/' }, '‹ ', t('voltarEstante')), h('article', { class: 'papel' }, h('h1', { tabindex: '-1' }, t('conquistas')), h('p', { class: 'lead' }, L('Biscoitos por coisas que o jogo viu você fazer. Não liberam nada: são só gostosos de ganhar.', 'Cookies for things the game saw you do. They unlock nothing: they\'re just nice to earn.')),
    h('ul', { class: 'selos' }, lista.map(c => h('li', { class: c.ganha ? 'ganho' : 'falta' }, selo(c, c.ganha), h('b', {}, tx(c.nome)), h('small', {}, tx(c.desc)), h('small', { class: 'selo-prog' }, c.ganha ? L('Ganho', 'Earned') : `${c.a}/${c.b}`))))), rodape()));
  raiz.querySelector('h1').focus();
}

// ---------- roteador ----------
function rota() {
  if (!C) return;
  document.querySelectorAll('dialog[open]').forEach(d => { if (!d.classList.contains('ajustes')) return; });
  const [, tela, arg] = (location.hash || '#/').replace(/^#/, '').split('/');
  fecharFoco();
  montarTopo();
  document.title = t('titulo');
  if (tela === 'missao') telaMissao(C, raiz, arg);
  else if (tela === 'porao') telaPorao();
  else if (tela === 'mundo') telaMundo(+arg);
  else if (tela === 'revisao') telaRevisao(C, raiz);
  else if (tela === 'diagnostico') telaDiagnostico(C, raiz, arg ? +arg : null);
  else if (tela === 'projeto') telaProjeto(C, raiz);
  else if (tela === 'diario') telaDiario();
  else if (tela === 'conquistas') telaConquistas();
  else if (tela === 'cozinha') telaCozinha(C, raiz);
  else if (tela === 'urso') telaUrso(raiz);
  else if (tela === 'imposto') telaImposto(raiz);
  else if (tela === 'certificado') { limpar(raiz); telaCertificado(C, raiz); raiz.querySelector('h1')?.focus(); }
  else { telaInicio(); if (rota.vezes++) raiz.querySelector('h1')?.focus(); else scrollTo(0, 0); }
}
rota.vezes = 0;

// baixa as missões; se a internet falhar, avisa e deixa tentar de novo sem perder nada
async function baixar() {
  while (!C) {
    try {
      const r = await fetch('conteudo/jogo.json?v=3');
      if (!r.ok) throw new Error(String(r.status));
      C = await r.json();
    } catch {
      montarTopo();
      await new Promise(ok => {
        limpar(raiz).append(h('div', { class: 'pagina' }, h('section', { class: 'papel erro-carga', role: 'alert' }, h('img', { src: 'img/retrato-gabriel-preocupa.webp', alt: '', width: 200, height: 200 }), h('h1', { tabindex: '-1' }, t('erroCarregar')), h('p', {}, L('Seu progresso está guardado neste aparelho. Confira a conexão e tente de novo.', 'Your progress is saved on this device. Check your connection and try again.')),
          h('p', { class: 'acoes' }, h('button', { type: 'button', class: 'btn morango', onclick: e => { e.currentTarget.disabled = true; ok(); } }, t('tentarDeNovo'))))));
        raiz.querySelector('button').focus();
      });
    }
  }
}

async function iniciar() {
  E.carregar();
  setLang(idiomaInicial(), true); // guarda o idioma resolvido: a 404 e os outros jogos da Code Fauna abrem no mesmo
  aplicarAjustes();
  matchMedia('(prefers-reduced-motion: reduce)').addEventListener?.('change', aplicarAjustes);
  await baixar();
  addEventListener('hashchange', rota);
  iniciarMetricas();
  rota();
  if (!E.armazenamentoOk()) anunciar(t('semArmazenamento'));
  const aoMudarConta = () => { if (!document.body.classList.contains('em-foco')) rota(); else montarTopo(); };
  // Chegou progresso da conta ou de outra aba: a tela não é refeita por baixo de quem está respondendo, escrevendo ou navegando nela.
  let quem = usuario()?.id;
  const semAtrapalhar = () => {
    const trocou = quem !== usuario()?.id, foco = document.activeElement, campos = 'input, textarea, select, [contenteditable="true"]';
    quem = usuario()?.id;
    const ocupada = raiz.contains(foco) && (trocou ? foco.matches(campos) : foco !== raiz && !foco.matches('h1'));
    if (ocupada || (!trocou && (!telaDeConsulta() || raiz.querySelector('input[type="text"], textarea, [contenteditable="true"]')))) { montarTopo(); return; }
    const y = scrollY; aoMudarConta(); if (!trocou) scrollTo(0, y);
  };
  E.quandoVierDeFora(() => { aplicarAjustes(); semAtrapalhar(); });
  iniciarConta(semAtrapalhar);
}
iniciar();
