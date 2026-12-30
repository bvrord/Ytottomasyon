"""Ayni C anlaticisi, yuksek kalite: daha cok adim, cumle basina 4 okuma. En dogali sonra secilir."""
import difflib, json, pathlib, re, sys
import librosa, numpy as np, soundfile, torch
from faster_whisper import WhisperModel
from voxcpm import VoxCPM
KOK = pathlib.Path(__file__).parent
CIK = KOK / "cikti"
BOLUM = "malazgirt2"
G, TOHUM = map(int, sys.argv[1].split("-"))  # cumle sirasi - tohum
ORNEK_METIN = "Hazır mısın komutan? Şimdi karar sırası sende, ordun senin emrini bekliyor!"
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False)
hz, w16, yol, r = m.tts_model.sample_rate, WhisperModel("medium", device="cpu", compute_type="int8"), str(CIK / "C_ornek.wav"), {}
for c in json.loads((KOK / f"{BOLUM}.json").read_text(encoding="utf-8"))[G:G + 1]:
    for t, cfg in ((TOHUM, 1.7 if TOHUM % 2 else 2.0),):
        torch.manual_seed(t)
        w = np.asarray(m.generate(text=c["m"], prompt_wav_path=yol, prompt_text=ORNEK_METIN, reference_wav_path=yol,
                                  cfg_value=cfg, inference_timesteps=30), np.float32)
        w, _ = librosa.effects.trim(w, top_db=40, frame_length=1024, hop_length=256)
        d = " ".join(x.text for x in w16.transcribe(librosa.resample(w, orig_sr=hz, target_sr=16000), language="tr")[0])
        soundfile.write(str(CIK / f"{BOLUM}_{c['id']}_{t}.wav"), w, hz, subtype="PCM_24")
        r[f"{c['id']}_{t}"] = d
        print("KALITE", c["id"], t, d, flush=True)
(CIK / f"{BOLUM}_rapor_{G}_{TOHUM}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
