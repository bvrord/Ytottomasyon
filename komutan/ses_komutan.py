"""Komutan Sensin: genc, enerjik erkek anlatici. Ornek ses bir kez uretilir, butun cumleler ayni sesle okunur."""
import difflib, json, pathlib, re
import librosa, numpy as np, soundfile, torch
from faster_whisper import WhisperModel
from voxcpm import VoxCPM

KOK = pathlib.Path(__file__).parent
CIK = KOK / "cikti"; CIK.mkdir(exist_ok=True)
TARIF = "A young Turkish man in his twenties, energetic and exciting storyteller, confident, warm, clear and natural, slightly fast"
ORNEK_METIN = "Hazır mısın komutan? Şimdi karar sırası sende, ordun senin emrini bekliyor!"
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False)
hz = m.tts_model.sample_rate
w16 = WhisperModel("medium", device="cpu", compute_type="int8")
sade = lambda s: re.sub(r"[^a-zçğıöşü]", "", s.replace("I", "ı").replace("İ", "i").lower().replace("â", "a"))

def perde(w):
    f, _, _ = librosa.pyin(librosa.resample(w, orig_sr=hz, target_sr=16000), fmin=60, fmax=400, sr=16000)
    f = f[~np.isnan(f)]
    return float(np.median(f)) if len(f) else 0.0

def puan(w, metin):
    r, _ = w16.transcribe(librosa.resample(w, orig_sr=hz, target_sr=16000), language="tr", condition_on_previous_text=False)
    d = " ".join(x.text for x in r)
    return difflib.SequenceMatcher(None, sade(metin), sade(d), autojunk=False).ratio(), d

def kirp(w):
    y, _ = librosa.effects.trim(w, top_db=36, frame_length=1024, hop_length=256)
    return y

adaylar = []
for tohum in range(20, 32):
    torch.manual_seed(tohum)
    w = kirp(np.asarray(m.generate(text=f"({TARIF}){ORNEK_METIN}", cfg_value=2.0, inference_timesteps=10), np.float32))
    p, (q, d) = perde(w), puan(w, ORNEK_METIN)
    print(tohum, round(p), round(q, 2), d, flush=True)
    if 95 <= p <= 165 and q >= .92:
        adaylar.append((q, tohum, p, w))
    if len(adaylar) == 3:
        break
if not adaylar:
    raise SystemExit("uygun erkek sesi cikmadi")
adaylar.sort(key=lambda a: -a[0])
rapor = {}
for k, (_, tohum, hedef, ornek) in zip("ABC", adaylar):
    yol = CIK / f"{k}_ornek.wav"; soundfile.write(str(yol), ornek, hz)
    rapor[k] = {"tohum": tohum, "perde": hedef, "cumle": {}}
    for c in json.loads((KOK / "metin.json").read_text(encoding="utf-8")):
        if k != "A" and c["id"] not in ("1_kanca", "5_ihanet"):
            continue  # B ve C yalnizca karsilastirma ornegi
        en = None
        for t in (7, 8, 9, 10):
            torch.manual_seed(t)
            w = kirp(np.asarray(m.generate(text=c["m"], prompt_wav_path=str(yol), prompt_text=ORNEK_METIN,
                                           reference_wav_path=str(yol), cfg_value=2.0, inference_timesteps=10), np.float32))
            q, d = puan(w, c["m"]); ayni = abs(np.log2(max(perde(w), 1) / hedef)) < .45
            if en is None or (ayni, q) > en[:2]:
                en = (ayni, q, w, d)
            if ayni and q >= .95:
                break
        soundfile.write(str(CIK / f"{k}_{c['id']}.wav"), en[2], hz)
        rapor[k]["cumle"][c["id"]] = {"puan": en[1], "ayni": bool(en[0]), "sure": len(en[2]) / hz, "duyulan": en[3]}
        print(k, c["id"], round(en[1], 2), en[3], flush=True)
(CIK / "rapor.json").write_text(json.dumps(rapor, ensure_ascii=False, indent=1), encoding="utf-8")
