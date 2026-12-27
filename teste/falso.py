"""Serviço de mentira que imita a resposta do Gemini com a voz faber, para testar o corte sem gastar a cota."""
import base64, http.server, io, json, re, numpy as np, soundfile as sf
from piper_tts import PiperVoice, SynthesisConfig
from scipy.signal import resample_poly
p = PiperVoice.load("modelos/vits-piper-pt_BR-faber-medium/pt_BR-faber-medium.onnx"); rng = np.random.default_rng(3)
class H(http.server.BaseHTTPRequestHandler):
    def do_POST(s):
        d = json.loads(s.rfile.read(int(s.headers["Content-Length"]))); t = d["input"][0]["content"][0]["text"]; sons, marca, n = [np.zeros(4000, "float32")], [], 4000
        for f in re.split(r"(?<=[.!?])\s+", t):
            x = np.concatenate([c.audio_float_array for c in p.synthesize(f, SynthesisConfig(length_scale=1.05))]); z = np.where(np.abs(x) > .01)[0]; x = x[z[0]:z[-1]]; g = int(rng.uniform(.12, .7) * 22050)
            marca.append([n / 22050, (n + len(x)) / 22050, f]); sons += [x, np.zeros(g, "float32")]; n += len(x) + g
        json.dump(marca, open("/tmp/verdade.json", "w")); b = io.BytesIO(); sf.write(b, resample_poly(np.concatenate(sons), 160, 147), 24000, format="WAV")
        r = json.dumps({"steps": [{"type": "model_output", "content": [{"type": "audio", "data": base64.b64encode(b.getvalue()).decode()}]}]}).encode()
        s.send_response(200); s.send_header("Content-Length", str(len(r))); s.end_headers(); s.wfile.write(r)
http.server.HTTPServer(("127.0.0.1", 8123), H).serve_forever()
