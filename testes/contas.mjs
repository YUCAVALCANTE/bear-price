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
for (const m of Object.values(C.missoes)) for (const e of [...m.etapas, m.transf]) if (e.tipo === 'lab') labs.push([m.id, e]);
for (const d of C.projeto?.decisoes || []) if (d.lab) labs.push(['projeto', d.lab]);
let falhas = 0;
for (const [id, e] of labs) {
  const passa = v => { const o = MODELOS[e.modelo](e.cenario, v); return e.metas.filter(m => !cumpre(m.c, o)); };
  const ini = inicial(e.cenario), f0 = passa(ini), f1 = passa({ ...ini, ...e.solucao });
  if (!f0.length) { falhas++; console.error(`${id}: a posição inicial já passa`); }
  if (f1.length) { falhas++; console.error(`${id}: a solução não cumpre ${JSON.stringify(f1.map(m => m.c))}`, JSON.stringify(MODELOS[e.modelo](e.cenario, { ...ini, ...e.solucao })).slice(0, 400)); }
}
if (falhas) process.exit(1);
console.log(`contas ok: números do GDD e ${labs.length} bancadas.`);
