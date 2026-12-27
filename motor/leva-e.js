// Desenhos da equipe E (nomes começam com e_): o boi voador do Recife, 1644.
import { T, malha, plano, g, caps, torno, bola, caixa, rng } from '/motor/motor.js';
import { objetos, lugares } from '/motor/cenario.js';
import { FIG, extras } from '/motor/elenco.js';
import { LARG2 } from '/motor/extra.js';
const S = Math.sin, C = Math.cos, PI = Math.PI;
const cx = (w, h, d, cor, x = 0, y = 0, z = 0, op) => { const m = malha(caixa(w, h, d), cor, op); m.position.set(x, y, z); return m; };
const cil = (a, b, h, cor, x = 0, y = 0, z = 0, n = 14, op) => { const m = malha(new T.CylinderGeometry(a, b, h, n), cor, op); m.position.set(x, y, z); return m; };
const ret = (w, h, cor, x, y, z) => { const m = new T.Mesh(new T.PlaneGeometry(w, h), plano(cor)); m.position.set(x, y, z); return m; };
const disco = (r, cor, x, y, z) => { const m = new T.Mesh(new T.CircleGeometry(r, 26), plano(cor)); m.position.set(x, y, z); return m; };
const luz = (ceu, chao, sol, amb = 1.65, fs = 2.2, nevoa = ceu) => ({ ceu, nevoa, chao, sol, amb, fs });
const MAD = '#a8713f', MAD2 = '#7d4f2a';

// casa estreita com frontão em degraus
function casa(c, x, z, w, h, cor, telha = '#b5533a', esc = 1) {
  const o = g(x, 0, z); o.scale.setScalar(esc); c.add(o);
  o.add(cx(w, h, 1, cor, 0, h / 2, 0));
  for (let i = 0; i < 4; i++) o.add(cx(w * (1 - i * .24), .3, .5, cor, 0, h + .15 + i * .3, .24));
  o.add(cx(w * .2, .1, .56, telha, 0, h + 1.25, .24));
  for (let y = 0; y < Math.floor(h / 1.15); y++) for (const s of [-1, 1]) if (y || s > 0) { o.add(ret(w * .28, .62, '#fffaf0', s * w * .24, .75 + y * 1.1, .505), ret(w * .21, .52, '#3f5f78', s * w * .24, .75 + y * 1.1, .51)); }
  o.add(ret(w * .3, .95, '#5a3421', -w * .24, .48, .51));
  return o;
}
const FACH = [['#e9b96a', 1.5, 3.4], ['#d98a7a', 1.35, 2.7], ['#8fb8a8', 1.5, 3.1], ['#e9d9a8', 1.35, 3.7], ['#b5745a', 1.45, 2.9], ['#9fb4cf', 1.4, 3.3]];
function agua(c, z = -8, y = .02, h = 13) {
  const w = cx(60, .06, h, '#4fa3b8', 0, y, z, { semTraco: true }); c.add(w);
  const r = rng(8), os = []; for (let i = 0; i < 26; i++) { const o = cx(.5 + r() * .7, .02, .05, '#a9dce4', (r() - .5) * 12, y + .05, z - h / 2 + r() * h, { semTraco: true, semSombra: true }); o.x0 = o.position.x; o.f = r() * 6; c.add(o); os.push(o); }
  return t => os.forEach(o => o.position.x = o.x0 + S(t * 1.2 + o.f) * .25);
}
function nuvens(c, y = 7, z = -20) { const ns = [[-3, y, 1], [2.6, y + 1.4, 1.2], [.2, y + 3.2, .9]].map(([x, yy, e]) => { const n = g(x, yy, z); for (const [a, b, r] of [[-.8, 0, .6], [0, .25, .85], [.8, 0, .65]]) n.add(disco(r * e, '#ffffff', a * e, b * e, 0)); c.add(n); n.x0 = x; return n; }); return t => ns.forEach((n, i) => n.position.x = n.x0 + t * .12 * (i % 2 ? -1 : 1)); }
function varal(c, y, z, larg = 7, n = 15) { const cs = ['#ef7a3a', '#fffaf0', '#3f6fb0', '#ffd23d'], fs = []; for (let i = 0; i < n; i++) { const u = i / (n - 1) * 2 - 1, s = new T.Shape(); s.moveTo(-.15, 0); s.lineTo(.15, 0); s.lineTo(0, -.36); s.closePath(); const f = new T.Mesh(new T.ShapeGeometry(s), plano(cs[i % 4])); f.position.set(u * larg / 2, y - (1 - u * u) * .5, z); f.i = i; c.add(f); fs.push(f); } return t => fs.forEach(f => f.rotation.z = S(t * 3 + f.i) * .16); }
// ponte vista de lado; falta = vão aberto no meio
function ponteLado(c, z, y, falta = 0) {
  for (const s of [-1, 1]) { const w = 12, x = s * (falta / 2 + w / 2); c.add(cx(w, .22, 1.7, MAD, x, y, z), cx(w, .09, .09, MAD2, x, y + .78, z + .8)); for (let i = 0; i < 14; i++) c.add(cx(.09, .75, .09, MAD2, s * (falta / 2 + .1 + i * .75), y + .45, z + .8)); for (let i = 0; i < 7; i++) for (const k of [.6, -.6]) { const p = cil(.13, .15, y + .5, MAD2, s * (falta / 2 + .3 + i * 1.5), y / 2 - .3, z + k, 10); c.add(p); } for (let i = 0; i < 6; i++) { const d = cx(.09, 1.5, .09, MAD2, s * (falta / 2 + 1.05 + i * 1.5), y - .62, z + .72); d.rotation.z = .8; c.add(d); } }
}
Object.assign(lugares, {
  // beira do rio com a ponte pronta ao fundo
  e_ponte: { luz: luz('#9fdcee', '#c9ab78', '#fff3d2'), longe: 70, monta: c => { c.add(cx(60, .1, 9, '#cfae78', 0, -.05, 1.5, { semTraco: true })); const a = agua(c, -9), n = nuvens(c), v = varal(c, 4.4, -6.4, 9, 19); ponteLado(c, -7.4, 1.55); FACH.forEach(([k, w, h], i) => casa(c, -4.2 + i * 1.62, -14.5, w, h, k)); return { anima: t => { a(t); n(t); v(t); } }; } },
  // a obra parada: um buraco no meio
  e_obra: { luz: luz('#c8d8dc', '#b89a6c', '#fff0d8', 1.6, 1.9), longe: 70, monta: c => { c.add(cx(60, .1, 9, '#bfa06e', 0, -.05, 1.5, { semTraco: true })); const a = agua(c, -9), n = nuvens(c); ponteLado(c, -6.4, 1.55, 2.1); for (const x of [-.55, .5]) c.add(cil(.13, .15, 1.0, MAD2, x, .4, -6.4, 10)); FACH.forEach(([k, w, h], i) => casa(c, -4.2 + i * 1.62, -14.5, w, h, k)); for (let i = 0; i < 3; i++) c.add(cx(1.3, .13, .24, MAD, -1.75, .08 + i * .13, -1.9 + (i % 2) * .1)); return { anima: t => { a(t); n(t); } }; } },
  // em cima da ponte, olhando para a cidade
  e_deck: { luz: luz('#9fdcee', '#b98a52', '#fff3d2'), longe: 70, monta: c => { for (let i = 0; i < 26; i++) c.add(cx(4.6, .1, .84, i % 2 ? '#b98450' : '#a8713f', 0, -.05, 4 - i * .88, { semTraco: true })); const a = agua(c, -14, -1.3, 44), n = nuvens(c, 8, -34), v = varal(c, 4.7, -5, 5.2, 11), v2 = varal(c, 5.6, -11, 6, 11); for (const s of [-1, 1]) { c.add(cx(.1, .1, 23, MAD2, 2.15 * s, .95, -7), cx(.08, .08, 23, MAD2, 2.15 * s, .5, -7)); for (let i = 0; i < 13; i++) c.add(cx(.13, 1.05, .13, MAD2, 2.15 * s, .5, 3.4 - i * 1.75)); for (const z of [-5, -11]) c.add(cil(.06, .08, 5.8, MAD2, 2.5 * s, 2.7, z, 8)); } const A = g(0, 0, -18.4); c.add(A); for (const s of [-1, 1]) A.add(cx(1.3, 4.6, 1, '#d8a878', 1.75 * s, 2.3, 0)); A.add(cx(4.8, 1.5, 1, '#d8a878', 0, 4.6, 0), cx(5.2, .2, 1.2, '#fffaf0', 0, 5.4, 0), cx(1.5, 1.2, .9, '#d8a878', 0, 6.0, 0), cx(1.8, .16, 1.1, '#b5533a', 0, 6.65, 0)); FACH.forEach(([k, w, h], i) => casa(c, (i < 3 ? -7.6 : 3.4) + (i % 3) * 1.9, -21, w * 1.2, h * 1.3, k)); return { anima: t => { a(t); n(t); v(t); v2(t); } }; } },
  // sala do conde: piso xadrez, janela e planta da ponte na parede
  e_gabinete: { luz: luz('#e2cfa4', '#8a6a4a', '#ffedc8'), monta: c => { for (let i = -5; i < 6; i++) for (let j = 0; j < 7; j++) c.add(cx(.8, .1, .8, (i + j) % 2 ? '#f3e6c8' : '#4f5f6d', i * .8, -.05, -1.35 + j * .8, { semTraco: true })); c.add(cx(16, 9, .1, '#c9a468', 0, 4.5, -1.8, { semTraco: true }), cx(16, 1.0, .08, '#7a4a2a', 0, .5, -1.72), cx(16, .08, .14, '#5a3421', 0, 1.02, -1.7)); const J = g(-1.05, 2.1, -1.7); c.add(J); J.add(cx(1.1, 1.7, .06, '#5a3421'), ret(.96, 1.56, '#bfe6f0', 0, 0, .035)); for (const x of [-.24, 0, .24]) J.add(cx(.03, 1.56, .02, '#5a3421', x, 0, .045)); for (const y of [-.4, 0, .4]) J.add(cx(.96, .03, .02, '#5a3421', 0, y, .045)); const M = g(1.0, 2.15, -1.7); c.add(M); M.add(cx(1.5, 1.15, .06, '#5a3421'), ret(1.36, 1.01, '#fff3d0', 0, 0, .035), ret(1.3, .3, '#8fc9d6', 0, -.24, .038), ret(1.3, .07, '#7d4f2a', 0, .06, .042)); for (let i = 0; i < 7; i++) M.add(ret(.04, .38, '#7d4f2a', -.54 + i * .18, -.12, .042)); for (const s of [-.45, .45]) M.add(ret(.2, .24, '#d98a7a', s, .24, .042)); } },
  // sobrado alto, de onde o boi sai voando
  e_sobrado: { luz: luz('#9fdcee', '#c9ab78', '#fff3d2'), longe: 70, monta: c => { c.add(cx(60, .1, 14, '#cfae78', 0, -.05, 0, { semTraco: true })); const n = nuvens(c, 9), v = varal(c, 6.2, -1.6, 7, 15); const o = casa(c, 0, -3.6, 3.6, 5.6, '#e9b96a', '#b5533a'); o.add(cx(1.75, 1.75, .08, '#fffaf0', 0, 4.35, .55), ret(1.55, 1.55, '#3a2a35', 0, 4.35, .6), cx(1.95, .12, .3, '#7d4f2a', 0, 3.44, .62)); casa(c, -3.2, -4, 2.4, 4.2, '#8fb8a8'); casa(c, 3.2, -4, 2.4, 4.6, '#d98a7a'); return { anima: t => { n(t); v(t); } }; } },
});
// boi amarelo, de perfil para a direita
function boi(op, palha) {
  const o = g(); o.alto = 1.45; const K = op.cor ?? '#dca94e', K2 = '#f3d592', c = g(); o.add(c);
  const b = malha(bola(.38, 1.6, 1, .85, 20), K); b.position.y = .85; c.add(b);
  const cp = malha(bola(.2, 1, .8, .8), K); cp.position.set(.34, 1.2, 0); c.add(cp);
  for (const [x, y, r] of [[-.3, .98, .13], [.05, .74, .1]]) { const m = disco(r, K2, x, y, .325); c.add(m); }
  const h = g(.76, 1.12, 0); c.add(h); const fo = malha(bola(.13, 1, .8, 1.05, 14), '#e8b59a'); fo.position.set(.2, -.08, 0); h.add(malha(bola(.2, 1.15, 1, .88, 16), K), fo);
  for (const s of [-1, 1]) { const q = malha(new T.ConeGeometry(.042, .3, 8), '#fffaf0'); q.position.set(-.02, .26, .15 * s); q.rotation.x = .5 * s; const e = malha(bola(.075, .5, .6, 1.3), K); e.position.set(-.07, .06, .21 * s); h.add(q, e); }
  h.add(disco(.012, '#17120f', .3, -.06, .115));
  if (palha) { h.add(disco(.06, '#fffaf0', .09, .06, .178), disco(.045, '#17120f', .09, .06, .182)); for (const a of [0, PI / 2]) { const l = cx(.075, .014, .004, '#fffaf0', .09, .06, .187, { semTraco: true }); l.rotation.z = a + .78; h.add(l); } }
  else h.add(disco(.055, '#ffffff', .09, .06, .175), disco(.028, '#17120f', .11, .055, .18));
  const cl = malha(new T.TorusGeometry(.2, .03, 8, 22), '#c0393a'); cl.position.set(.58, 1.03, 0); cl.rotation.y = PI / 2; cl.rotation.x = 0; c.add(cl); const sn = malha(bola(.06, 1, 1.1, 1, 10), '#ffd23d'); sn.position.set(.62, .8, 0); c.add(sn);
  const ps = [[-.42, .17], [-.42, -.17], [.38, .17], [.38, -.17]].map(([x, z], i) => { const p = g(x, .62, z); p.add(cil(.08, .065, .58, K, 0, -.29, 0, 10), cil(.075, .075, .08, '#4a3a2c', 0, -.58, 0, 10)); if (palha) p.rotation.z = (x < 0 ? -.35 : .35); c.add(p); return p; });
  const rb = cil(.022, .016, .55, K, -.66, .8, 0, 6); rb.rotation.z = -.25; c.add(rb);
  if (palha) { const r = rng(4); const tufo = (x, y, z, n = 7, e = .16) => { for (let i = 0; i < n; i++) { const f = cx(.014, e + r() * .08, .014, '#ffe48a', x, y, z, { semSombra: true }); f.rotation.z = (r() - .5) * 2.4; f.rotation.x = (r() - .5) * 1.2; c.add(f); } }; tufo(-.6, 1.0, .1); tufo(.3, .52, .22); tufo(-.1, .48, .2); tufo(.55, .82, .2, 5); for (let i = 0; i < 9; i++) c.add(cx(.02, .09, .01, '#5a3421', -.36 + i * .085, .9 + S(i) * .015, .335 - Math.abs(i - 4) * .006)); }
  if (op.cordas ?? palha) for (const x of [-.35, .36]) { c.add(cil(.018, .018, 6, '#6b4a2a', x, 4.15, 0, 6)); const a = malha(new T.TorusGeometry(.36, .022, 6, 26), '#6b4a2a'); a.position.set(x, .85, 0); a.rotation.y = PI / 2; c.add(a); }
  o.anima = t => { if (palha) { c.rotation.z = S(t * 2.2) * .07; h.rotation.z = S(t * 2.2 + .6) * .05; } else if (op.voa) { ps.forEach((p, i) => p.rotation.z = S(t * 11 + i * 1.6) * .6); h.rotation.z = S(t * 4) * .12; c.rotation.z = S(t * 2.5) * .08; } else { if (op.anda) ps.forEach((p, i) => p.rotation.z = S(t * 7 + (i === 1 || i === 2 ? PI : 0)) * .35); h.rotation.z = S(t * 1.6) * .1; rb.rotation.z = -.25 + S(t * 4) * .2; } };
  return o;
}
Object.assign(objetos, {
  e_boi: (op = {}) => boi(op, 0),
  e_boi_palha: (op = {}) => boi(op, 1),
  e_roldana(op = {}) { const o = g(); o.alto = 2.6; o.add(cx(.16, 2.6, .16, MAD2, -.55, 1.3, 0), cx(1.35, .14, .14, MAD2, 0, 2.55, 0)); const e = cx(.1, .8, .1, MAD2, -.32, 2.28, 0); e.rotation.z = -.8; o.add(e); const r = g(.45, 2.2, 0); o.add(r); const w = cil(.24, .24, .12, '#c98a4a', 0, 0, 0, 22); w.rotation.x = PI / 2; const w2 = cil(.07, .07, .16, '#4f5866', 0, 0, 0, 12); w2.rotation.x = PI / 2; r.add(w, w2, cx(.34, .05, .14, MAD2)); o.add(cx(.04, .3, .04, '#4f5866', .45, 2.42, .09), cil(.02, .02, 2.2, '#e0c48a', .69, 1.1, 0, 6), cil(.02, .02, 1.5, '#e0c48a', .21, 1.45, 0, 6)); o.anima = t => r.rotation.z = t * 3; return o; },
  e_florim(op = {}) { const o = g(); o.alto = 1; const q = g(0, .5, 0); o.add(q); const m = cil(.48, .48, .09, '#ffc93a', 0, 0, 0, 34); m.rotation.x = PI / 2; q.add(m); for (const s of [-1, 1]) { const a = new T.Mesh(new T.RingGeometry(.36, .4, 32), plano('#b5822a')); a.position.z = .05 * s; q.add(a); const h = disco(.15, '#b5822a', 0, .04, .05 * s); q.add(h, ret(.2, .16, '#b5822a', 0, -.12, .051 * s)); } q.add(ret(.09, .09, '#ffe58a', -.2, .2, .052)); o.anima = t => q.rotation.y = S(t * 2.4 + (op.fase ?? 0)) * .7; return o; },
  e_cancela(op = {}) { const o = g(); o.alto = 1.4; o.add(cx(.18, 1.35, .18, MAD2, -.95, .67, 0)); const b = g(-.95, 1.12, .02); o.add(b); for (let i = 0; i < 8; i++) b.add(cx(.26, .13, .08, i % 2 ? '#fffaf0' : '#d0453a', .15 + i * .26, 0, .1)); const ab = op.abre ?? 99; o.anima = t => { const q = Math.min(1, Math.max(0, (t - ab) / .5)); b.rotation.z = q * 1.1 + S(t * 2) * .01; }; return o; },
  // esqueleto de madeira recheado de palha: o segredo por dentro
  e_palha() { const o = g(); o.alto = .8; const r = rng(9); o.add(malha(bola(.5, 1.2, .75, .8, 12), '#e8c052')); o.children[0].position.y = .32; for (let i = 0; i < 60; i++) { const a = r() * 6.28, f = cx(.02, .26, .02, r() > .5 ? '#ffe48a' : '#d9a93a', C(a) * .5 * r(), .15 + r() * .52, .25 + r() * .2, { semSombra: true }); f.rotation.z = (r() - .5) * 3; f.rotation.x = (r() - .5); o.add(f); } return o; },
});
Object.assign(LARG2, { e_boi: 1.0, e_boi_palha: 1.0, e_roldana: .75, e_florim: .5, e_cancela: 1.1, e_palha: .62 });
// chapéu de aba larga com pluma
extras.e_pluma = p => { const c = g(0, .2, -.01); c.rotation.x = -.12; p.cabeca.add(c); c.add(cil(.29, .3, .025, '#2b2a33', 0, 0, 0, 28), cil(.13, .155, .17, '#2b2a33', 0, .09, 0, 22), cil(.16, .16, .035, '#ef7a3a', 0, .03, 0, 22)); for (let i = 0; i < 6; i++) { const f = malha(bola(.055 - i * .004, 1.2, .8, .6, 10), i % 2 ? '#fffaf0' : '#ffe9c4'); f.position.set(.14 + i * .045, .06 + S(i * .55) * .11, -.02 - i * .02); c.add(f); } };
extras.e_touca = p => { const m = malha(new T.SphereGeometry(.185, 18, 10, 0, PI * 2, 0, PI * .42), '#fffaf0', { dupla: true }); m.scale.set(1.02, 1.05, 1.02); m.rotation.x = -.5; m.position.set(0, .09, -.035); p.cabeca.add(m); };
Object.assign(FIG, {
  e_conde: { pele: '#f0be98', camisa: '#2f4a7a', manga: '#2f4a7a', calca: '#8a2f3a', bota: '#4a2d1c', cinto: '#ef7a3a', cabelo: '#c98a3a', bigode: '#c98a3a', nariz: 1.15, botoes: 1, ex: ['cabelao', 'b_golao', 'e_pluma'] },
  e_melchior: { pele: '#c98a5e', camisa: '#e9dcc0', manga: '#e9dcc0', calca: '#6b5a3a', bota: '#4a2d1c', cinto: '#7a3f2a', cabelo: '#33261f', barba: '#33261f', chapeu: '#a8793f', nariz: 1.3, gordo: 1 },
  e_marujo: { pele: '#e8a884', camisa: '#c0453a', manga: '#c0453a', calca: '#e9dcc0', cabelo: '#a8572a', barba: '#a8572a', nariz: 1.3, sapato: '#17120f', lenco: '#3f6fb0' },
  e_marujo2: { pele: '#c98a5e', camisa: '#3f7a8a', manga: '#3f7a8a', calca: '#d9c08a', cabelo: '#17120f', bigode: '#17120f', nariz: 1.1, sapato: '#17120f' },
  e_moca: { pele: '#e3a67c', camisa: '#4f8a6a', manga: '#4f8a6a', calca: '#4f8a6a', cinto: '#fffaf0', cabelo: '#6b3f24', nariz: .85, sapato: '#17120f', ex: ['saia', 'e_touca'] },
  e_moca2: { pele: '#8a5a3c', camisa: '#e0803a', manga: '#e0803a', calca: '#e0803a', cinto: '#ffd23d', cabelo: '#17120f', nariz: .9, sapato: '#17120f', ex: ['coque', 'saia'] },
  e_povo: { pele: '#a86d47', camisa: '#8a78c9', manga: '#8a78c9', calca: '#5b4a3a', cabelo: '#17120f', nariz: 1.15, sapato: '#17120f', chapeu: '#c9a060' },
  e_frei: { pele: '#eab890', camisa: '#6b4a33', manga: '#6b4a33', calca: '#6b4a33', cinto: '#f3e6c8', cabelo: '#8b8078', nariz: 1.3, gordo: 1, careca: 1, sapato: '#3a2418', ex: ['saia'] },
  e_cobrador: { pele: '#f0be98', camisa: '#4b5866', manga: '#4b5866', calca: '#33394a', cabelo: '#d9b06a', bigode: '#d9b06a', nariz: 1.25, sapato: '#17120f', bolsa: 1, ex: ['b_golao'] },
});
