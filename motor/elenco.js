// Elenco: personagens prontos (inventados, nunca pessoas reais), ações e caras.
import { T, malha, plano, g, caps, torno, bola, caixa, pessoa, clamp, lerp, ease } from '/motor/motor.js';
const S = Math.sin, C = Math.cos, PI = Math.PI;
export const extras = {}; // enfeites criados em outros arquivos: extras.nome(p, o)
export const FIG = {
  narrador: { pele: '#c98a5e', camisa: '#ffc93a', calca: '#2f4a6d', sapato: '#fffaf0', cabelo: '#241a17', topete: 1, oculos: 1, nariz: 1.05, mangaCurta: 1 },
  chefe: { pele: '#eab08a', camisa: '#4b5f8a', calca: '#3b4a6e', manga: '#4b5f8a', sapato: '#2a1c18', cabelo: '#8b8078', bigode: '#6d635c', sobrancelha: '#5f564f', nariz: 1.3, gordo: 1, ex: ['gravata'] },
  ladrao: { pele: '#e3a67c', camisa: '#3a3f4d', manga: '#3a3f4d', calca: '#2a2d38', sapato: '#17120f', cabelo: '#17120f', nariz: 1.25, ex: ['listras', 'gorro', 'mascara'] },
  ladrao2: { pele: '#8a5a3c', camisa: '#5a3f4d', manga: '#5a3f4d', calca: '#2a2d38', sapato: '#17120f', cabelo: '#17120f', gordo: 1, escala: .94, ex: ['listras', 'gorro', 'mascara'] },
  arrombador: { pele: '#a86d47', camisa: '#d9604c', calca: '#5b4a3c', cabelo: '#241a17', bigode: '#241a17', nariz: 1.2, gordo: 1, mangaCurta: 1, ex: ['boina'] },
  jogador: { pele: '#8a5a3c', camisa: '#ffd23d', calca: '#2f62a8', cabelo: '#17120f', mangaCurta: 1, sapato: '#17120f', nariz: 1.05, ex: ['faixa'] },
  jogador2: { pele: '#e3a67c', camisa: '#ffd23d', calca: '#2f62a8', cabelo: '#4a2d1c', topete: 1, mangaCurta: 1, sapato: '#17120f', ex: ['faixa'] },
  jogador3: { pele: '#c98a5e', camisa: '#ffd23d', calca: '#2f62a8', cabelo: '#241a17', bigode: '#241a17', mangaCurta: 1, sapato: '#17120f', ex: ['faixa'] },
  torcedor: { pele: '#c98a5e', camisa: '#ffd23d', calca: '#4a6a8f', cabelo: '#33261f', mangaCurta: 1, gordo: 1, nariz: 1.2, ex: ['faixa'] },
  campista: { pele: '#f0be98', camisa: '#d9604c', calca: '#8a7450', bota: '#5a3421', cabelo: '#a8572a', lenco: '#ffd23d', chapeu: '#c9a45c', botoes: 1, nariz: 1.1 },
  vigia: { pele: '#8a5a3c', camisa: '#6f9ac4', calca: '#2c3a5c', cabelo: '#17120f', bigode: '#17120f', botoes: 1, bolso: '#5f8ab4', nariz: 1.1, ex: ['quepe'] },
  policial: { pele: '#e3a67c', camisa: '#8d9a78', calca: '#4b5a44', cabelo: '#33261f', botoes: 1, bolso: '#7d8a68', ex: ['quepe'] },
  secretaria: { pele: '#c98a5e', camisa: '#e0607e', calca: '#5b3f6e', cabelo: '#33201a', oculos: 1, nariz: .85, ex: ['coque'] },
  italiano: { pele: '#eab08a', camisa: '#7a6a4f', calca: '#4f4538', cabelo: '#33261f', bigode: '#33261f', chapeu: '#5b4a3c', nariz: 1.4, ex: ['gravata'] },
  ingles: { pele: '#f3c3a0', camisa: '#4a5568', calca: '#33394a', cabelo: '#a8572a', bigode: '#a8572a', chapeu: '#2b2f38', nariz: 1.15, ex: ['gravata'] },
  ourives: { pele: '#e3a67c', camisa: '#e9e2cf', calca: '#5b4a3c', cabelo: '#33261f', careca: 1, oculos: 1, bigode: '#33261f', gordo: 1, nariz: 1.3 },
  juiz: { pele: '#8a5a3c', camisa: '#22242c', calca: '#22242c', manga: '#22242c', cabelo: '#d8d2c6', oculos: 1, nariz: 1.1, ex: ['gravata'] },
  et: { pele: '#8b9a4a', camisa: '#8b9a4a', calca: '#75843c', manga: '#8b9a4a', sapato: '#75843c', cinto: '#75843c', cabelo: '#8b9a4a', sobrancelha: '#5d6a2e', careca: 1, nariz: .35, cabecao: 2.0, escala: .74, ex: ['et'] },
  moca1: { pele: '#c98a5e', camisa: '#e0607e', calca: '#4a6a8f', cabelo: '#33201a', nariz: .85, mangaCurta: 1, ex: ['coque'] },
  moca2: { pele: '#8a5a3c', camisa: '#5fb3a5', calca: '#5b4a7a', cabelo: '#17120f', nariz: .85, mangaCurta: 1, ex: ['rabo'], escala: .95 },
  moca3: { pele: '#efc3a2', camisa: '#f0a43c', calca: '#3f5a78', cabelo: '#6b3f24', nariz: .85, mangaCurta: 1, ex: ['rabo'], escala: 1.02 },
  militar: { pele: '#c98a5e', camisa: '#6f8fb8', calca: '#2c3a5c', cabelo: '#241a17', botoes: 1, bolso: '#5f7fa8', nariz: 1.1, sapato: '#17120f', ex: ['quepe'] },
  militar2: { pele: '#8a5a3c', camisa: '#6f8fb8', calca: '#2c3a5c', cabelo: '#17120f', bigode: '#17120f', botoes: 1, bolso: '#5f7fa8', nariz: 1.2, gordo: 1, sapato: '#17120f', ex: ['quepe'] },
  comandante_velho: { pele: '#c98a5e', camisa: '#e9e2cf', calca: '#4f4538', cabelo: '#d8d2c6', sobrancelha: '#a8a094', nariz: 1.15, botoes: 1, bolso: '#d9d0b8' },
  pescador: { pele: '#8a5a3c', camisa: '#4fa08c', calca: '#d9c49a', cabelo: '#17120f', chapeu: '#d9b96a', mangaCurta: 1, nariz: 1.15 },
  moradora: { pele: '#a86d47', camisa: '#ef7a5b', calca: '#5b4a7a', cabelo: '#17120f', mangaCurta: 1, nariz: .9, ex: ['coque'] },
  idoso: { pele: '#efc3a2', camisa: '#7d6a4f', calca: '#4f4538', cabelo: '#d8d2c6', bigode: '#d8d2c6', oculos: 1, nariz: 1.35, ex: ['gravata'] },
};
export function ator(nome) {
  const o = FIG[nome]; if (!o) throw Error('personagem desconhecido: ' + nome); const p = pessoa({ cabecao: 1.42, ...o }); const L = o.gordo ? 1.3 : 1;
  for (const e of o.ex ?? []) {
    extras[e]?.(p, o);
    if (e === 'gravata') { const c = malha(new T.ConeGeometry(.075, .2, 3), '#fffaf0'); c.position.set(0, .43, .1); c.rotation.x = PI + .12; c.scale.z = .4; p.tronco.add(c); const n = malha(caixa(.045, .04, .03), '#d0453a'); n.position.set(0, .485, .128); const q = malha(caixa(.06, .25, .015), '#d0453a'); q.position.set(0, .34, .137 + (L - 1) * .02); q.rotation.x = -.06; p.tronco.add(n, q); }
    if (e === 'faixa') { const q = malha(torno([[.204, .335], [.217, .34], [.217, .385], [.208, .39]], 18), '#2f9e55'); q.scale.set(1.08, 1, .7); p.tronco.add(q); }
    if (e === 'listras') for (const [y, r] of [[.1, .168 * L], [.21, lerp(.172 * L, .18, .3)], [.32, .198]]) { const q = malha(torno([[r, y], [r + .008, y + .004], [r + .008, y + .044], [r, y + .048]], 18), '#fffaf0', { semTraco: true }); q.scale.set(1.09, 1, .7); p.tronco.add(q); }
    if (e === 'gorro') { const q = malha(new T.SphereGeometry(.168, 18, 10, 0, PI * 2, 0, PI * .5), '#d0453a', { dupla: true }); q.scale.set(.94, 1, 1); q.position.set(0, .195, -.008); p.cabeca.add(q); const a = malha(torno([[.15, 0], [.168, .004], [.168, .05], [.15, .054]], 18), '#a83229'); a.scale.set(.95, 1, 1); a.position.set(0, .188, -.006); p.cabeca.add(a); }
    if (e === 'mascara') { const m = new T.Shape(); m.absellipse(0, 0, .098, .044, 0, PI * 2); for (const s of [-1, 1]) { const h = new T.Path(); h.absellipse(.0465 * s, 0, .031, .028, 0, PI * 2); m.holes.push(h); } const gm = new T.ShapeGeometry(m, 24), P = gm.attributes.position; for (let i = 0; i < P.count; i++) P.setZ(i, -1.15 * Math.pow(Math.abs(P.getX(i)), 1.6)); const q = new T.Mesh(gm, plano('#17120f')); q.position.set(0, .16, .1385); p.cabeca.add(q); }
    if (e === 'quepe') { const q = malha(new T.CylinderGeometry(.18, .145, .085, 20), o.camisa === '#8d9a78' ? '#4b5a44' : '#2c3a5c'); q.position.set(0, .275, 0); const a = malha(caixa(.2, .014, .11), '#17120f'); a.position.set(0, .236, .15); a.rotation.x = .22; const d = malha(bola(.022, 1, 1, .5, 8), '#ffd23d'); d.position.set(0, .275, .163); p.cabeca.add(q, a, d); }
    if (e === 'boina') { const q = malha(bola(.175, 1, .38, 1.02, 18), '#5b6b4a'); q.position.set(.012, .265, .01); q.rotation.z = -.12; p.cabeca.add(q); }
    if (e === 'et') { for (const q of p.olhos) { q.br.material = plano('#e8352b'); q.e.scale.setScalar(1.45); } p.traverse(m => { if (m.isMesh && m.material.color?.getHexString() === 'd9b34a') m.visible = false; }); for (const [x, z] of [[-.075, 0], [0, .03], [.075, 0]]) { const c = malha(bola(.042, .8, 1.5, .8, 10), '#75843c'); c.position.set(x, .3 - Math.abs(x) * .25, z); p.cabeca.add(c); } }
    if (e === 'rabo') { const q = malha(caps(.06, .03, .26, 8), o.cabelo); q.position.set(0, .2, -.15); q.rotation.x = .25; p.cabeca.add(q); for (const s of [-1, 1]) { const b = malha(bola(.016), '#ffd23d'); b.position.set(.135 * s, .075, .005); p.cabeca.add(b); } }
    if (e === 'coque') { const q = malha(bola(.075), o.cabelo); q.position.set(0, .34, -.05); p.cabeca.add(q); for (const s of [-1, 1]) { const b = malha(bola(.017), '#ffd23d'); b.position.set(.135 * s, .075, .005); p.cabeca.add(b); } }
  }
  p.cabeca.traverse(m => { if (m.isMesh) m.castShadow = m.geometry.type === 'SphereGeometry'; });
  return p;
}
export const caras = {
  feliz: { sorriso: 1, sobe: .6 }, orgulhoso: { sorriso: 1, sobe: .3, abre: .5 }, bravo: { raiva: 1, sorriso: -.9, abre: .78 }, assustado: { sobe: 1.3, abre: 1.1, boca: .75, largo: .8 }, confuso: { raiva: -.6, sobe: .6, sorriso: -.35, ox: .6 }, triste: { raiva: -1, sorriso: -1, abre: .7, oy: -.5 },
  maroto: { sorriso: 1, raiva: .8, abre: .62 }, serio: { sorriso: -.12, abre: .72 }, grito: { boca: 1.35, largo: 1.45, sobe: 1.2, abre: 1.1 }, festa: { boca: 1, largo: 1.3, sobe: 1 }, dormindo: { abre: 0, boca: .2, largo: .6 }, normal: { sorriso: .4 },
};
// Cada ação posiciona o corpo no instante t. w([x,y,z]) leva um ponto do corpo (à frente é +z) para o mundo.
export const acoes = {
  parado(p, t) { p.ombroE.rotation.set(0, 0, -.14); p.ombroD.rotation.set(0, 0, .14); p.cotoveloE.rotation.set(-.25, 0, 0); p.cotoveloD.rotation.set(-.25, 0, 0); },
  fala(p, t, w) { const a = S(t * 6.1), b = S(t * 4.7 + 1); p.alcance('E', w([-.34 - a * .05, 1.2 + a * .1, .3]), [-1, -.7, 0]); p.alcance('D', w([.34 + b * .05, 1.24 + b * .11, .3]), [1, -.7, 0]); p.maoE.rotation.z = -.5; p.maoD.rotation.z = .5; p.cabeca.rotation.z = S(t * 5) * .06; },
  aponta(p, t, w, a) { const v = a.para ?? [1.2, 1.4, .4], q = p.position, lado = (a.lado ?? (v[0] >= q.x ? 'D' : 'E')); const d = new T.Vector3(...v).sub(new T.Vector3(q.x, 1.35, q.z)).normalize().multiplyScalar(.54 + S(t * 9) * .02); p.alcance(lado, [q.x + d.x + (lado === 'D' ? .12 : -.12), 1.35 + d.y, q.z + d.z + .1], [0, -1, 0]); p['mao' + lado].dedos.forEach((f, i) => f.rotation.x = i === 1 ? 0 : -2.2); const o = lado === 'D' ? 'E' : 'D', s = o === 'D' ? 1 : -1; p.alcance(o, w([.2 * s, 1.0, .13]), [s, .1, -.3]); },
  anda(p, t, w, a) { p.andar(t * 8 * (a.ritmo ?? 1), 1); },
  corre(p, t, w, a) { p.andar(t * 15 * (a.ritmo ?? 1), 1.35); p.tronco.rotation.x = .2; },
  comemora(p, t, w, a) { const f = t * 9 + (a.fase ?? 0), j = Math.abs(S(f)); p.position.y += j * .2; for (const [n, s] of [['E', -1], ['D', 1]]) { p.alcance(n, w([.38 * s, 2.0 + S(f * 1.5 + s) * .06, .08]), [s, -.4, .1]); p['mao' + n].rotation.x = PI * .05; p['coxa' + n].rotation.x = -j * .4; p['joelho' + n].rotation.x = j * .9; } },
  ergue(p, t, w, a) { const f = t * 8 + (a.fase ?? 0), j = Math.abs(S(f)) * .14; p.position.y += j; for (const [n, s] of [['E', -1], ['D', 1]]) { p.alcance(n, w([.12 * s, 2.13, .12]), [s, -.3, .2]); p.punho(n, .5); } p.cabeca.rotation.x = -.16; },
  segura(p, t, w) { for (const [n, s] of [['E', -1], ['D', 1]]) { p.alcance(n, w([.12 * s, 1.17, .33]), [s, -.8, 0]); p.punho(n, .6); } },
  abraca(p, t, w) { p.alcance('E', w([.05, 1.18, .33]), [-1, -.7, .2]); p.alcance('D', w([-.05, 1.3, .35]), [1, -.7, .2]); p.punho('E', .5); p.punho('D', .5); p.cabeca.rotation.z = -.2; p.tronco.rotation.y = S(t * 5) * .13; },
  tranca(p, t, w) { const q = t * 5; p.alcance('E', w([-.15 + C(q) * .1, 1.18 + S(q) * .1, .43]), [-1, -.6, 0]); p.alcance('D', w([.15 - C(q) * .1, 1.18 - S(q) * .1, .43]), [1, -.6, 0]); p.punho('E', .7); p.punho('D', .7); p.tronco.rotation.x = .12; },
  martela(p, t, w) { const k = Math.max(0, S(t * 11)); p.alcance('D', w([.24, lerp(1.42, 1.78, k), lerp(.4, .22, k)]), [1, -.4, 0]); p.punho('D', .85); p.alcance('E', w([-.14, 1.42, .4]), [-1, -.7, 0]); },
  arranca(p, t, w) { const k = S(t * 9) * .07; p.alcance('D', w([.12, 1.32 + k, .42]), [1, -.6, 0]); p.alcance('E', w([-.08, 1.16 + k, .38]), [-1, -.6, 0]); p.punho('D', .8); p.punho('E', .8); p.tronco.rotation.x = .1 + k; p.tronco.rotation.z = k; },
  calma(p, t, w) { const a = S(t * 6) * .04; for (const [n, s] of [['E', -1], ['D', 1]]) { p.alcance(n, w([.25 * s, 1.27 + a, .42]), [s, -.8, 0]); p['mao' + n].rotation.x = -1.5; } },
  pensa(p, t, w) { p.alcance('D', w([.05, 1.42, .23]), [1, -1, 0]); p.punho('D', .7); p.alcance('E', w([.1, 1.12, .22]), [-1, -.6, .1]); p.cabeca.rotation.z = .14 + S(t * 2) * .03; },
  desespero(p, t, w) { for (const [n, s] of [['E', -1], ['D', 1]]) p.alcance(n, w([.21 * s, 1.68 + S(t * 26) * .008, .02]), [s, .25, 0]); p.tronco.rotation.y = S(t * 13) * .08; },
  nega(p, t, w) { p.alcance('D', w([.24 + S(t * 13) * .09, 1.58, .36]), [1, -.8, 0]); p.maoD.rotation.x = PI * .02; p.maoD.dedos.forEach((f, i) => f.rotation.x = i === 1 ? 0 : -2.2); p.alcance('E', w([-.2, 1.0, .12]), [-1, .1, -.3]); p.cabeca.rotation.y = S(t * 11) * .22; },
  ombros(p, t, w) { const k = ease(t * 4); for (const [n, s] of [['E', -1], ['D', 1]]) { p.alcance(n, w([.42 * s, lerp(1.0, 1.24, k), .22]), [s * .4, -1, 0]); p['mao' + n].rotation.x = -.8; p['mao' + n].rotation.z = .9 * s; } p.cabeca.rotation.z = .16 * k; },
  espreita(p, t, w) { for (const [n, s] of [['E', -1], ['D', 1]]) { p.alcance(n, w([.16 * s, 1.2 + S(t * 10 + s) * .04, .32]), [s, -.8, 0]); p.punho(n, .3); } p.andar2 = 1; p.tronco.rotation.x = .2; p.coxaE.rotation.x = -.45 + S(t * 5) * .3; p.coxaD.rotation.x = -.45 - S(t * 5) * .3; p.joelhoE.rotation.x = .85; p.joelhoD.rotation.x = .85; p.quadril.position.y = .84; p.cabeca.rotation.y = S(t * 3.2) * .3; },
  agachado(p, t, w) { p.quadril.position.y = .42 + S(t * 3) * .012; for (const n of ['E', 'D']) { p['coxa' + n].rotation.set(-2.0, 0, n === 'E' ? -.3 : .3); p['joelho' + n].rotation.x = 2.25; } p.tronco.rotation.x = .35; p.cabeca.rotation.x = -.35; p.alcance('E', w([-.3, .5, .42]), [-1, .2, 0]); p.alcance('D', w([.3, .5, .42]), [1, .2, 0]); },
  acena(p, t, w) { p.alcance('D', w([.42 + S(t * 11) * .1, 1.75, .12]), [1, -.5, 0]); p.maoD.rotation.set(-.1, PI, S(t * 11) * .22); p.alcance('E', w([-.24, 1.0, .1]), [-1, -.2, -.3]); },
  bate_palma(p, t, w) { const k = Math.abs(S(t * 10)) * .13; for (const [n, s] of [['E', -1], ['D', 1]]) p.alcance(n, w([(.035 + k) * s, 1.32, .35]), [s, -.7, 0]); },
};
export function zera(p) { p.andar(0, 0); p.quadril.position.set(0, .93, 0); p.tronco.rotation.set(0, 0, 0); p.cabeca.rotation.set(0, 0, 0); for (const n of ['E', 'D']) { p['mao' + n].rotation.set(0, 0, 0); p['coxa' + n].rotation.set(0, 0, 0); p['joelho' + n].rotation.set(.04, 0, 0); p.punho(n, .17); } }
