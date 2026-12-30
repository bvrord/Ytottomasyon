"""Erkek anlatici adaylari: tarife gore ornek ses uretir, sonra ayni sesle denemeyi butun paragraf halinde okur."""
import difflib, sys, numpy as np, soundfile, torch, librosa
from voxcpm import VoxCPM
import stable_whisper
import ses, shorts
TARIF = {
    "1-samimi": "A Turkish man in his late twenties, warm and natural voice, relaxed conversational storyteller, telling a friend an incredible true story, fluent, expressive intonation",
    "2-belgesel": "A Turkish man in his forties, deep rich resonant voice, professional documentary narrator, calm but suspenseful, fluent and expressive",
    "3-enerjik": "A young Turkish man, lively energetic YouTube storyteller, excited and curious, fast fluent natural speech, very expressive",
    "4-gerilim": "A Turkish man in his thirties, low intimate voice, thriller storyteller, tense and dramatic, natural fluent speech with strong emotion",
}
ORNEK = "Sana inanılmaz bir şey anlatacağım. Bu adam, herkesin vazgeçtiği yerde devam etti. Peki sonra ne oldu dersin? Dinle, çünkü sonunu kimse beklemiyordu!"
METIN = ["Gemi uzaklaşıyor. O, okyanusun ortasında tek başına! Kimse onu itmedi, kendisi atladı. Peki neden?",
         "Kaçmak için tek yol vardı. Geceyi bekledi ve dev pervanenin yanına atladı!",
         "İkinci gün kıyıyı gördü. Az kalmıştı! Ama akıntı onu yakaladı ve geri sürükledi."]
ad = sys.argv[1]
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False); hz = m.tts_model.sample_rate
w8 = stable_whisper.load_faster_whisper("medium", device="cpu", compute_type="int8")
def perde(w):
    f, _, _ = librosa.pyin(librosa.resample(w, orig_sr=hz, target_sr=16000), fmin=60, fmax=400, sr=16000)
    f = f[~np.isnan(f)]
    return (float(np.median(f)), float(np.std(12 * np.log2(f / np.median(f))))) if len(f) else (0, 0)
def puan(metin, w):
    return difflib.SequenceMatcher(None, ses.duz(metin), ses.duz(ses.dinle(w8, w, hz)), autojunk=False).ratio()
en = None
for t in range(11, 17):
    torch.manual_seed(t)
    w = ses.kirp(np.asarray(m.generate(text=f"({TARIF[ad]}){ORNEK}", cfg_value=2.0, inference_timesteps=16), np.float32), hz)
    p, canli = perde(w); s = puan(ORNEK, w); uygun = 75 < p < 165 and s > .93
    print(f"ORNEK {ad} tohum {t}: {p:.0f} Hz, canlilik {canli:.1f}, puan {s:.2f}, {len(w)/hz:.1f} sn", flush=True)
    if en is None or (uygun, canli) > (en[0], en[1]): en = (uygun, canli, w)
    if sum(1 for _ in [0] if uygun) and t >= 13 and en[0]: break
soundfile.write("ornek.wav", en[2], hz)
cikti = []
for metin in METIN:
    iyi = None
    for t in (7, 8, 9):
        torch.manual_seed(t)
        w = ses.kirp(np.asarray(m.generate(text=metin, prompt_wav_path="ornek.wav", prompt_text=ORNEK, reference_wav_path="ornek.wav", cfg_value=2.0, inference_timesteps=16), np.float32), hz)
        s = puan(metin, w); print(f"OKUMA {ad}: {s:.2f} {perde(w)} {len(w)/hz:.1f} sn", flush=True)
        if iyi is None or s > iyi[0]: iyi = (s, w)
        if s > .95: break
    cikti += [iyi[1], np.zeros(int(.22 * hz), np.float32)]
soundfile.write("deneme.wav", np.concatenate(cikti), hz)
