// Nível avançado (o Porão): joga as 14 missões, confere que o progresso antigo não muda e audita as telas novas.
// Uso: node testes/avancado.mjs http://localhost:8765/ [jogar|acesso-0|acesso-1]
import fs from 'fs';
import { createRequire } from 'module';
import { C, CHAVE, jogarMissao, responder, botao } from './ajudante.mjs';
const require = createRequire(import.meta.url), { chromium } = require('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/'), parte = process.argv[3], A = C.avancado;
let falhas = 0, oks = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };
const feita = () => ({ etapas: {}, transf: null, concluida: true, concluidaEm: 1700000000000, passo: 0, previsoes: {}, erros: [] });
// estados gravados antes de o Porão existir: sem a chave "avancado"
const antigo = (n, projeto) => ({ v: 1, ajustes: { textoMaior: false, contraste: false, animacoes: null, sons: false, metricas: true }, licoes: {}, dias: [], meta: { porSemana: 0 }, revisao: {}, revisoes: [], antesVisto: true, diagnostico: false, xp: 777,
  missoes: { ...Object.fromEntries(C.ordem.slice(0, n).map(id => [id, feita()])), ...(projeto ? { 'projeto-final': { ...feita(), nota: 90 } } : {}) } });
const b = await chromium.launch(), erros = [];
async function pagina(estado, o = {}) {
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'pt-BR', reducedMotion: 'reduce', ...o });
  const p = await ctx.newPage(); p.setDefaultTimeout(6000); p.on('pageerror', e => erros.push(e.message));
  if (estado) await p.addInitScript(([s, k, l]) => { if (!localStorage.getItem(k)) { localStorage.setItem(k, s); localStorage.setItem('code-fauna-idioma', l); } }, [JSON.stringify(estado), CHAVE, o.locale?.startsWith('en') ? 'en' : 'pt']);
  return p;
}
const ler = p => p.evaluate(k => JSON.parse(localStorage.getItem(k)), CHAVE);

if (!parte || parte === 'jogar') {
  ok(A.ordem.length === 14 && A.ordem.every(id => !C.ordem.includes(id) && !C.missoes[id]), 'as 14 ficam fora da ordem do curso');
  let p = await pagina(null);
  await p.goto(BASE); await p.locator('.alcapao:not(.aberto)').waitFor(); ok(/mundo 03/.test(await p.locator('.alcapao').textContent()), 'quem começa vê a entrada e o que falta');
  await p.goto(`${BASE}#/porao`); await p.locator('.av').first().waitFor(); ok(await p.locator('.av.travada').count() === 14, 'tudo fechado no começo');
  await p.goto(`${BASE}#/missao/av-01`); await p.waitForURL(/#\/porao/); ok(true, 'missão fechada volta ao Porão');
  p = await pagina(antigo(9)); await p.goto(`${BASE}#/porao`); await p.locator('.av').first().waitFor();
  ok(await p.locator('a.av-in').count() === A.ordem.filter(id => A.missoes[id].mundo <= 3).length, 'com 3 mundos prontos, abre só o que é deles');
  await p.goto(`${BASE}#/`); await p.locator('.cm-aqui').waitFor(); ok(await p.locator('.comodo[data-mundo="4"] .cm-aqui').count() === 1, 'o próximo passo do curso continua no mundo 4');
  p = await pagina(antigo(30, true)); const antes = antigo(30, true);
  await p.goto(`${BASE}#/certificado`); await p.locator('main h1').waitFor(); const cert = (await p.locator('main').textContent()).replace(/\s+/g, ' ');
  for (const id of A.ordem) { await jogarMissao(p, BASE, id); ok(await p.locator('.fim h1').count() === 1, id); }
  ok(/Porão inteiro/.test(await p.locator('.fim h1').textContent()), 'a última fecha o Porão');
  const st = await ler(p);
  ok(A.ordem.every(id => st.avancado[id]?.concluida) && Object.keys(st.missoes).length === 31, 'o avançado fica na gaveta dele');
  ok(JSON.stringify(st.missoes) === JSON.stringify(antes.missoes), 'nada mudou nas missões do curso');
  ok(st.xp > 777, 'as avançadas dão XP');
  await p.goto(`${BASE}?c#/certificado`); await p.locator('main h1').waitFor(); ok((await p.locator('main').textContent()).replace(/\s+/g, ' ') === cert, 'o certificado é o mesmo antes e depois');
  await p.goto(`${BASE}#/conquistas`); await p.locator('.selos').waitFor(); ok(await p.locator('.selos li.ganho img[src*="avancado"]').count() === 1, 'selo do nível avançado');
  await p.goto(`${BASE}#/diario`); await p.locator('.receita-mundo').first().waitFor(); ok(await p.locator('.receita-mundo').count() === 11, 'as regras do Porão entram no caderno');
  await p.goto(BASE); await p.locator('.alcapao.aberto').waitFor(); ok(/14 de 14/.test(await p.locator('.alcapao').textContent()), 'contagem separada na entrada');
  // conta: vai para a nuvem e volta sem perder nada dos dois lados; conta antiga, sem o campo, também entra
  const r = await p.evaluate(async () => { const E = await import('./js/jogo/estado.js'); E.carregar(); const n = E.progresso(); const g = { concluida: true, concluidaEm: 5, etapas: { 0: { pista: 0 } }, passo: 0 };
    const foi = Object.keys(n.avancado).length; E.limparProgresso(); E.juntarProgresso({ v: 1, missoes: {}, xp: 1 }); const semCampo = Object.keys(E.estado().avancado).length; E.estado().avancado['av-02'] = g; E.juntarProgresso({ v: 1, missoes: {}, avancado: { 'av-01': g, 'av-02': { ...g, etapas: { 1: { pista: 1 } } } } });
    return { foi, semCampo, a: Object.keys(E.estado().avancado).sort().join(), e: Object.keys(E.estado().avancado['av-02'].etapas).join() }; });
  ok(r.foi === 14 && r.semCampo === 0 && r.a === 'av-01,av-02' && r.e === '0,1', `junta nuvem e aparelho (${JSON.stringify(r)})`);
}
if (!parte || parte.startsWith('acesso')) {
  const AXE = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8'), alvos = [], vistos = new Set();
  for (const id of A.ordem) [...A.missoes[id].etapas, A.missoes[id].transf].forEach((e, k) => { if (e.tipo === 'lab' && !vistos.has(e.modelo)) { vistos.add(e.modelo); alvos.push([id, k, e]); } });
  ok(vistos.size === 10, `as 10 bancadas novas (${vistos.size})`);
  for (const [i, [rot, o]] of [['1280 pt', { viewport: { width: 1280, height: 900 } }], ['320 en', { viewport: { width: 320, height: 640 }, locale: 'en-GB' }]].entries()) {
    if (parte && parte !== `acesso-${i}`) continue;
    const audita = async (p, nome) => { await p.waitForTimeout(200); if (!await p.evaluate(() => !!window.axe)) await p.addScriptTag({ content: AXE });
      const r = await p.evaluate(async () => { const x = await axe.run({ runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] }); return [...x.violations.map(v => `${v.id}: ${v.nodes.slice(0, 2).map(n => n.target.join(' ')).join(' | ')}`), ...(document.documentElement.scrollWidth > innerWidth + 1 ? [`rolagem lateral ${document.documentElement.scrollWidth}`] : [])]; });
      ok(!r.length, `${rot} · ${nome}: ${r.join('; ')}`); };
    for (const n of [9, 30]) { const p = await pagina(antigo(n), { ...o, bypassCSP: true }); await p.goto(`${BASE}#/porao`); await p.locator('.av').first().waitFor(); await audita(p, `Porão com ${n} missões`); await p.goto(`${BASE}?i#/`); await p.locator('.alcapao').waitFor(); await audita(p, `casa com ${n}`); await p.context().close(); }
    for (const [id, k, e] of alvos) {
      const est = antigo(30); est.avancado = { [id]: { ...feita(), concluida: false, passo: k + 1 } };
      const p = await pagina(est, { ...o, bypassCSP: true }); await p.goto(`${BASE}#/missao/${id}`); await p.locator('.bancada').waitFor(); await audita(p, `bancada ${e.modelo}`);
      await responder(p, e); await p.locator('.piso-botoes .btn').last().click(); await p.locator('.retorno.ok').waitFor(); await audita(p, `bancada ${e.modelo}, acerto`);
      if (process.env.FOTOS) { await p.screenshot({ path: `${process.env.FOTOS}/${rot.slice(0, 3)}-${e.modelo}.png`, fullPage: true }); } await p.context().close();
    }
  }
}
ok(!erros.length, `erros na página: ${erros.join(' | ')}`);
await b.close(); console.log(`${oks} conferências, ${falhas} falha(s)`); process.exit(falhas ? 1 : 0);
