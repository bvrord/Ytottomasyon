"""Senaryoyu sahne sahne ayri duyguyla okur (tek anlatici). Kullanim: duygu_ses.py <madde> <aday>. Yayin yapmaz."""
import difflib, json, sys, numpy as np, soundfile, torch, librosa
from voxcpm import VoxCPM
import stable_whisper
import ses, shorts
ADAY = {
    "A": "A 22-year-old Turkish guy, bright playful voice, amazed and laughing a little, chatting with his best friend, spontaneous casual speech, big pitch swings",
    "B": "A 28-year-old Turkish man, slightly husky charming voice, mischievous storyteller, spontaneous casual speech, teasing, lots of emotion and rhythm changes",
    "C": "A 25-year-old Turkish man, crisp confident voice, thrilled true crime podcaster, spontaneous conversational speech, whispers then bursts with excitement",
}
ORNEK = "Oğlum bak, buna inanamayacaksın! Adam gerçekten yaptı. Hem de herkesin gözü önünde! Sonra ne oldu biliyor musun? Hiç kimse, ama hiç kimse fark etmedi."
DUYGU = ["shocked and excited, fast, can't believe it", "lowering the voice, setting up a story, a little sad", "teasing, playful, then sudden warning",
         "getting more and more excited, bursting with amazement at the end", "suspicious, tense, whispery", "revealing a secret, impressed, with a smile",
         "satisfied, then mysterious", "slow and quiet, sad, stunned at the end"]
madde, ad = sys.argv[1:3]
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False); hz = m.tts_model.sample_rate
w8 = stable_whisper.load_faster_whisper("medium", device="cpu", compute_type="int8")
def perde(w):
    f, _, _ = librosa.pyin(librosa.resample(w, orig_sr=hz, target_sr=16000), fmin=60, fmax=450, sr=16000)
    f = f[~np.isnan(f)]
    return (float(np.median(f)), float(np.std(12 * np.log2(f / np.median(f))))) if len(f) else (1.0, 0.0)
def puan(metin, w):
    return difflib.SequenceMatcher(None, ses.duz(metin), ses.duz(ses.sayilari_ac(ses.dinle(w8, w, hz))), autojunk=False).ratio()
def uret(tohum, **k):
    torch.manual_seed(tohum)
    return ses.kirp(np.asarray(m.generate(cfg_value=2.0, inference_timesteps=16, **k), np.float32), hz)
en = None
for t in range(21, 29):
    w = uret(t, text=f"({ADAY[ad]}){ORNEK}"); (p, c), s = perde(w), puan(ORNEK, w)
    print(f"ORNEK {ad} {t}: {p:.0f} Hz canlilik {c:.1f} puan {s:.2f} {len(w)/hz:.1f} sn", flush=True)
    a = (85 < p < 175 and s > .9, c if c < 6 else 0)
    if en is None or a > en[0]: en = (a, w, p)
soundfile.write("ornek.wav", en[1], hz); hedef = en[2]
s = next(h for h in json.load(open("hazir.json")) if h["madde"] == madde)
ok = {shorts.sade(k): v for k, v in (s.get("okunuslar") or {}).items()}
par, bas, t0 = [], [], 0.0
for i, x in enumerate(s["sahneler"]):
    soy = [ses.soylenis(k, ok) for k in x["metin"].split()]; metin = " ".join(soy); iyi = None
    for t in (7, 8, 9, 10):
        w = uret(t, text=f"({DUYGU[i % len(DUYGU)]}){metin}", reference_wav_path="ornek.wav")
        (p, c), q = perde(w), puan(metin, w); ayni = abs(np.log2(p / hedef)) < .45
        print(f"OKUMA {ad} {i} tohum {t}: puan {q:.2f} {p:.0f} Hz canlilik {c:.1f} {len(w)/hz:.1f} sn", flush=True)
        a = (ayni and q >= .93, q if q < .93 else 1, min(c, 6))
        if iyi is None or a > iyi[0]: iyi = (a, w)
        if t >= 8 and iyi[0][0]: break
    w = iyi[1]; w = w * (.08 / max(float(np.sqrt((w ** 2).mean())), 1e-4))
    bas += [t0 + b for b in ses.baslangiclar(soy, ses.hizala(w8, w, hz, soy), len(w) / hz)]
    par += [w, np.zeros(int((.4 if i == 7 else .2) * hz), np.float32)]; t0 += (len(par[-1]) + len(w)) / hz
y = np.concatenate(par); y = y / max(1, float(np.abs(y).max()) / .97); bas[0] = 0.0
soundfile.write("ses.wav", y, hz); json.dump({"bas": bas + [t0]}, open("zaman.json", "w"))
print(f"BITTI {ad} {t0:.1f} sn hedef {hedef:.0f} Hz")
