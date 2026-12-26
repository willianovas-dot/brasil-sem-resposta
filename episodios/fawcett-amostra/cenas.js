import { T, uni, mat, plano, malha, g, caps, torno, bola, caixa, pessoa, chapeu, mula, planta, selva, rng, lerp, clamp, ease, pop } from '/motor/motor.js';
const W = 1080, H = 1920, S = Math.sin;
const tempos = await (await fetch('tempos.json')).json(); const DUR = tempos.at(-1).fim;
const ff = new FontFace('Pop', 'url(/motor/Poppins-Bold.ttf)'); await ff.load(); document.fonts.add(ff);
const re = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); re.setSize(720, 1280, false); re.shadowMap.enabled = true; re.shadowMap.type = T.PCFShadowMap;
const tela = document.getElementById('c'); tela.width = W; tela.height = H; const x = tela.getContext('2d');

const DIA = { ceu: ['#f6d9a0', '#bfe0b8'], nevoa: '#bfe0a8', chao: '#5d8a3c', trilha: '#c99a5b', troncos: ['#7a5233', '#8d6340', '#64452f'], folhas: ['#2f8f4e', '#46a84f', '#1f7a52', '#7cbf45', '#2a6e44'], flor: '#ef5a6f', sol: '#fff0cf', amb: 1.5, fs: 2.6 };
const TARDE = { ceu: ['#ff9d5c', '#ffd58a'], nevoa: '#f7b877', chao: '#6f7f35', trilha: '#d08a4c', troncos: ['#6b4330', '#7d4f38', '#543629'], folhas: ['#4d8a45', '#2f7350', '#8fa53d', '#37684a'], flor: '#f04e63', sol: '#ffd9a0', amb: 1.35, fs: 2.7 };
const NOITE = { ceu: ['#0d1740', '#26407a'], nevoa: '#1c3468', chao: '#24476a', trilha: '#3d5a78', troncos: ['#2b3560', '#343d6b', '#222b50'], folhas: ['#1f5a6b', '#1a4a63', '#276b70', '#173c58'], flor: '#a86bd0', sol: '#7fa4ff', amb: 1.25, fs: .9 };

function palco(p, semente, op) {
  const c = new T.Scene(); c.fog = new T.Fog(p.nevoa, op?.perto ?? 7, op?.longe ?? 30); c.background = new T.Color(p.nevoa); c.pal = p;
  c.add(new T.HemisphereLight('#ffffff', new T.Color(p.chao).lerp(new T.Color('#ffffff'), .35), p.amb));
  const s = new T.DirectionalLight(p.sol, p.fs); s.position.set(3.2, 8, 5.5); s.castShadow = true; s.shadow.mapSize.set(1024, 1024); Object.assign(s.shadow.camera, { left: -5, right: 5, top: 7, bottom: -5, near: .5, far: 24 }); s.shadow.bias = -.0012; s.shadow.normalBias = .02; c.add(s); c.sol = s;
  if (!op?.semSelva) selva(c, semente, p, op); return c;
}
const fawcett = () => pessoa({ pele: '#e3a67c', camisa: '#c9a765', calca: '#8a6f47', bota: '#5a3421', lenco: '#c8402f', bolsa: 1, botoes: 1, bolso: '#bd9a58', cabelo: '#8b8078', barba: '#9a8d82', bigode: '#857a70', sobrancelha: '#5f564f', chapeu: '#a5793f', nariz: 1.25, escala: 1.06 });
const jack = () => pessoa({ pele: '#efb892', camisa: '#3f86b5', calca: '#7a6a55', bota: '#4b3226', cabelo: '#a8572a', topete: 1, sobrancelha: '#8a431e', nariz: .85, lenco: '#f0d060', cinto: '#3b2a20' });
const raleigh = () => pessoa({ pele: '#f3c3a0', camisa: '#d9604c', calca: '#4f5b6e', bota: '#5b3b28', cabelo: '#33261f', oculos: 1, sobrancelha: '#33261f', nariz: 1.05, cinto: '#2c2320', botoes: 1, bolso: '#c9523f' });
const ajudante = (c, k) => pessoa({ pele: k, camisa: c, calca: '#6b5a44', bota: '#4a3022', cabelo: '#241a17', bigode: '#241a17', sobrancelha: '#241a17', chapeu: '#d8b36a', nariz: 1 });

function mapaTex(carta) { // desenho do mapa / da carta
  const c = document.createElement('canvas'); c.width = 512; c.height = 360; const q = c.getContext('2d'); q.fillStyle = '#ecd6a2'; q.fillRect(0, 0, 512, 360); q.strokeStyle = '#5b3a22'; q.lineWidth = 9; q.lineCap = 'round';
  if (carta) { for (let i = 0; i < 6; i++) { q.lineWidth = 7; q.beginPath(); for (let k = 0; k <= (i === 5 ? 9 : 20); k++) q.lineTo(50 + k * 20, 60 + i * 46 + S(k * 1.7 + i) * 7); q.stroke(); } }
  else { q.fillStyle = '#a9c48a'; q.beginPath(); q.ellipse(150, 120, 90, 55, .3, 0, 7); q.fill(); q.beginPath(); q.ellipse(380, 250, 80, 60, -.3, 0, 7); q.fill(); q.strokeStyle = '#4c86a8'; q.lineWidth = 16; q.beginPath(); q.moveTo(0, 250); q.bezierCurveTo(140, 330, 220, 120, 512, 90); q.stroke(); q.strokeStyle = '#c0392b'; q.lineWidth = 9; q.setLineDash([22, 18]); q.beginPath(); q.moveTo(60, 320); q.bezierCurveTo(180, 220, 250, 330, 360, 190); q.stroke(); q.setLineDash([]); q.fillStyle = '#c0392b'; q.font = '110px Pop'; q.fillText('?', 365, 190); }
  const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t;
}
function papel(carta, w = .5, h = .36) { const m = g(); const v = malha(caixa(w, h, .008), '#e4c98f'); m.add(v); const f = new T.Mesh(new T.PlaneGeometry(w * .97, h * .96), new T.MeshToonMaterial({ map: mapaTex(carta) })); f.position.z = .0055; m.add(f); return m; }
function borboleta(cor) { const b = g(); b.asas = [-1, 1].map(s => { const a = g(); const m = malha(bola(.05, 1.1, .12, .9, 8), cor); m.position.x = .05 * s; a.add(m); b.add(a); return a; }); b.bate = t => b.asas.forEach((a, i) => a.rotation.z = (i ? 1 : -1) * (.2 + Math.abs(S(t * 16)) * 1.1)); return b; }
const mosquito = () => { const m = new T.Mesh(new T.CircleGeometry(.011, 8), plano('#17120f')); return m; };

// ---------- cenas ----------
const cenas = {};
{ // 1. caminhada confiante
  const c = palco(DIA, 11, {}), f = fawcett(); c.add(f); const bs = ['#ffb52e', '#5fc3e8'].map(k => { const b = borboleta(k); c.add(b); return b; });
  cenas.s1 = { c, fov: 38, t(t, d, cam) { const z = -3.6 + t * 1.75; f.position.set(S(t * 2) * .05, 0, z); f.andar(t * 8.4, 1); f.cabeca.rotation.y = S(t * 2.6) * .16; f.cara({ sorriso: .9, sobe: .4, abre: .9, ox: S(t * 3) * .5 }); bs.forEach((b, i) => { b.position.set(-.6 + i * 1.15 + S(t * 3 + i) * .15, 1.75 + S(t * 4 + i * 2) * .14, z + .5); b.rotation.y = t * 1.2 + i; b.bate(t + i); }); cam.position.set(.45, 1.35, z + 4.5 - t * .4); cam.lookAt(.02, 1.42, z); } };
}
{ // 2. as quatro etapas
  const c = palco(DIA, 23, {}), f = fawcett(); c.add(f);
  cenas.s2 = { c, fov: 34, t(t, d, cam) { f.andar(0, 0); f.quadril.position.y = .93 + S(t * 6) * .006; f.tronco.rotation.y = -.12; f.ombroE.rotation.set(-.15, 0, -.32); f.cotoveloE.rotation.set(-1.25, 0, .55); const k = ease(t * 4); f.alcance('D', [lerp(.3, .37, k), lerp(1.1, 1.66 + S(t * 12) * .02, k), .32], [1, -.6, 0]); f.maoD.rotation.set(Math.PI * .02, 0, 0); f.maoD.dedos.forEach((q, i) => q.rotation.x = i ? -2.3 : -.05); f.maoD.rotation.y = -.9; f.cabeca.rotation.set(-.03, .1, S(t * 5) * .05); f.cara({ sorriso: 1, sobe: .9, abre: 1, boca: Math.max(0, S(t * 17)) * .7 * (t < 1.1) }); cam.position.set(.2 - t * .05, 1.55, 3.5 - t * .15); cam.lookAt(.06, 1.7, 0); } };
}
{ // 3. o mapa de cabeça para baixo
  const c = palco(DIA, 37, {}), f = fawcett(); c.add(f); const m = papel(false, .56, .4); c.add(m); const b = borboleta('#ff7fa8'); c.add(b);
  cenas.s3 = { c, fov: 34, t(t, d, cam) {
    const perto = t > 1.25; f.andar(0, 0); f.quadril.position.y = .93; const vira = ease((t - 1.55) * 3.4) * Math.PI; m.position.set(0, 1.26 + S(t * 5) * .008, .47); m.rotation.set(-.42, 0, Math.PI + vira + S(t * 7) * .02);
    f.tronco.rotation.x = .05; f.alcance('E', [-.29, 1.2, .43], [-1, -.7, 0]); f.alcance('D', [.29, 1.2, .43], [1, -.7, 0]); f.punho('E', .7); f.punho('D', .7);
    f.cabeca.rotation.set(perto ? .12 : .2, S(t * 2.4) * .14, perto ? -.22 * (1 - ease((t - 1.55) * 3)) : 0); f.cara({ raiva: perto ? -.5 : .5, sobe: perto ? 1 : .1, abre: perto ? 1.05 : .72, oy: -.9, ox: S(t * 6) * .8, sorriso: perto ? -.5 : .1, boca: perto && t < 1.6 ? .35 : 0, largo: .6 });
    b.position.set(.3 - t * .1, 2.08 + S(t * 4) * .03, .12); b.bate(t); b.rotation.y = .6;
    if (perto) { cam.position.set(-.15, 1.7, 2.35); cam.lookAt(0, 1.76, 0); } else { cam.position.set(.6 - t * .15, 1.55, 3.55); cam.lookAt(0, 1.62, 0); } } };
}
{ // 4. os dois rapazes
  const c = palco(TARDE, 51, {}), a = jack(), b = raleigh(); a.position.set(-.36, 0, 0); b.position.set(.38, 0, .06); a.rotation.y = .16; b.rotation.y = -.16; c.add(a, b);
  const cabo = g(); c.add(cabo); const pau = malha(new T.CylinderGeometry(.014, .014, 1.15, 8), '#a9743f'); pau.position.y = .32; cabo.add(pau); const aro = malha(new T.TorusGeometry(.15, .012, 6, 22), '#e8e2d2'); aro.position.y = 1.03; cabo.add(aro); const saco = malha(new T.ConeGeometry(.15, .42, 14, 1, true), '#f6f1e2', { dupla: true }); saco.rotation.x = -Math.PI / 2; saco.position.set(0, 1.03, -.21); cabo.add(saco);
  const guarda = g(); c.add(guarda); const gp = malha(new T.CylinderGeometry(.012, .012, .95, 8), '#5b3620'); gp.position.y = .3; guarda.add(gp); for (let i = 0; i < 8; i++) { const u = malha(new T.SphereGeometry(.52, 5, 6, i * Math.PI / 4, Math.PI / 4, 0, Math.PI * .36), i % 2 ? '#fff2d8' : '#ef5a6f', { dupla: true }); u.scale.y = .8; u.position.y = .4; u.castShadow = false; guarda.add(u); }
  const ms = Array.from({ length: 9 }, mosquito); ms.forEach(m => c.add(m)); const bo = borboleta('#ffd23d'); c.add(bo);
  cenas.s4 = { c, fov: 36, t(t, d, cam) {
    const tapa = 1.62, k = clamp((t - tapa + .12) / .12), vol = ease((t - tapa - .25) * 4), fim = t > 1.35;
    a.andar(0, 0); b.andar(0, 0); a.quadril.position.y = .93 + S(t * 9) * .012; b.quadril.position.y = .93;
    const px = -.62 + S(t * 5.5) * .1; a.alcance('E', [px, 1.32, .3], [-1, -.5, 0]); a.punho('E', .8); cabo.position.set(px - .02, 1.27, .34); cabo.rotation.set(.25, 0, .25 - S(t * 5.5) * .3); a.ombroD.rotation.set(0, 0, .18); a.cotoveloD.rotation.set(-.5, 0, 0);
    a.cabeca.rotation.set(-.12, -.28 + S(t * 4) * .2, 0); a.cara({ sorriso: 1, sobe: 1, ox: -.8, oy: .7, boca: .55, largo: 1.1 });
    b.alcance('D', [.72, 1.28, .22], [1, -.6, 0]); b.punho('D', .8); guarda.position.set(.73, 1.26, .27); guarda.rotation.set(-.05, t * .6, -.05);
    const alvo = [lerp(.02, .285, k * (1 - vol)), lerp(1.2, 1.72, k * (1 - vol)), lerp(.42, .27, k * (1 - vol))]; b.alcance('E', alvo, [-.4, -1, .4]); b.maoE.rotation.x = -.3;
    b.cabeca.rotation.set(.03, .15 - (k > .9 && vol < .4 ? .34 : 0), k > .9 && vol < .4 ? -.2 : 0); b.cara({ raiva: .7, abre: k > .85 && vol < .5 ? 0 : .75, sorriso: -.9, boca: k > .9 && vol < .8 ? .6 : 0, largo: 1.2, ox: S(t * 14), oy: .2 });
    ms.forEach((m, i) => { const q = t * (5 + i * .7) + i * 2; m.position.set(.4 + Math.cos(q) * (.2 + i * .02), 1.72 + S(q * 1.3) * .2, .2 + S(q) * .22); });
    bo.position.set(-.82 + S(t * 3.3) * .16, 2.08 + S(t * 6) * .1, .4); bo.bate(t);
    if (fim) { cam.position.set(.25, 1.6, 2.5); cam.lookAt(.33, 1.66, 0); } else { cam.position.set(.05, 1.5, 4.5 - t * .25); cam.lookAt(.02, 1.5, 0); } } };
}
{ // 5. ajudantes e mula indo embora
  const c = palco(TARDE, 77, { z0: -34, longe: 34 }), f = fawcett(), a = ajudante('#e8dcc0', '#9c623f'), b = ajudante('#6fa06a', '#7c4a30'), m = mula(); c.add(f, a, b, m); const ps = Array.from({ length: 16 }, () => { const p = malha(bola(.16, 1, .8, 1, 8), '#e9c79a', { semTraco: true, semSombra: true }); c.add(p); return p; });
  cenas.s5 = { c, fov: 40, t(t, d, cam) {
    const v = 3.1, z = -1.6 - t * v; [[a, -.62, 0], [b, .68, -.5]].forEach(([p, x0, dz], i) => { p.position.set(x0, 0, z + dz); p.rotation.y = Math.PI + (i ? .06 : -.06); p.andar(t * 15 + i * 2, 1.35); p.tronco.rotation.x = .22; p.cara({ abre: 1 }); });
    a.ombroD.rotation.set(0, 0, 2.6 + S(t * 16) * .35); a.cotoveloD.rotation.set(0, 0, .2); a.cabeca.rotation.y = Math.PI * .28;
    m.position.set(.04, 0, z - 1.3); m.rotation.y = Math.PI; m.andar(t * 15);
    ps.forEach((p, i) => { const q = (t * 2.2 + i / 16) % 1; p.position.set(S(i * 5) * .6, .1 + q * .5, z + 1.1 * q + .2); p.scale.setScalar((1 - q) * (.5 + (i % 3) * .3)); });
    f.position.set(-.5, 0, 1.55); f.rotation.y = Math.PI * .84; f.andar(0, 0); f.alcance('E', [.03 + S(t * 13) * .1, 2.02, 1.2], [.7, .3, -.5]); f.maoE.rotation.set(Math.PI, 0, 0); f.maoE.dedos.forEach(q => q.rotation.x = 0); f.ombroD.rotation.set(0, 0, .25); f.cotoveloD.rotation.set(-.4, 0, 0); f.cabeca.rotation.y = -.5; f.cara({ sorriso: 1, sobe: .6 });
    cam.position.set(.4, 1.8, 5.1); cam.lookAt(-.02, 1.5, -1.5); } };
}
let fogo;
function fogueira() { const f = g(); for (let i = 0; i < 5; i++) { const l = malha(new T.CylinderGeometry(.045, .055, .5, 8), '#6b4128'); l.rotation.set(1.05, i * 1.256, 0, 'YXZ'); l.position.set(S(i * 1.256) * .12, .13, Math.cos(i * 1.256) * .12); f.add(l); } for (let i = 0; i < 9; i++) { const p = malha(bola(.07, 1.1, .7, .9, 8), '#8b93ad'); p.position.set(S(i * .698) * .34, .03, Math.cos(i * .698) * .34); f.add(p); }
  f.ch = ['#ff6a2b', '#ffa62e', '#ffe36b'].map((k, i) => { const m = new T.Mesh(torno([[.001, 0], [.17 - i * .045, .06], [.15 - i * .04, .17], [.07 - i * .018, .33 - i * .06], [.001, .5 - i * .1]], 9), plano(k)); m.position.y = .08; m.position.z = i * .05; f.add(m); return m; });
  f.luz = new T.PointLight('#ff9a4a', 9, 6, 1.6); f.luz.position.set(0, .7, .25); f.add(f.luz); f.arde = t => { f.ch.forEach((m, i) => { m.scale.set(1 + S(t * 17 + i) * .1, 1 + S(t * 13 + i * 2) * .16, 1); m.rotation.y = t * 3 + i; }); f.luz.intensity = 9 + S(t * 19) * 1.5 + S(t * 31); }; return f; }
{ // 6. a carta à noite, com olhos na mata
  const c = palco(NOITE, 91, { vao: 2.3, longe: 20 }), f = fawcett(); c.add(f); const tr = malha(new T.CylinderGeometry(.21, .23, 1.3, 12), '#5a4968'); tr.rotation.z = Math.PI / 2; tr.position.set(0, .22, -.12); c.add(tr); const fg = fogueira(); fg.position.set(-.72, 0, .55); c.add(fg);
  const p = papel(true, .3, .36); c.add(p); const pr = malha(new T.BoxGeometry(.24, .03, .3), '#7a4a2a'); c.add(pr); const pena = malha(caps(.012, .03, .2, 6), '#fff6e0'); c.add(pena);
  const olhos = [[-.88, 1.95, -2.2, .5], [.66, 2.12, -2.4, .85], [-.95, 1.5, -2.4, 1.15], [.7, 1.55, -2.1, 1.4], [-.5, 3.12, -3.1, 1.6], [.62, 3.2, -3.1, 1.85]].map(([a, b, z, q]) => { const o = g(a, b, z); o.q = q; for (const s of [-1, 1]) { const e = new T.Mesh(new T.CircleGeometry(.075, 18), plano('#ffe14d')); e.position.x = .1 * s; o.add(e); const u = new T.Mesh(new T.CircleGeometry(.026, 14), plano('#141012')); u.position.set(.1 * s, 0, .004); u.scale.y = 1.9; o.add(u); } c.add(o); return o; });
  cenas.s6 = { c, fov: 36, t(t, d, cam) {
    f.andar(0, 0); f.quadril.position.set(0, .5, 0); for (const n of ['E', 'D']) { f['coxa' + n].rotation.set(-1.42, 0, n === 'E' ? -.1 : .1); f['joelho' + n].rotation.x = 1.42; } f.tronco.rotation.x = .16;
    const olha = t > 2.15 ? ease((t - 2.15) * 6) : 0; pr.position.set(.02, .79, .36); pr.rotation.x = .3; p.position.set(.02, .825, .355); p.rotation.set(-Math.PI / 2 + .3, 0, .08); p.scale.setScalar(.78);
    const wx = .07 + S(t * 15) * .045 * (1 - olha); f.alcance('D', [wx + .06, .9, .36], [1, -.3, -.2]); f.punho('D', .75); f.alcance('E', [-.13, .84, .3], [-1, -.3, -.2]); pena.position.set(wx + .02, 1.02, .42); pena.rotation.set(.35, 0, -.35);
    f.cabeca.rotation.set(lerp(.3, -.02, olha), 0, S(t * 3) * .05); f.cara({ sorriso: 1, sobe: olha ? .9 : .2, abre: lerp(.6, 1, olha), oy: lerp(-1, 0, olha), boca: olha > .5 ? .45 : 0, largo: 1.2 }); fg.arde(t);
    olhos.forEach((o, i) => { const k = pop((t - o.q) * 5) * (t > o.q ? 1 : 0); const pi = S(t * 2.1 + i * 1.9) > .965 ? .08 : 1; o.scale.set(k, k * pi, 1); });
    cam.position.set(.12, 1.45, 4.0 - t * .15); cam.lookAt(-.06, 1.46, -.2); } };
}
{ // 7. o acampamento vazio
  const c = palco(NOITE, 103, { vao: 2.2, longe: 19 }); const tr = malha(new T.CylinderGeometry(.21, .23, 1.3, 12), '#5a4968'); tr.rotation.z = Math.PI / 2; tr.position.set(0, .22, -.12); c.add(tr);
  const fg = fogueira(); fg.ch.forEach(m => m.visible = false); fg.luz.visible = false; fg.position.set(-.72, 0, .55); c.add(fg); const ch = g(.42, .02, .85); chapeu(ch, '#a5793f'); ch.scale.setScalar(1.5); ch.rotation.set(-.16, .5, .1); c.add(ch); const p = papel(false, .5, .36); c.add(p);
  const fu = Array.from({ length: 9 }, () => { const m = new T.Mesh(bola(.1, 1, 1, 1, 14), new T.MeshBasicMaterial({ color: '#8fa6dc', transparent: true, opacity: .3, depthWrite: false })); c.add(m); return m; }); const lu = new T.PointLight('#bcd0ff', 7, 7, 1.4); lu.position.set(.2, 2.4, 2); c.add(lu); const bo = borboleta('#ffb52e'); c.add(bo);
  cenas.s7 = { c, fov: 36, t(t, d, cam) { fu.forEach((m, i) => { const q = (t * .45 + i / 9) % 1; m.position.set(-.72 + S(q * 5 + i) * .12 * (1 + q), .3 + q * 2, .55); m.scale.setScalar(S(q * Math.PI) * (.5 + q * .8)); });
    const v = clamp((t - .9) / 1.6); p.position.set(lerp(-.1, 1.5, v * v), .03 + S(v * 9) * .07 * (v > 0) + v * .9, lerp(.95, .4, v)); p.rotation.set(-Math.PI / 2 + v * 2 + S(t * 9) * .1 * v, v * 3, .3 + v * 2);
    const w = ease(t / 1.4); bo.position.set(lerp(-1.1, .42, w), lerp(1.5, .36, w) + S(t * 7) * .04 * (1 - w), .85); bo.bate(t * (w < 1 ? 1 : .25)); cam.position.set(.1, 1.55 + t * .16, 4.3 + t * .25); cam.lookAt(.0, .95 + t * .08, 0); } };
}
// ---------- textos na tela ----------
const caixaR = (a, b, w, h, r) => { x.beginPath(); x.roundRect(a, b, w, h, r); };
function etiqueta(s, cx, cy, tam, fundo, cor, k, rot = 0) { if (k <= 0) return; x.save(); x.translate(cx, cy); x.scale(k, k); x.rotate(rot); x.font = `${tam}px Pop`; const w = x.measureText(s).width + tam * .95, h = tam * 1.5; x.lineWidth = 9; x.strokeStyle = '#17120f'; caixaR(-w / 2, -h / 2, w, h, tam * .42); x.stroke(); x.fillStyle = fundo; x.fill(); x.fillStyle = cor; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(s, 0, tam * .06); x.restore(); }
function balao(ls, cx, cy, px, py, k, tam = 58) { if (k <= 0) return; x.save(); x.translate(px, py); x.scale(k, k); x.translate(-px, -py); x.font = `${tam}px Pop`; const w = Math.max(...ls.map(l => x.measureText(l).width)) + 74, h = ls.length * tam * 1.2 + 46; x.lineWidth = 10; x.strokeStyle = '#17120f'; x.fillStyle = '#fffaf0'; x.lineJoin = 'round'; const f = clamp(px, cx - w / 2 + 70, cx + w / 2 - 70), dir = py > cy ? 1 : -1, by = cy + dir * h / 2; const r = () => { caixaR(cx - w / 2, cy - h / 2, w, h, 30); }; const t = () => { x.beginPath(); x.moveTo(f - 28, by - dir * 6); x.lineTo(px, py); x.lineTo(f + 28, by - dir * 6); x.closePath(); }; r(); x.stroke(); t(); x.stroke(); r(); x.fill(); t(); x.fill(); x.fillStyle = '#17120f'; x.textAlign = 'center'; x.textBaseline = 'middle'; ls.forEach((l, i) => x.fillText(l, cx, cy + (i - (ls.length - 1) / 2) * tam * 1.2 + 4)); x.restore(); }
function estouro(s, cx, cy, k, cor, r = 150) { if (k <= 0) return; x.save(); x.translate(cx, cy); x.scale(k, k); x.rotate(-.12); x.beginPath(); for (let i = 0; i < 24; i++) { const q = i % 2 ? r * .74 : r * (1 + .12 * S(i * 3)); x.lineTo(Math.cos(i / 24 * Math.PI * 2) * q * 1.3, S(i / 24 * Math.PI * 2) * q); } x.closePath(); x.lineWidth = 11; x.lineJoin = 'round'; x.strokeStyle = '#17120f'; x.stroke(); x.fillStyle = '#fffaf0'; x.fill(); x.font = `${r * .56}px Pop`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineWidth = 12; x.strokeText(s, 0, 5); x.fillStyle = cor; x.fillText(s, 0, 5); x.restore(); }
function legenda(t) { for (const c of tempos) for (const [a, b, p] of c.pal) if (t >= a && t < b) { const k = .86 + .14 * pop((t - a) * 9); x.save(); x.translate(W / 2, 1330); x.scale(k, k); x.font = '92px Pop'; x.textAlign = 'center'; x.lineJoin = 'round'; x.lineWidth = 20; x.strokeStyle = '#17120f'; const s = p.replace(/[,:]$/, ''); x.strokeText(s, 0, 0); x.fillStyle = /sumir|amaz|quatro|cidade|ningu|dois:|rapazes|três:|embora|errado|mais/i.test(p) ? '#ffd23d' : '#ffffff'; x.fillText(s, 0, 0); x.restore(); } }
const dentro = (t, a, b = 99) => t < a ? 0 : t > b ? 0 : pop((t - a) * 6);
const passo = (n, t) => { x.save(); const k = dentro(t, .02); x.translate(140, 235); x.scale(k, k); x.beginPath(); x.arc(0, 0, 66, 0, 7); x.lineWidth = 11; x.strokeStyle = '#17120f'; x.stroke(); x.fillStyle = '#ffd23d'; x.fill(); x.fillStyle = '#17120f'; x.font = '84px Pop'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(n, 0, 6); x.restore(); };
const textos = {
  s1: t => { etiqueta('COMO SUMIR', 540, 235, 96, '#ffd23d', '#17120f', dentro(t, .08), -.03); etiqueta('NA AMAZÔNIA', 540, 385, 96, '#fffaf0', '#17120f', dentro(t, .55), .02); },
  s2: t => [['1', 'CIDADE', '#ffd23d'], ['2', 'EQUIPE', '#6fc3e8'], ['3', 'AJUDA', '#f27a6b'], ['4', 'CARTA', '#9ad06b']].forEach(([n, s, c], i) => { const k = dentro(t, .1 + i * .2); if (!k) return; x.save(); x.translate(168 + i * 248, 290); x.scale(k, k); x.rotate((i % 2 ? 1 : -1) * .03); x.lineWidth = 11; x.strokeStyle = '#17120f'; caixaR(-108, -130, 216, 260, 28); x.stroke(); x.fillStyle = '#fffaf0'; x.fill(); x.save(); x.clip(); x.fillStyle = c; x.fillRect(-108, 58, 216, 80); x.restore(); x.fillStyle = '#17120f'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = '142px Pop'; x.fillText(n, 0, -30); x.font = '43px Pop'; x.fillText(s, 0, 96); x.restore(); }),
  s3: t => { passo('1', t); balao(['TÁ DE CABEÇA', 'PRA BAIXO...'], 620, 260, 560, 440, dentro(t, 1.4, 2.7)); if (t < 1.25) ['?', '?', '?'].forEach((q, i) => { const k = dentro(t, .35 + i * .22); x.save(); x.translate(330 + i * 210, 330 - (i === 1 ? 60 : 0)); x.scale(k, k); x.rotate((i - 1) * .25); x.font = '150px Pop'; x.textAlign = 'center'; x.lineWidth = 22; x.lineJoin = 'round'; x.strokeStyle = '#17120f'; x.strokeText(q, 0, 0); x.fillStyle = ['#ffd23d', '#fffaf0', '#f27a6b'][i]; x.fillText(q, 0, 0); x.restore(); }); },
  s4: t => { passo('2', t); if (t < 1.35) { etiqueta('JACK', 330, 470, 56, '#6fc3e8', '#17120f', dentro(t, .25)); etiqueta('RALEIGH', 770, 470, 56, '#f27a6b', '#17120f', dentro(t, .45)); } estouro('PLAFT!', 300, 480, dentro(t, 1.62, 2.4), '#ef4b4b'); },
  s5: t => { passo('3', t); balao(['TCHAU,', 'CORONEL!'], 640, 420, 500, 700, dentro(t, .55)); },
  s6: t => { passo('4', t); balao(['"VAI DAR TUDO CERTO!"'], 590, 440, 560, 610, dentro(t, 2.2)); },
  s7: t => { etiqueta('29 DE MAIO DE 1925', 540, 250, 66, '#fffaf0', '#17120f', dentro(t, .25)); etiqueta('ÚLTIMA CARTA', 540, 370, 66, '#ffd23d', '#17120f', dentro(t, .6)); },
};
const cam = new T.PerspectiveCamera(36, W / H, .05, 80);
window.quadro = t => {
  const s = tempos.find(q => t < q.fim) ?? tempos.at(-1), k = cenas[s.id], l = t - s.ini, d = s.fim - s.ini; cam.fov = k.fov; cam.rotation.set(0, 0, 0); k.t(l, d, cam); const tr = clamp(1 - l / .16); cam.fov *= 1 + tr * tr * .1; cam.updateProjectionMatrix();
  uni.nevoa.value.set(k.c.pal.nevoa); uni.perto.value = k.c.fog.near; uni.longe.value = k.c.fog.far; re.render(k.c, cam); x.drawImage(re.domElement, 0, 0, W, H);
  const v = x.createRadialGradient(W / 2, H * .48, H * .34, W / 2, H * .48, H * .68); v.addColorStop(0, 'rgba(20,10,30,0)'); v.addColorStop(1, 'rgba(20,10,30,.42)'); x.fillStyle = v; x.fillRect(0, 0, W, H);
  textos[s.id]?.(l, d); legenda(t);
};
window.pega = async (t, q = .93) => { window.quadro(t); const b = await new Promise(r => tela.toBlob(r, 'image/jpeg', q)); const u = new Uint8Array(await b.arrayBuffer()); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); };
window.DUR = DUR; window.pronto = true;
