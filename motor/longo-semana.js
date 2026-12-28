// Desenhos dos vídeos longos da semana de 28/12/2026 (nomes começam com w_).
import { T, malha, plano, g, bola, caixa } from '/motor/motor.js';
import { objetos } from '/motor/cenario.js';
import { LARG2 } from '/motor/extra.js';
const S = Math.sin;
const cx = (w, h, d, cor, x = 0, y = 0, z = 0) => { const m = malha(caixa(w, h, d), cor); m.position.set(x, y, z); return m; };
const cil = (a, b, h, cor, x = 0, y = 0, z = 0) => { const m = malha(new T.CylinderGeometry(a, b, h, 14), cor); m.position.set(x, y, z); return m; };
const bo = (r, ex, ey, ez, cor, x, y, z) => { const m = malha(bola(r, ex, ey, ez), cor); m.position.set(x, y, z); return m; };
Object.assign(objetos, {
  // portão vermelho japonês no mar
  w_torii() { const o = g(); o.alto = 2.6; const V = '#d0453a'; for (const s of [-1, 1]) o.add(cil(.13, .17, 2.3, V, s * .95, 1.15, 0), cil(.08, .1, 1.3, V, s * .95, .65, .55), cil(.08, .1, 1.3, V, s * .95, .65, -.55)); o.add(cx(2.5, .16, .18, V, 0, 1.75, 0), cx(3.0, .2, .3, V, 0, 2.3, 0), cx(3.25, .12, .42, '#3a2a2a', 0, 2.46, 0), cx(.4, .42, .1, '#3a2a2a', 0, 2.02, .06)); return o; },
  // piano de armário; toca = as teclas mexem sozinhas
  w_piano(op = {}) { const o = g(); o.alto = 1.5; const M = '#5b2f22'; o.add(cx(1.7, 1.3, .45, M, 0, .68, -.1), cx(1.78, .09, .55, '#7a4632', 0, 1.36, -.08), cx(1.66, .12, .42, M, 0, .68, .26), cx(.1, .66, .1, M, -.74, .33, .38), cx(.1, .66, .1, M, .74, .33, .38), cx(1.0, .5, .03, '#7a4632', 0, 1.02, .14)); const k = []; for (let i = 0; i < 14; i++) { const b = cx(.1, .04, .32, '#fffaf0', -.68 + i * .105, .77, .3); o.add(b); k.push(b); if (![2, 6, 9, 13].includes(i)) o.add(cx(.055, .05, .18, '#17120f', -.63 + i * .105, .8, .23)); } o.anima = t => { if (op.toca) k.forEach((b, i) => { b.position.y = .77 - (S(t * 7 + i * 2.1) > .75 ? .035 : 0); }); }; return o; },
  // carro arredondado dos anos 60, sem marca
  w_carro(op = {}) { const o = g(); o.alto = 1.3; const K = op.cor ?? '#6fa8c9', E = '#17120f'; o.add(bo(.5, 2.1, .62, .95, K, 0, .52, 0), bo(.5, 1.15, .95, .85, K, -.08, .82, 0)); const v = bo(.5, .98, .72, .87, '#cfe8f2', -.08, .9, 0); o.add(v); o.add(cx(.06, .5, .9, K, -.08, 1.0, 0), cx(2.15, .07, 1.0, '#e9e2cf', 0, .34, 0)); const rs = []; for (const x of [-.62, .62]) for (const z of [-.42, .42]) { const r = g(x, .24, z); const p = cil(.24, .24, .14, E); p.rotation.x = Math.PI / 2; const c = cil(.12, .12, .16, '#e9e2cf'); c.rotation.x = Math.PI / 2; r.add(p, c); o.add(r); } o.add(bo(.1, .5, 1, 1, '#ffe9a0', 1.0, .55, .28), bo(.1, .5, 1, 1, '#ffe9a0', 1.0, .55, -.28)); return o; },
  // duas cápsulas grandes, só o desenho do objeto
  w_capsulas() { const o = g(); o.alto = 1.2; [[-.35, .5, .5, '#d0453a'], [.4, .75, -.6, '#4fb3a5']].forEach(([x, y, a, k]) => { const c = g(x, y, 0); c.rotation.z = a; c.add(cil(.2, .2, .45, k, 0, .22, 0), bo(.2, 1, 1, 1, k, 0, .45, 0), cil(.2, .2, .45, '#fffaf0', 0, -.22, 0), bo(.2, 1, 1, 1, '#fffaf0', 0, -.45, 0)); o.add(c); }); o.anima = t => { o.children[0].position.y = .5 + S(t * 2) * .05; o.children[1].position.y = .75 + S(t * 2 + 2) * .05; }; return o; },
  // urso polar curioso
  w_urso() { const o = g(); o.alto = 1.4; const B = '#f6f1e6', P = '#17120f'; o.add(bo(.5, 1.25, .85, .85, B, 0, .78, 0)); for (const [x, z] of [[-.38, .2], [-.38, -.2], [.36, .2], [.36, -.2]]) o.add(cil(.13, .15, .55, B, x, .28, z)); const c = g(.68, 1.12, .12); o.add(c); c.rotation.y = .7; c.add(bo(.27, 1, .95, 1, B, 0, 0, 0), bo(.14, 1, .8, 1.2, '#e8e0cf', 0, -.07, .24), bo(.05, 1.2, .8, 1, P, 0, -.02, .4), bo(.08, 1, 1, .5, B, -.18, .22, 0), bo(.08, 1, 1, .5, B, .18, .22, 0), bo(.03, 1, 1, 1, P, -.1, .07, .24), bo(.03, 1, 1, 1, P, .1, .07, .24)); o.anima = t => { c.rotation.z = S(t * 2) * .08; c.rotation.y = .7 + S(t * 1.1) * .25; }; return o; },
});
Object.assign(LARG2, { w_torii: 1.65, w_urso: .95, w_piano: .95, w_carro: 1.15, w_capsulas: .8 });
