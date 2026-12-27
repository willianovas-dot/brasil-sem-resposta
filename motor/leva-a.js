// Desenhos novos desta equipe. Copie o jeito de motor/extra3.js: Object.assign em lugares, objetos, FIG, extras, acoes e LARG2.
import { T, malha, plano, g, caps, torno, bola, caixa, rng, clamp } from '/motor/motor.js';
import { objetos, lugares, placa } from '/motor/cenario.js';
import { FIG, extras, acoes } from '/motor/elenco.js';
import { LARG2 } from '/motor/extra.js';
const S = Math.sin, C = Math.cos, PI = Math.PI;
const cx = (w, h, d, cor, x = 0, y = 0, z = 0, op) => { const m = malha(caixa(w, h, d), cor, op); m.position.set(x, y, z); return m; };
const cil = (a, b, h, cor, x = 0, y = 0, z = 0, n = 18, op) => { const m = malha(new T.CylinderGeometry(a, b, h, n), cor, op); m.position.set(x, y, z); return m; };
const luz = (ceu, chao, sol, amb = 1.65, fs = 2.2, nevoa = ceu) => ({ ceu, nevoa, chao, sol, amb, fs });
