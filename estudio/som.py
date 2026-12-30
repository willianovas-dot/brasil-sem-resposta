"""Monta música, efeitos e voz de um episódio feito com roteiro.json. Tudo é sintetizado aqui: nenhum som de terceiros.
Uso: python estudio/som.py episodios/NOME   (cria mix.wav)"""
import json, re, sys, unicodedata
from pathlib import Path
import numpy as np, soundfile as sf
from numpy import pi
SR = 48000; ep = Path(sys.argv[1]); R = json.loads((ep/'roteiro.json').read_text('utf-8')); T = json.loads((ep/'tempos.json').read_text('utf-8'))
D = T[-1]['fim']; N = int(D*SR); m = np.zeros(N); e = np.zeros(N); r = np.random.default_rng(4)
norma = lambda s: re.sub(r'[^a-z0-9 ]', '', unicodedata.normalize('NFD', s.lower())).strip()
def quando(em, f, base): return [a for a, _, p in f['pal'] if norma(p) == norma(em.split('#')[0])][int((em.split('#')+[1])[1])-1] if isinstance(em, str) else base+(em or 0)
def poe(b, t, s, v=1.):
    i = max(0, int(t*SR)); s = s[:max(0, N-i)]; b[i:i+len(s)] += s*v
t_ = lambda d: np.arange(int(d*SR))/SR
nota = lambda n: 440*2**((n-69)/12)
def pizz(n, d=.5): t = t_(d); f = nota(n); return sum(np.sin(2*pi*f*k*t)*np.exp(-t*(7+4*k))/k for k in (1, 2, 3, 4))*(1-np.exp(-t*900))
def marimba(n): t = t_(.45); f = nota(n); return (np.sin(2*pi*f*t)*np.exp(-t*9)+.35*np.sin(2*pi*f*3.93*t)*np.exp(-t*24))*(1-np.exp(-t*700))
def shaker(): t = t_(.06); return np.diff(r.normal(size=len(t)), prepend=0)*np.exp(-t*60)
def bumbo(): t = t_(.25); return np.sin(2*pi*(52*t+22*(1-np.exp(-t*30))/3))*np.exp(-t*14)
def plop(f=520): t = t_(.11); return np.sin(2*pi*(f*t+f*3.2*t*t))*np.exp(-t*30)*(1-np.exp(-t*1500))
def vento(d=.2): t = t_(d); return np.convolve(r.normal(size=len(t)), np.ones(14)/14, 'same')*np.sin(pi*t/d)**2
def batida(): t = t_(.25); return .5*r.normal(size=len(t))*np.exp(-t*40)+np.sin(2*pi*150*t)*np.exp(-t*22)
def toc(): t = t_(.09); return np.sin(2*pi*760*t)*np.exp(-t*70)+.4*np.sin(2*pi*1480*t)*np.exp(-t*110)
def porta(): t = t_(.8); return np.sin(2*pi*68*t)*np.exp(-t*9)+.35*sum(np.sin(2*pi*f*t)*np.exp(-t*7) for f in (311, 487, 733))/3+.4*r.normal(size=len(t))*np.exp(-t*60)
def boing(): t = t_(.55); return np.sin(2*pi*(210*t+16*np.sin(2*pi*11*t)*np.exp(-t*4)))*np.exp(-t*5.5)
def passos():
    s = np.zeros(int(1.6*SR)); t = t_(.05)
    for i in range(12): a = int(i*.125*SR); s[a:a+len(t)] += np.sin(2*pi*(230+50*(i % 2))*t)*np.exp(-t*80)
    return s
def jingle():  # assinatura do canal: sobe e termina numa nota sem resolver, como uma pergunta
    s = np.zeros(int(3.8*SR))
    def b(t, x, v): i = int(t*SR); x = x[:len(s)-i]; s[i:i+len(x)] += x*v
    for i, n in enumerate((57, 60, 64, 69)): b(.08+i*.22, pizz(n, .5), .55)
    b(.95, np.sin(2*pi*(900*t_(.3)-1100*t_(.3)**2))*np.exp(-t_(.3)*2), .16); b(1.25, boing(), .5); b(1.25, batida(), .6)
    for i, n in enumerate((69, 67, 72)): b(1.55+i*.26, marimba(n)+marimba(n-12)*.7, .75); b(1.55+i*.26, bumbo(), .95); b(1.55+i*.26, batida(), .35)
    b(2.45, marimba(74), .5); b(2.68, marimba(75), .65)
    t = t_(1.3); b(2.45, sum(np.sin(2*pi*nota(n)*t) for n in (45, 57, 60, 66))*np.exp(-t*2.2)*(1-np.exp(-t*30)), .16)
    return s
def chuva():
    t = t_(4.0); x = np.convolve(r.normal(size=len(t)), np.ones(5)/5, 'same'); return x/np.abs(x).max()*np.minimum(1, t*4)*np.minimum(1, (4-t)*2)
def disco():
    t = t_(1.5); return np.sin(2*pi*(620*t+13*np.sin(2*pi*6*t)))*np.sin(pi*t/1.5)*.6
def torcida():
    t = t_(1.9); x = r.normal(size=len(t)); F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); F *= np.exp(-((f-650)/380)**2)+.5*np.exp(-((f-1500)/400)**2); x = np.fft.irfft(F, len(x)); return x/np.abs(x).max()*np.minimum(1, t*6)*np.exp(-np.maximum(0, t-.7)*2.4)*(1+.2*np.sin(2*pi*7*t))
SONS = {'chuva': (chuva, .16), 'disco': (disco, .22), 'jingle': (jingle, .55), 'porta': (porta, .55), 'toc': (toc, .4), 'boing': (boing, .42), 'passos': (passos, .2), 'torcida': (torcida, .42), 'batida': (batida, .4)}
b = 60/126; ac = [(45, [57, 60, 64]), (50, [57, 62, 65]), (52, [56, 59, 64]), (45, [57, 60, 64]), (41, [57, 60, 65]), (50, [57, 62, 65]), (52, [56, 59, 62]), (45, [57, 60, 64])]
mel = [[69, None, 72, 71, 69, None, 64, None, 65, None, 69, 68, 64, None, None, None], [72, None, 74, 72, 71, None, 69, None, 68, None, 71, None, 69, None, None, None], [None]*16, [69, 71, 72, None, 69, None, 65, None, 64, None, 68, 71, 69, None, None, None]]
clima = lambda t: next((f.get('musica', 'normal') for f, x in zip(R['falas'], T) if t < x['fim']), 'normal')
def grave(): t = t_(1.0); return (np.sin(2*pi*55*t)+.5*np.sin(2*pi*58.3*t))*np.sin(pi*t)**2
fim = T[-1]['pal'][0][0] if T[-1]['pal'] else (0 if T[-1]['id'] in ('vinheta', 'capa') else D-1.4); k = 0
while k*b/2 < fim-.05:
    t = k*b/2; c = ac[(k//8) % 8]; calmo = (k//64) % 4 == 2; cl = clima(t+.05)
    if cl != 'normal':
        if cl == 'suspense':
            if k % 4 == 0: poe(m, t, grave(), .2)
            if k % 8 in (0, 1): poe(m, t, bumbo(), .6 if k % 8 == 0 else .35)
            if k % 8 == 4: poe(m, t, pizz(57 if k % 16 == 4 else 56, .4), .3)
        k += 1; continue
    if k % 4 == 0: poe(m, t, pizz(c[0], .6), .5); (calmo or poe(m, t, bumbo(), .45))
    if k % 4 == 2: poe(m, t, pizz(c[0]+7), .35); [poe(m, t, pizz(n, .3), .13) for n in c[1]]
    n = mel[(k//16) % 4][k % 16]
    if n and not calmo: poe(m, t, marimba(n), .28)
    if not calmo: poe(m, t, shaker(), .05 if k % 2 else .025)
    k += 1
t = t_(D-fim); poe(m, fim, sum(np.sin(2*pi*nota(n)*t) for n in (45, 52, 57, 60))*np.exp(-t*1.1)*(1-np.exp(-t*5)), .14)
for f, x in zip(R['falas'], T):
    for j, p in enumerate(f['planos']):
        ini = quando(p['em'], x, 0)-.06 if j else x['ini']
        if ini > .1: poe(e, ini-.1, vento(), .2)  # o corte é discreto: num longo são mais de 200
        for i, o in enumerate(p.get('textos', [])):
            q = quando(o.get('em', .08), x, ini); poe(e, q, *( (batida(), .4) if o['tipo'] == 'estouro' else (plop(), 0) if o['tipo'] == 'vinheta' else (plop(420+70*(i % 4)), .28)))
        for o in p.get('sons', []): g, v = SONS[o['som']]; poe(e, quando(o['em'], x, ini), g(), v)
v, s = sf.read(ep/'voz.wav'); v = np.interp(np.arange(N)/SR, np.arange(len(v))/s, v); v *= .82/max(np.abs(v).max(), 1e-9)
env = np.convolve(np.abs(v), np.ones(4800)/4800, 'same') if N < 5e6 else np.interp(np.arange(N), np.arange(0, N, 480), np.convolve(np.abs(v)[::480], np.ones(10)/10, 'same'))
fala = np.clip(env/.08, 0, 1); x = v+m/max(np.abs(m).max(), 1e-9)*.17*(1-.5*fala)+e*.7*(1-.4*fala)  # quando tem voz, a música e os efeitos abaixam
def volume(x):  # volume percebido (LUFS), do jeito que o YouTube mede
    n = int(.4*SR); f = np.fft.rfftfreq(n, 1/SR); w = (f/(f+45))**2*(1+1.5*f**2/(f**2+1500**2)); q = []
    for i in range(0, len(x)-n, n): X = np.abs(np.fft.rfft(x[i:i+n]))**2*w; q.append(2*2*X.sum()/n**2)
    q = np.array(q or [1e-9]); db = -.691+10*np.log10(q+1e-12); q = q[db > -70]; lim = -.691+10*np.log10(q.mean()+1e-12)-10; return -.691+10*np.log10(q[-.691+10*np.log10(q+1e-12) > lim].mean()+1e-12)
def segura(x, teto=.84):  # nenhum pico estoura: abaixa só o instante do pico, sem distorcer
    B = 240; k = -(-len(x)//B); p = np.array([np.abs(x[i*B:(i+1)*B]).max() for i in range(k)]); a = np.minimum(1, teto/np.maximum(p, 1e-9)); a = np.pad(a, 8, mode='edge')
    a = np.lib.stride_tricks.sliding_window_view(a, 9).min(1); a = np.lib.stride_tricks.sliding_window_view(a, 9).mean(1)[:k]; return np.clip(x*np.interp(np.arange(len(x)), np.arange(k)*B+B/2, a), -teto, teto)
for _ in range(3): x = segura(x*10**((-15-volume(x))/20))  # todo vídeo sai com o mesmo volume
print(f'volume: {volume(x):.1f} LUFS')
sf.write(ep/'mix.wav', np.stack([x, x], 1), SR); print(f'Som pronto: {D:.1f} s')
