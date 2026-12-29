// Confere a conta: os números do GDD, todas as bancadas (a posição inicial não passa, a solução passa) e o projeto final.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import { MODELOS, cumpre, inicial, piso, precoPorDivisor, precoPorSobra, sobra, equilibrio, custoUsado, arred } from '../js/jogo/contas.js';
const perto = (a, b, m) => assert.ok(Math.abs(a - b) < 0.0051, `${m || ''}: ${a} ≠ ${b}`);
perto(custoUsado(5, 1000, 300), 1.5, 'farinha'); perto(precoPorDivisor(6, 4, 36), 10, 'bolo'); perto(sobra(10, 6, 4), 3.6, 'sobra');
perto(piso(6, 4), 6.25, 'piso'); assert.equal(equilibrio(5400, 3.6), 1500); assert.equal(equilibrio(5400, sobra(8.4, 6, 4)), 2617);
assert.equal(equilibrio(5400, sobra(8.9, 6, 4)), 2123); assert.equal(equilibrio(5400, 0), Infinity);
perto(sobra(10, 6, 19.2), 2.08, 'app'); perto(arred(precoPorSobra(6, 19.2, 3.6)), 11.88, 'app igual'); perto(sobra(8, 6, 4), 1.68, 'desconto'); perto(3.6 / 1.68, 2.14, 'vezes');
perto(arred(precoPorSobra(6.18, 4, 3.6)), 10.19, 'reais'); perto(precoPorDivisor(6.18, 4, 36), 10.3, 'fatia'); perto(arred(precoPorSobra(6, 6, 3.6)), 10.21, 'seis');
for (const [c, m, p] of [[7.8, 48, 16.25], [1.6, 55, 3.9], [6, 36, 10], [0.9, 70, 3.46], [38, 45, 74.51]]) perto(arred(precoPorDivisor(c, 4, m)), p, 'tabela');
const cb = MODELOS.combo({ imposto: 4, ambos: 30, a: { preco: 3.5, custo: .9 }, b: { preco: 4, custo: 1.6 } }, { preco: 6.5 });
perto(cb.sa + cb.sb, 4.7); perto(cb.dAmbos, -0.96); perto(cb.dSo, 1.28); perto(cb.dif, 60.8); assert.equal(Math.round(cb.limite), 57);
const C = JSON.parse(fs.readFileSync(new URL('../conteudo/jogo.json', import.meta.url)));
const labs = [];
for (const m of [...Object.values(C.missoes), ...Object.values(C.avancado.missoes)]) for (const e of [...m.etapas, m.transf]) if (e.tipo === 'lab') labs.push([m.id, e]);
for (const d of C.projeto?.decisoes || []) if (d.lab) labs.push(['projeto', d.lab]);
let falhas = 0;
for (const [id, e] of labs) {
  const passa = v => { const o = MODELOS[e.modelo](e.cenario, v); return e.metas.filter(m => !cumpre(m.c, o)); };
  const ini = inicial(e.cenario), f0 = passa(ini), f1 = passa({ ...ini, ...e.solucao });
  if (!f0.length) { falhas++; console.error(`${id}: a posição inicial já passa`); }
  if (f1.length) { falhas++; console.error(`${id}: a solução não cumpre ${JSON.stringify(f1.map(m => m.c))}`, JSON.stringify(MODELOS[e.modelo](e.cenario, { ...ini, ...e.solucao })).slice(0, 400)); }
}
// Porão: os enganos comuns de cada bancada não passam; e outras respostas boas, diferentes da oficial, passam
const av = (id, k) => { const m = C.avancado.missoes[id], l = [...m.etapas, m.transf].filter(e => e.tipo === 'lab')[k]; return v => { const o = MODELOS[l.modelo](l.cenario, { ...inicial(l.cenario), ...v }); return l.metas.every(x => cumpre(x.c, o)); }; };
const confere = (id, k, erradas, boas) => { for (const v of erradas) if (av(id, k)(v)) { falhas++; console.error(`${id} bancada ${k + 1}: o engano passou`, v); } for (const v of boas) if (!av(id, k)(v)) { falhas++; console.error(`${id} bancada ${k + 1}: resposta boa recusada`, v); } };
confere('av-01', 0, [{ preco: 11 }, { preco: 12.5 }], [{ preco: 11.4 }, { preco: 12 }]);
confere('av-01', 1, [{ preco: 9 }, { preco: 10 }], [{ preco: 9.6 }, { preco: 9.8 }]);
confere('av-01', 2, [{ preco: 66 }, { preco: 75 }], [{ preco: 70 }, { preco: 72 }]);
confere('av-02', 0, [{ preco: 13 }, { preco: 8.5 }], [{ preco: 10.1 }]);
confere('av-02', 1, [{ preco: 10.5 }, { preco: 15 }], [{ preco: 13.4 }, { preco: 13.1 }]);
confere('av-02', 2, [{ preco: 3.8 }, { preco: 5 }], [{ preco: 4.1 }, { preco: 4.3 }]);
confere('av-03', 0, [{ i_s3: false }, { i_s3: false, i_s6: false, i_s7: false }], []);
confere('av-04', 0, [{ p_g: 16 }, { p_g: 25 }, { p_g: 20.5 }], [{ p_g: 19.9 }]);
confere('av-04', 1, [{ p_g: 18 }, { p_g: 27 }], [{ p_g: 21.95 }]);
confere('av-05', 0, [{ p_p: 55, p_m: 0 }, { p_p: 6.5 }, { p_p: 9 }], [{ p_p: 7.5, p_m: 12 }]);
confere('av-05', 1, [{ p_p: 9, p_m: 13, p_g: 21 }, { p_p: 8, p_m: 13, p_g: 24 }, { p_p: 6, p_m: 11, p_g: 19 }], [{ p_p: 8, p_m: 13, p_g: 21 }, { p_p: 8, p_m: 12.5, p_g: 20 }]);
confere('av-05', 2, [{ p_t: 100, p_i: 380 }, { p_t: 160, p_i: 340 }], [{ p_t: 150, p_i: 345 }]);
confere('av-06', 0, [{ p_c: 3.5, p_b: 10 }, { p_c: 4, p_b: 13 }], []);
confere('av-06', 1, [{ p_k: 12 }, { p_k: 14 }], [{ p_c: 5, p_b: 13, p_k: 14.9 }]);
confere('av-07', 0, [{ f: 70 }, { f: 50 }], []); confere('av-07', 1, [{ f: 12 }, { f: 18 }], [{ f: 14 }, { f: 16 }]); confere('av-07', 2, [{ f: 60 }, { f: 90 }], []);
confere('av-08', 0, [{ p_m: 10, p_t: 10 }, { p_m: 6, p_t: 6 }], [{ p_m: 10, p_t: 6 }]); confere('av-08', 1, [{ p_t: 5 }, { p_t: 7 }], []);
confere('av-14', 1, [{ p_p: 110, p_m: 40, p_g: 67 }], []); confere('av-10', 0, [{ i_ing: true, i_he: true, i_ent: true, preco: 60 }], [{ i_ing: true, i_he: true, i_ent: true, preco: 9 }]); confere('av-10', 1, [{ i_per: true, preco: 9.5 }, { i_per: true, preco: 60 }], [{ i_per: true, preco: 11 }]);
confere('av-09', 0, [{ p_b: 3.4, p_c: 3.3 }, { p_b: 3.5, p_c: 3.5 }], [{ p_b: 3.44, p_c: 3.43 }]); confere('av-09', 1, [{ p_a: 2.5, p_b: 2.5, p_c: 2.5 }, { p_b: 2.5, p_c: 3.2 }, { p_b: 2.8, p_c: 2.2 }, { p_b: 3.4, p_c: 3 }], [{ p_b: 3, p_c: 2.7 }]);
confere('av-09', 2, [{ p_a: 60, p_b: 40, p_c: 48 }, { p_a: 45, p_b: 45, p_c: 45 }, { p_a: 60, p_b: 50, p_c: 35 }], [{ p_a: 58, p_b: 50, p_c: 42 }]);
const T = { i_ing: true, i_he: true, i_ent: true }; confere('av-10', 0, [{ i_ing: true, i_he: true, i_ent: true, preco: 60 }], [{ i_ing: true, i_he: true, i_ent: true, preco: 9 }]); confere('av-10', 1, [{ i_per: true, preco: 9.5 }, { i_per: true, preco: 60 }], [{ i_per: true, preco: 11 }]);
confere('av-10', 2, [{ i_aju: true, i_tra: true, preco: 890 }, { i_aju: true, i_tra: true, i_ens: true, i_cam: true, preco: 1500 }], [{ i_aju: true, i_tra: true, i_ens: true, preco: 1000 }]);
confere('av-11', 0, [{ preco: 1236 }, { preco: 1308 }], [{ preco: 1273 }]); confere('av-11', 1, [{ preco: 2325 }, { preco: 2462 }], [{ preco: 2396 }, { preco: 2420 }]);
confere('av-12', 0, [{ d_ped: 'entregas', d_rota: 'pedidos' }, { d_ped: 'vendas', d_rota: 'entregas' }], []); confere('av-12', 1, [{ taxa_caf: 8 }, { pedidos_caf: 20, entregas_caf: 20 }], [{ pedidos_caf: 13, entregas_caf: 12, taxa_caf: 2 }]);
confere('av-13', 0, [{ preco: 90 }, { preco: 110 }], [{ preco: 97 }]); confere('av-13', 1, [{ cupom: 0, frete: 3, trocas: 1 }, { cupom: 3 }], [{ cupom: 4, frete: 3, trocas: 1.5 }]);
confere('av-14', 0, [{ preco: 30 }, { preco: 45 }], [{ preco: 36 }, { preco: 40 }]); confere('av-14', 1, [{ p_p: 18, p_m: 39, p_g: 72 }, { p_p: 12, p_m: 39, p_g: 66 }], [{ p_p: 18, p_m: 38, p_g: 66 }]);
confere('av-14', 2, [{ f: 30 }, { f: 45 }], [{ f: 35 }]); confere('av-14', 3, [{ i_ing: true, i_cai: true, preco: 30 }], [{ i_ing: true, i_cai: true, i_per: true, preco: 36 }]); confere('av-14', 4, [{ preco: 3075 }, { preco: 3225 }], [{ preco: 3200 }]);
if (falhas) process.exit(1);
console.log(`contas ok: números do GDD e ${labs.length} bancadas.`);
