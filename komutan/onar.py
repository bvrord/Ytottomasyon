"""C anlaticisinda tutmayan cumleyi ayni ornek sesle birkac kez okur; en uygunu sonra secilir."""
import json, pathlib
import numpy as np, soundfile, torch
from faster_whisper import WhisperModel
from voxcpm import VoxCPM
import librosa
CIK = pathlib.Path(__file__).parent / "cikti"
ORNEK_METIN = "Hazır mısın komutan? Şimdi karar sırası sende, ordun senin emrini bekliyor!"
m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False)
hz, w16, yol, r = m.tts_model.sample_rate, WhisperModel("medium", device="cpu", compute_type="int8"), str(CIK / "C_ornek.wav"), {}
for ad, metin in (("4a", "Saldırdın! Ama ok yağmuru başladı."), ("4b", "Saldırdın, ama ok yağmuru başladı.")):
    for t in (11, 12, 13, 14):
        torch.manual_seed(t)
        w = np.asarray(m.generate(text=metin, prompt_wav_path=yol, prompt_text=ORNEK_METIN, reference_wav_path=yol,
                                  cfg_value=2.0, inference_timesteps=10), np.float32)
        w, _ = librosa.effects.trim(w, top_db=36, frame_length=1024, hop_length=256)
        d = " ".join(x.text for x in w16.transcribe(librosa.resample(w, orig_sr=hz, target_sr=16000), language="tr")[0])
        soundfile.write(str(CIK / f"onar_{ad}_{t}.wav"), w, hz)
        r[f"{ad}_{t}"] = d
        print("ONAR", ad, t, d, flush=True)
(CIK / "onar.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
