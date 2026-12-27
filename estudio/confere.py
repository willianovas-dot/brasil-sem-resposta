"""Baixa a prévia que está no app e confere duração e voz. Uso: python estudio/confere.py EP..."""
import sys,json,subprocess,re,unicodedata,difflib,numpy as np,sherpa_onnx as so
o="modelos/sherpa-onnx-whisper-small/small-"
r=so.OfflineRecognizer.from_whisper(encoder=o+"encoder.int8.onnx",decoder=o+"decoder.int8.onnx",tokens=o+"tokens.txt",language="pt",num_threads=2)
L=lambda q:re.sub(r'[^a-z0-9 ]','',unicodedata.normalize('NFD',q.lower()))
P={x['ep']:x for x in json.load(open('docs/prontos.json'))}
for ep in sys.argv[1:]:
    f=f'/tmp/confere-{ep}.mp4';subprocess.run(['curl','-fsSL','-o',f,P[ep]['previa']],check=True)
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'float32')
    t='';n=16000*24
    for i in range(0,len(x),n):
        s=r.create_stream();s.accept_waveform(16000,x[i:i+n]);r.decode_stream(s);t+=' '+s.result.text
    c=' '.join(q['texto'] for q in json.load(open(f'episodios/{ep}/roteiro.json'))['falas'])
    a,b=L(c).split(),L(t).split();m=difflib.SequenceMatcher(None,a,b,autojunk=False)
    print(ep,f'{len(x)/16000:.0f}s',round(m.ratio(),2),[(' '.join(a[i:j]),' '.join(b[k:l])) for g,i,j,k,l in m.get_opcodes() if g!='equal'][:14])
