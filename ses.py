import difflib, json, re, sys, numpy as np, soundfile, torch, librosa, os
from voxcpm import VoxCPM
import stable_whisper
T = "A 62-year-old American craftsman, warm deep gravelly voice, friendly neighborhood storyteller, relaxed natural conversational speech, dry humor, clear and expressive"
O = "Come here, let me show you something. Most people walk right past this every single day, and they never notice it. Forty bucks and one afternoon, that's all it takes!"
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False); hz = m.tts_model.sample_rate
w8 = stable_whisper.load_faster_whisper("small.en", device="cpu", compute_type="int8")
S = lambda t: re.sub(r"[^a-z]", "", t.lower())
def k16(w): return librosa.resample(w, orig_sr=hz, target_sr=16000)
def perde(w):
    f,_,_ = librosa.pyin(k16(w), fmin=60, fmax=350, sr=16000); f = f[~np.isnan(f)]
    return (float(np.median(f)), float(np.std(12*np.log2(f/np.median(f))))) if len(f) else (1.,0.)
def puan(t, w):
    d = w8.transcribe(k16(w), language="en", verbose=None).text
    return difflib.SequenceMatcher(None, S(t), S(d), autojunk=False).ratio(), d
def uret(s, **k):
    torch.manual_seed(s); w = np.asarray(m.generate(cfg_value=2.0, inference_timesteps=16, **k), np.float32)
    return librosa.effects.trim(w, top_db=38)[0]
os.makedirs("cikti", exist_ok=True)
if sys.argv[1] == "ornek":
    en = None
    for t in range(11, 16):
        w = uret(t, text=f"({T}){O}"); (p,c),(q,d) = perde(w), puan(O, w)
        print(f"ORNEK {t}: {p:.0f}Hz canli {c:.1f} puan {q:.2f} {len(w)/hz:.1f}s", flush=True)
        a = (70 < p < 140 and q > .85, min(c, 5))
        if en is None or a > en[0]: en = (a, w)
    soundfile.write("cikti/ornek.wav", en[1], hz)
else:
    r, h = soundfile.read("ornek/ornek.wav", dtype="float32"); hedef = perde(r)[0]
    L = json.load(open("sahneler.json"))["satirlar"]
    for i in map(int, sys.argv[1].split(",")):
        duygu, t = L[i]; iyi = None
        for s in (7, 8, 9, 10):
            w = uret(s, text=f"({duygu}){t}", reference_wav_path="ornek/ornek.wav"); (p,c),(q,d) = perde(w), puan(t, w)
            print(f"SATIR {i} {s}: {q:.2f} {p:.0f}Hz canli {c:.1f} {len(w)/hz:.1f}s | {d}", flush=True)
            a = (abs(np.log2(p/hedef)) < .35, q if q < .95 else 1, min(c, 5))
            if iyi is None or a > iyi[0]: iyi = (a, w)
            if s >= 8 and iyi[0][0] and iyi[0][1] == 1: break
        soundfile.write(f"cikti/s{i}.wav", iyi[1], hz)
        al = w8.align(k16(iyi[1]), t, language="en", verbose=None)
        json.dump([[x.word.strip(), float(x.start), float(x.end)] for x in al.all_words()], open(f"cikti/s{i}.json", "w"))
