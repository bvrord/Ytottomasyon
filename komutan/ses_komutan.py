"""Komutan Sensin: genc, enerjik erkek anlatici. Ornek ses bir kez uretilir, butun cumleler ayni sesle okunur."""
import difflib, json, pathlib, re, sys
import librosa, numpy as np, soundfile, torch
from faster_whisper import WhisperModel
from voxcpm import VoxCPM

KOK = pathlib.Path(__file__).parent
CIK = KOK / "cikti"; CIK.mkdir(exist_ok=True)
AD = sys.argv[1]
TARIF, TABAN = {
    "A": ("A Turkish man, 28 years old, masculine deep baritone chest voice, energetic and confident storyteller, low pitch, clear", 20),
    "B": ("Adult male, low-pitched manly voice, young Turkish man, dynamic action movie narrator, gripping and fast-paced", 60),
    "C": ("Male voice, deep and warm, young man, excited video game narrator, strong low tone, natural and clear", 100),
}[AD]
ORNEK_METIN = "Hazır mısın komutan? Şimdi karar sırası sende, ordun senin emrini bekliyor!"
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False)
hz = m.tts_model.sample_rate
w16 = WhisperModel("medium", device="cpu", compute_type="int8")
SAYI = {"1402": "bin dört yüz iki", "140.000": "yüz kırk bin", "140": "yüz kırk", "85.000": "seksen beş bin", "85": "seksen beş", "11": "on bir", "3": "üç"}
ac = lambda s: re.sub(r"\d+(?:\.\d{3})?", lambda m: SAYI.get(m[0], m[0]), s)
sade = lambda s: re.sub(r"[^a-zçğıöşü]", "", s.replace("I", "ı").replace("İ", "i").lower().replace("â", "a"))

def perde(w):
    f, _, _ = librosa.pyin(librosa.resample(w, orig_sr=hz, target_sr=16000), fmin=60, fmax=400, sr=16000)
    f = f[~np.isnan(f)]
    return float(np.median(f)) if len(f) else 0.0

def puan(w, metin):
    r, _ = w16.transcribe(librosa.resample(w, orig_sr=hz, target_sr=16000), language="tr", condition_on_previous_text=False)
    d = " ".join(x.text for x in r)
    return difflib.SequenceMatcher(None, sade(metin), sade(ac(d)), autojunk=False).ratio(), d

def kirp(w):
    y, _ = librosa.effects.trim(w, top_db=36, frame_length=1024, hop_length=256)
    return y

adaylar = []
for tohum in range(TABAN, TABAN + 9):
    torch.manual_seed(tohum)
    w = kirp(np.asarray(m.generate(text=f"({TARIF}){ORNEK_METIN}", cfg_value=2.0, inference_timesteps=10), np.float32))
    p, (q, d) = perde(w), puan(w, ORNEK_METIN)
    print("ORNEK", AD, tohum, round(p), round(q, 2), d, flush=True)
    adaylar.append((p, q, tohum, w))
    if 85 <= p <= 145 and q >= .95:
        break
uygun = [a for a in adaylar if a[1] >= .92 and a[0] >= 75] or adaylar
hedef, _, tohum, ornek = min(uygun, key=lambda a: abs(a[0] - 120))
yol = CIK / f"{AD}_ornek.wav"
soundfile.write(str(yol), ornek, hz)
rapor = {"tohum": tohum, "perde": hedef, "cumle": {}}
for c in json.loads((KOK / "metin.json").read_text(encoding="utf-8")):
    en = None
    for t in (7, 8, 9):
        torch.manual_seed(t)
        w = kirp(np.asarray(m.generate(text=c["m"], prompt_wav_path=str(yol), prompt_text=ORNEK_METIN,
                                       reference_wav_path=str(yol), cfg_value=2.0, inference_timesteps=10), np.float32))
        (q, d), pr = puan(w, c["m"]), perde(w)
        ayni = abs(np.log2(max(pr, 1) / hedef)) < .5
        if en is None or (ayni, q) > en[:2]:
            en = (ayni, q, w, d, pr)
        if ayni and q >= .95:
            break
    soundfile.write(str(CIK / f"{AD}_{c['id']}.wav"), en[2], hz)
    rapor["cumle"][c["id"]] = {"puan": en[1], "ayni": bool(en[0]), "perde": en[4], "sure": len(en[2]) / hz, "duyulan": en[3]}
    print("CUMLE", AD, c["id"], round(en[1], 2), round(en[4]), en[3], flush=True)
(CIK / f"{AD}_rapor.json").write_text(json.dumps(rapor, ensure_ascii=False, indent=1), encoding="utf-8")
