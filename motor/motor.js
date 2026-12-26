// Motor de desenho 3D com traço de cartoon: materiais, contorno, personagens e cenário.
import * as T from './three.module.js';
import { mergeVertices } from './BufferGeometryUtils.js';
export { T };

export const lerp = (a, b, k) => a + (b - a) * k;
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };
export const pop = x => { x = clamp(x); const c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; };
export function rng(s) { return () => { s = (s * 16807) % 2147483647; return s / 2147483647; }; }

const rampa = new T.DataTexture(new Uint8Array([120, 120, 120, 255, 200, 200, 200, 255, 255, 255, 255, 255]), 3, 1);
rampa.minFilter = rampa.magFilter = T.NearestFilter; rampa.needsUpdate = true;
const mats = {};
export function mat(cor, op = {}) {
  const k = cor + JSON.stringify(op);
  return mats[k] ??= new T.MeshToonMaterial({ color: cor, gradientMap: rampa, side: op.dupla ? T.DoubleSide : T.FrontSide, ...(op.luz ? { emissive: cor, emissiveIntensity: op.luz } : {}) });
}
export const plano = (cor, op = {}) => new T.MeshBasicMaterial({ color: cor, side: T.DoubleSide, fog: false, ...op });

export const uni = { aspecto: { value: 1080 / 1920 }, nevoa: { value: new T.Color('#9cc') }, perto: { value: 8 }, longe: { value: 40 } };
const matTraco = new T.ShaderMaterial({
  side: T.BackSide, uniforms: uni,
  vertexShader: `uniform float aspecto; varying float d;
    void main(){ vec4 mv=modelViewMatrix*vec4(position,1.); d=-mv.z; vec4 p=projectionMatrix*mv;
      vec3 n=normalize(normalMatrix*normal); float w=min(.0062,.0225/max(p.w,.1));
      p.xy+=normalize(n.xy+1e-5)*w*p.w*vec2(1./aspecto,1.); gl_Position=p; }`,
  fragmentShader: `uniform vec3 nevoa; uniform float perto,longe; varying float d;
    void main(){ gl_FragColor=vec4(mix(vec3(.055,.045,.05),nevoa,smoothstep(perto,longe,d)*.9),1.);
      #include <colorspace_fragment>
    }` });
const geoTraco = new Map();
export function malha(geo, cor, op = {}) {
  const m = new T.Mesh(geo, typeof cor === 'string' ? mat(cor, op) : cor);
  m.castShadow = !op.semSombra; m.receiveShadow = true;
  if (!op.semTraco) {
    if (!geoTraco.has(geo)) { let g = geo.clone(); g.deleteAttribute('normal'); g.deleteAttribute('uv'); g = mergeVertices(g, 1e-4); g.computeVertexNormals(); geoTraco.set(geo, g); }
    m.add(new T.Mesh(geoTraco.get(geo), matTraco));
  }
  return m;
}
export const g = (x = 0, y = 0, z = 0) => { const o = new T.Group(); o.position.set(x, y, z); return o; };
const caps = (r1, r2, h, n = 10) => { // membro afinando, com pontas arredondadas, pendurado do ponto 0 para baixo
  const p = []; for (let i = 0; i <= 4; i++) { const a = Math.PI / 2 * i / 4; p.push(new T.Vector2(Math.max(1e-4, r2 * Math.sin(a)), -h - r2 * .8 * Math.cos(a))); }
  for (let i = 0; i <= 4; i++) { const a = Math.PI / 2 * i / 4; p.push(new T.Vector2(Math.max(1e-4, r1 * Math.cos(a)), r1 * .8 * Math.sin(a))); }
  return new T.LatheGeometry(p, n);
};
const torno = (pts, n = 14) => new T.LatheGeometry(pts.map(p => new T.Vector2(...p)), n);
const bola = (r, x = 1, y = 1, z = 1, n = 14) => { const s = new T.SphereGeometry(r, n, Math.round(n * .75)); s.scale(x, y, z); return s; };
const caixa = (x, y, z) => new T.BoxGeometry(x, y, z, 1, 1, 1);
export { caps, torno, bola, caixa };

function mao(pele, lado) {
  const m = g(); const palma = malha(bola(.05, .95, 1.15, .6, 10), pele); palma.position.y = -.045; m.add(palma);
  m.dedos = [];
  for (let i = 0; i < 4; i++) { const d = g((i - 1.5) * .023, -.09, 0); const f = malha(caps(.0135, .011, .05, 6), pele); d.add(f); d.rotation.x = -.35; m.add(d); m.dedos.push(d); }
  const p = g(-.042 * lado, -.035, .01); p.add(malha(caps(.015, .012, .04, 6), pele)); p.rotation.z = -.8 * lado; m.add(p); m.polegar = p;
  return m;
}

export function pessoa(o) {
  const r = g(), pele = o.pele, h = r; r.esc = o.escala ?? 1; r.scale.setScalar(r.esc);
  const quadril = g(0, .93, 0); r.add(quadril); h.quadril = quadril;
  quadril.add(malha(bola(.165, 1, .72, .78), o.calca));
  const larg = o.gordo ? 1.3 : 1;
  const tronco = g(0, .05, 0); quadril.add(tronco); h.tronco = tronco;
  const tg = torno([[.001, -.06], [.15 * larg, -.05], [.165 * larg, .06], [.17 * larg, .2], [.205, .36], [.2, .45], [.13, .52], [.06, .55], [.001, .555]]);
  tg.scale(1.08, 1, .68); tronco.add(malha(tg, o.camisa));
  const cinto = malha(torno([[.158 * larg, -.05], [.18 * larg, -.045], [.18 * larg, -.005], [.16 * larg, 0]]), o.cinto ?? '#4a2d1c'); cinto.scale.set(1.06, 1, .72); tronco.add(cinto);
  const fivela = malha(caixa(.06, .045, .02), '#d9b34a'); fivela.position.set(0, -.025, .132 * larg); tronco.add(fivela);
  if (o.botoes) { for (let i = 0; i < 3; i++) { const b = new T.Mesh(new T.CircleGeometry(.009, 10), plano('#3a2a1c')); b.position.set(0, .12 + i * .1, .121 + i * .0085); tronco.add(b); }
    for (const s of [-1, 1]) { const b = malha(caixa(.095, .1, .02), o.bolso ?? o.camisa); b.position.set(.093 * s, .3, .124); b.rotation.set(-.1, .3 * s, 0); tronco.add(b); } }
  if (o.lenco) { const l = malha(torno([[.055, .5], [.105, .495], [.1, .55], [.06, .57]]), o.lenco); l.scale.set(1, 1, .9); tronco.add(l); const p = malha(new T.ConeGeometry(.05, .12, 5), o.lenco); p.position.set(.01, .455, .105); p.rotation.x = Math.PI + .25; tronco.add(p); }
  if (o.bolsa) { const c = malha(new T.TorusGeometry(.27, .014, 6, 30), '#5b3620'); c.scale.set(.82, 1.16, .56); c.rotation.z = .55; c.position.set(.02, .22, 0); tronco.add(c); const b = malha(caixa(.2, .17, .08), '#7a4a2a'); b.position.set(-.21, -.07, .06); b.rotation.y = -.5; tronco.add(b); const a = malha(caixa(.21, .08, .09), '#5b3620'); a.position.set(-.21, -.025, .063); a.rotation.y = -.5; tronco.add(a); }
  // pernas
  for (const [n, s] of [['E', -1], ['D', 1]]) {
    const c = g(.088 * s, -.02, 0); quadril.add(c); c.add(malha(caps(.088, .068, .42), o.calca)); h['coxa' + n] = c;
    const j = g(0, -.43, 0); c.add(j); h['joelho' + n] = j;
    j.add(malha(caps(.066, .052, .38), o.bota ?? o.calca));
    if (o.bota) { const v = malha(torno([[.06, -.05], [.078, -.045], [.078, -.005], [.062, 0]]), o.bota); j.add(v); }
    const pe = g(0, -.4, 0); j.add(pe); h['pe' + n] = pe; const f = malha(bola(.075, .8, .62, 1.7, 12), o.sapato ?? o.bota ?? '#3a2418'); f.position.set(0, -.015, .055); pe.add(f);
  }
  // braços
  for (const [n, s] of [['E', -1], ['D', 1]]) {
    const c = g(.215 * s, .44, 0); tronco.add(c); h['ombro' + n] = c; c.rotation.order = 'YZX';
    c.add(malha(caps(.068, .05, .27), o.camisa));
    const j = g(0, -.28, 0); c.add(j); h['cotovelo' + n] = j; j.rotation.order = 'YZX';
    j.add(malha(caps(.046, .034, .24), o.mangaCurta ? pele : (o.manga ?? pele)));
    const v = malha(torno([[.044, -.055], [.062, -.05], [.064, .0], [.046, .01]], 10), o.camisa); j.add(v);
    const m = mao(pele, s); m.position.y = -.255; j.add(m); h['mao' + n] = m;
  }
  // cabeça
  const pesc = malha(new T.CylinderGeometry(.055, .062, .12, 10), pele); pesc.position.y = .58; tronco.add(pesc);
  const cab = g(0, .62, 0); tronco.add(cab); h.cabeca = cab; cab.scale.setScalar(o.cabecao ?? 1.22);
  const hg = new T.SphereGeometry(.15, 20, 16), P = hg.attributes.position;
  for (let i = 0; i < P.count; i++) { let x = P.getX(i), y = P.getY(i), z = P.getZ(i); const q = clamp((.02 - y) / .17); x *= lerp(.86, .62, q * q); y *= y < 0 ? 1.28 : 1.12; z *= lerp(.93, .8, q); if (z > .1) z = .1 + (z - .1) * .5; P.setXYZ(i, x, y, z); }
  hg.computeVertexNormals(); const cr = malha(hg, pele); cr.position.y = .13; cab.add(cr);
  for (const s of [-1, 1]) { const o2 = malha(bola(.032, .5, 1.15, .8, 10), pele); o2.position.set(.13 * s, .125, -.005); cab.add(o2); }
  const nz = malha(new T.ConeGeometry(.026 * (o.nariz ?? 1), .085 * (o.nariz ?? 1), 5), pele); nz.position.set(0, .115, .131); nz.rotation.x = -.22; nz.scale.z = 1.3; cab.add(nz);
  // rosto
  const rosto = g(0, .13, .1165); cab.add(rosto); h.olhos = []; h.sobr = [];
  for (const s of [-1, 1]) {
    const e = g(.0465 * s, .03, 0); e.rotation.y = .3 * s; rosto.add(e);
    const fundo = new T.Mesh(new T.CircleGeometry(.0285, 20), plano('#141012')); fundo.scale.set(1.08, .92, 1); fundo.position.z = .0085; e.add(fundo);
    const br = new T.Mesh(new T.CircleGeometry(.0245, 20), plano('#fbf6ea')); br.scale.set(1.08, .9, 1); br.position.z = .0095; e.add(br);
    const pu = new T.Mesh(new T.CircleGeometry(.0125, 16), plano('#141012')); pu.position.z = .0105; e.add(pu);
    const palp = new T.Mesh(new T.CircleGeometry(.0275, 20, 0, Math.PI), plano(new T.Color(pele).multiplyScalar(.82))); palp.scale.set(1.08, .95, 1); palp.position.z = .0112; e.add(palp);
    const ln = new T.Mesh(new T.PlaneGeometry(.062, .0055), plano('#141012')); ln.position.z = .0118; e.add(ln);
    h.olhos.push({ e, br, fundo, pu, palp, ln, s });
    const sb = malha(caixa(.062, .0145, .014), o.sobrancelha ?? o.cabelo, { semSombra: true }); sb.position.set(.049 * s, .078, .0085); sb.rotation.y = .3 * s; rosto.add(sb); h.sobr.push({ sb, s });
  }
  const boca = g(0, -.0815, .0095); rosto.add(boca); h.boca = boca;
  const bf = new T.Mesh(new T.CircleGeometry(.028, 20), plano('#170b0d')); boca.add(bf); const bl = new T.Mesh(new T.CircleGeometry(.0165, 14), plano('#c64a4a')); bl.position.set(0, -.012, .001); boca.add(bl);
  const bd = new T.Mesh(new T.PlaneGeometry(.036, .009), plano('#fbf6ea')); bd.position.set(0, .0145, .001); boca.add(bd);
  const sor = new T.Mesh(new T.TorusGeometry(.036, .0035, 6, 16, Math.PI), plano('#170b0d')); sor.position.z = .001; boca.add(sor); h.bocaP = { bf, bl, bd, sor };
  if (o.barba) { const b = new T.SphereGeometry(.128, 16, 12, 0, Math.PI, Math.PI * .48, Math.PI * .5); b.scale(.9, 1.42, 1.02); const m = malha(b, o.barba, { dupla: true }); m.position.set(0, .075, .008); cab.add(m); boca.position.z += .024; boca.position.y += .002; }
  if (o.bigode) for (const s of [-1, 1]) { const m = malha(caps(.0205, .006, .062, 8), o.bigode); m.position.set(.004 * s, .083, .146); m.rotation.z = 1.12 * s; m.rotation.x = .1; cab.add(m); }
  if (o.cabelo && !o.careca) { const c = new T.SphereGeometry(.158, 18, 12, 0, Math.PI * 2, 0, Math.PI * .5); c.scale(.92, 1.06, 1); const m = malha(c, o.cabelo, { dupla: true }); m.position.set(0, .165, -.018); m.rotation.x = -.3; cab.add(m);
    if (o.topete) for (let i = 0; i < 5; i++) { const t = malha(new T.ConeGeometry(.035, .11, 6), o.cabelo); t.position.set((i - 2) * .042, .3 - Math.abs(i - 2) * .013, .085); t.rotation.set(1.05, 0, -(i - 2) * .22 + .15); cab.add(t); } }
  if (o.chapeu) { const c = g(0, .215, -.006); cab.add(c); h.chapeu = c; c.rotation.x = -.05; chapeu(c, o.chapeu); }
  if (o.oculos) for (const s of [-1, 1]) { const a = new T.Mesh(new T.TorusGeometry(.036, .005, 6, 20), plano('#1b1416')); a.position.set(.047 * s, .16, .136); a.rotation.y = .25 * s; cab.add(a); }
  h.cara = (e = {}) => { // expressão
    const { abre = 1, ox = 0, oy = 0, raiva = 0, sobe = 0, boca: b = 0, sorriso = 0, largo = 1 } = e;
    for (const q of h.olhos) { q.pu.position.x = ox * .011; q.pu.position.y = oy * .009; const y = lerp(-.024, .0245, clamp(abre, 0, 1.1)); q.palp.position.y = y; q.palp.scale.y = .95; q.ln.position.y = y; const f = abre < .12; q.br.visible = q.pu.visible = !f; q.fundo.visible = !f; q.palp.visible = !f && abre < .97; q.ln.scale.x = f ? 1 : lerp(1, .55, clamp((abre - .6) * 2.2)); }
    for (const q of h.sobr) { q.sb.position.y = .072 + sobe * .02 - raiva * .008; q.sb.rotation.z = q.s * raiva * .38 - q.s * Math.max(0, sobe) * .12; }
    const p = h.bocaP, ab = b > .08; p.bf.visible = p.bl.visible = p.bd.visible = ab; p.bf.scale.set(largo, .25 + b, 1); p.bl.scale.set(largo, .2 + b * .8, 1); p.bl.position.y = -.013 * (.25 + b); p.bd.position.y = .019 * (.25 + b); p.bd.visible = ab && b > .35;
    p.sor.visible = !ab; const k = sorriso >= 0 ? 1 : -1; p.sor.scale.set(1, k * -(.12 + Math.abs(sorriso) * .55), 1); p.sor.position.y = .0;
  };
  cab.traverse(o => { if (o.isMesh) o.castShadow = false; }); cr.castShadow = true;
  h.cara();
  h.andar = (f, a = 1) => { const s = Math.sin(f), c = Math.cos(f);
    h.coxaE.rotation.x = -s * .62 * a; h.coxaD.rotation.x = s * .62 * a; h.joelhoE.rotation.x = Math.max(0, c) * .95 * a + .06; h.joelhoD.rotation.x = Math.max(0, -c) * .95 * a + .06;
    h.ombroE.rotation.x = s * .6 * a; h.ombroD.rotation.x = -s * .6 * a; h.cotoveloE.rotation.x = -.55 * a - .1; h.cotoveloD.rotation.x = -.55 * a - .1; h.ombroE.rotation.z = -.1; h.ombroD.rotation.z = .1;
    quadril.position.y = .93 + Math.abs(c) * .035 * a - .03 * a; tronco.rotation.y = s * .1 * a; tronco.rotation.x = .06 * a; cab.rotation.z = s * .035 * a; };
  // leva a mão a um ponto do mundo (cotovelo aponta para "polo")
  h.alcance = (n, alvo, polo = [0, -1, .1]) => {
    const o = h['ombro' + n], j = h['cotovelo' + n]; tronco.updateWorldMatrix(true, false);
    const l = tronco.worldToLocal(new T.Vector3(...alvo)).sub(o.position), a = .28, b = .31, d = clamp(l.length(), .08, a + b - .004); const dir = l.clone().normalize();
    const po = new T.Vector3(...polo); po.sub(dir.clone().multiplyScalar(po.dot(dir))).normalize();
    const ca = (a * a + d * d - b * b) / (2 * a * d), sa = Math.sqrt(1 - ca * ca); const cot = dir.clone().multiplyScalar(ca * a).add(po.clone().multiplyScalar(sa * a));
    const baixo = new T.Vector3(0, -1, 0); const q1 = new T.Quaternion().setFromUnitVectors(baixo, cot.clone().normalize()); o.quaternion.copy(q1);
    const ante = dir.multiplyScalar(d).sub(cot).normalize().applyQuaternion(q1.clone().invert()); j.quaternion.setFromUnitVectors(baixo, ante);
  };
  h.punho = (n, k) => { for (const d of h['mao' + n].dedos) d.rotation.x = -k * 2; };
  return r;
}
export function chapeu(c, cor) {
  const aba = malha(torno([[.12, .0], [.235, .012], [.252, .022], [.24, .03], [.12, .018]], 24), cor); aba.scale.set(1.02, 1, 1.12); c.add(aba);
  const P = torno([[.135, .0], [.136, .05], [.122, .125], [.085, .152], [.03, .138], [.001, .13]], 18); P.scale(.98, 1, 1.08); c.add(malha(P, cor));
  const f = malha(torno([[.136, .012], [.144, .013], [.142, .042], [.134, .043]], 18), '#3b2415'); f.scale.set(.98, 1, 1.08); c.add(f);
  c.traverse(o => { if (o.isMesh) o.castShadow = false; });
}

export function mula() {
  const m = g(), c = '#8d6b4c', e = '#5a4130'; const corpo = g(0, 1, 0); m.add(corpo); m.corpo = corpo;
  corpo.add(malha(bola(.3, .85, .9, 1.75, 14), c));
  for (const s of [-1, 1]) { const b = malha(caixa(.24, .36, .5), s > 0 ? '#b5533a' : '#4f7d6d'); b.position.set(.33 * s, .03, .02); b.rotation.z = -.12 * s; corpo.add(b); const t = malha(caixa(.26, .06, .52), '#e4c27a'); t.position.set(.335 * s, .11, .02); t.rotation.z = -.12 * s; corpo.add(t); }
  const rolo = malha(new T.CylinderGeometry(.1, .1, .62, 12), '#d8c394'); rolo.rotation.z = Math.PI / 2; rolo.position.set(0, .33, .02); corpo.add(rolo);
  const pe = g(0, .12, .42); corpo.add(pe); pe.rotation.x = .75; const pc = malha(new T.CylinderGeometry(.1, .15, .5, 10), c); pc.position.y = .2; pe.add(pc);
  const cab = g(0, .47, 0); pe.add(cab); cab.rotation.x = 1.15; m.cabeca = cab; const cg = malha(caps(.115, .08, .3, 10), c); cg.rotation.x = 0; cg.position.y = .02; cg.rotation.x = Math.PI; cab.add(cg);
  const fo = malha(bola(.092, 1, .8, 1, 10), '#d8c3a5'); fo.position.y = .36; cab.add(fo);
  for (const s of [-1, 1]) { const o = malha(new T.ConeGeometry(.04, .26, 7), c); o.position.set(.075 * s, -.06, -.12); o.rotation.set(-1.75, 0, -.25 * s); cab.add(o); const y = new T.Mesh(new T.CircleGeometry(.02, 12), plano('#141012')); y.position.set(.104 * s, .12, -.03); y.rotation.y = Math.PI / 2 * s; cab.add(y); }
  m.pernas = []; for (const z of [-.36, .36]) for (const s of [-1, 1]) { const p = g(.15 * s, -.1, z); corpo.add(p); p.add(malha(caps(.08, .045, .8, 8), c)); const cs = malha(new T.CylinderGeometry(.052, .06, .09, 8), e); cs.position.y = -.84; p.add(cs); m.pernas.push(p); }
  const r = g(0, .1, -.52); corpo.add(r); r.add(malha(caps(.03, .045, .42, 7), e)); r.rotation.x = .25; m.rabo = r;
  m.andar = f => { m.pernas.forEach((p, i) => p.rotation.x = Math.sin(f + (i === 0 || i === 3 ? 0 : Math.PI)) * .42); corpo.position.y = 1 + Math.abs(Math.cos(f)) * .03; r.rotation.z = Math.sin(f * .7) * .4; cab.rotation.x = 1.15 + Math.sin(f) * .06; };
  return m;
}

// folha grande com nervura central
function folhaGeo(c, l, curva, seg = 7) {
  const v = [], ix = []; for (let i = 0; i <= seg; i++) { const t = i / seg, w = l * Math.sin(Math.PI * Math.min(1, t * .92 + .06)) ** .75, y = c * (t * .9 - curva * t * t), z = c * t * (.55 + curva * .4); v.push(-w, y + w * .28, z, 0, y, z, w, y + w * .28, z); }
  for (let i = 0; i < seg; i++) { const a = i * 3; for (const k of [0, 1]) ix.push(a + k, a + k + 1, a + k + 3, a + k + 1, a + k + 4, a + k + 3); }
  const q = new T.BufferGeometry(); q.setAttribute('position', new T.Float32BufferAttribute(v, 3)); q.setIndex(ix); q.computeVertexNormals(); return q;
}
const FG = [folhaGeo(1.1, .16, .9), folhaGeo(1.5, .1, 1.15), folhaGeo(.8, .22, .7)];
export function planta(r, cores, tipo = 0, n = 9) { const p = g(); for (let i = 0; i < n; i++) { const m = malha(FG[tipo], cores[Math.floor(r() * cores.length)], { dupla: true }); m.rotation.y = i / n * Math.PI * 2 + r() * .5; m.scale.setScalar(.75 + r() * .5); p.add(m); } return p; }

const troncoGeo = [0, 1].map(k => { const c = new T.CylinderGeometry(.22, .36, 9, 9, 8), P = c.attributes.position, r = rng(9 + k * 31); for (let i = 0; i < P.count; i++) { const y = P.getY(i), b = clamp((-3.6 - y) / .9); const a = Math.atan2(P.getZ(i), P.getX(i)); const f = 1 + b * (1.1 + .9 * Math.cos(a * 4 + k)); P.setX(i, P.getX(i) * f + Math.sin(y * .5 + k * 2) * .12); P.setZ(i, P.getZ(i) * f); } c.translate(0, 4.5, 0); c.computeVertexNormals(); return c; });
const copaGeo = (() => { const s = new T.IcosahedronGeometry(1, 2), P = s.attributes.position, r = rng(5); const M = new Map(); for (let i = 0; i < P.count; i++) { const k = [P.getX(i), P.getY(i), P.getZ(i)].map(q => q.toFixed(3)).join(); if (!M.has(k)) M.set(k, .84 + r() * .32); const f = M.get(k); P.setXYZ(i, P.getX(i) * f, P.getY(i) * f * .75, P.getZ(i) * f); } s.computeVertexNormals(); return s; })();

export function selva(cena, semente, c, op = {}) { // corredor de mata em volta da trilha
  const r = rng(semente), G = g(); cena.add(G);
  const chao = malha(new T.PlaneGeometry(90, 90, 40, 40), c.chao, { semTraco: true }); chao.rotation.x = -Math.PI / 2; const P = chao.geometry.attributes.position; for (let i = 0; i < P.count; i++) { const d = Math.abs(P.getX(i)); if (d > 2.4) P.setZ(i, r() * .25); } chao.geometry.computeVertexNormals(); G.add(chao);
  const tr = new T.Mesh(new T.PlaneGeometry(op.trilha ?? 2.3, 90, 1, 60), mat(c.trilha)); const Q = tr.geometry.attributes.position; for (let i = 0; i < Q.count; i++) Q.setX(i, Q.getX(i) * (.85 + r() * .35)); tr.rotation.x = -Math.PI / 2; tr.position.y = .012; tr.receiveShadow = true; G.add(tr);
  const z0 = op.z0 ?? -26, z1 = op.z1 ?? 8, vao = op.vao ?? 1.9;
  for (let z = z0; z < z1; z += 1.5) for (const s of [-1, 1]) {
    const x = s * (vao + .8 + r() * 1.1), a = malha(troncoGeo[r() * 2 | 0], c.troncos[r() * c.troncos.length | 0]); a.position.set(x + s * r() * 1.3, 0, z + r()); a.rotation.y = r() * 6; a.scale.set(.7 + r() * .7, 1, .7 + r() * .7); G.add(a);
    const b = malha(troncoGeo[r() * 2 | 0], c.troncos[r() * c.troncos.length | 0]); b.position.set(s * (vao + 3.5 + r() * 3.5), 0, z + r()); b.scale.set(1.1, 1, 1.1); G.add(b);
    if (r() > .25) { const p = planta(r, c.folhas, r() * 3 | 0, 8); p.position.set(s * (vao - .1 + r() * .9), 0, z + r() * 1.4); p.scale.setScalar(.65 + r() * .55); G.add(p); }
    const m = malha(copaGeo, c.folhas[r() * c.folhas.length | 0]); m.position.set(s * (vao + 1.6 + r() * 3), .35 + r() * .7, z + r()); m.scale.setScalar(.7 + r() * .7); G.add(m);
    const k = malha(copaGeo, c.folhas[r() * c.folhas.length | 0]); k.position.set(s * (1.6 + r() * 4), 5.6 + r() * 2.2, z + r()); k.scale.setScalar(1.6 + r() * 1.1); G.add(k);
    if (r() > .55) { const h = 1.6 + r() * 2, l = malha(new T.TorusGeometry(h, .028, 5, 18, Math.PI), '#41552c'); l.position.set(s * (vao + .2 + r()), 5.4, z); l.rotation.set(Math.PI, r() * 3, 0); G.add(l); }
    if (r() > .72) { const f = g(s * (vao + r() * .7), .75 + r() * .5, z + r()); for (let i = 0; i < 5; i++) { const q = malha(bola(.075, 1, .5, 1.5, 8), c.flor); q.rotation.y = i * 1.256; q.position.set(Math.sin(i * 1.256) * .1, 0, Math.cos(i * 1.256) * .1); f.add(q); } const mi = malha(bola(.05, 1, 1, 1, 8), '#ffd34d'); f.add(mi); G.add(f); }
  }
  G.traverse(o => { if (o.isMesh) o.castShadow = false; });
  return G;
}
