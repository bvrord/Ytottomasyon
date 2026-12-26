"""Seslendirme: FreyaTTS (Apache-2.0) ile cumle cumle okur, Whisper ile kontrol eder.

Bu asama hicbir API anahtari gormez. ayarlar.json > ses_tohumu: null = varsayilan ses, 7 ve 21 = diger sesler.
"""
import difflib
import json
import re
import subprocess
import sys

import numpy as np

import shorts

HZ = 48000
ESIK = 0.85
BOZUK = 0.7  # altindaki cumle varsa video otomatik yayinlanmaz


def cumlelere_bol(sahneler):
    """Sahne metnini cumlelere boler; kelime sirasi video asamasindakiyle ayni kalir."""
    cumleler = []
    for x in sahneler:
        cumleler += [c for c in re.split(r"(?<=[.?!…])\s+", " ".join(x["metin"].split())) if c]
    return cumleler


def dinle(model, wav):
    ham = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(HZ), "-ac", "1", "-i", "-",
                          "-ar", "16000", "-ac", "1", "-f", "f32le", "-"],
                         input=wav.astype("<f4").tobytes(), capture_output=True, check=True).stdout
    bolumler, _ = model.transcribe(np.frombuffer(ham, np.float32), language="tr", word_timestamps=True,
                                   condition_on_previous_text=False)
    return [(w.word, w.start, w.end) for b in bolumler for w in b.words]


def benzerlik(cumle, duyulan):
    a = "".join(shorts.sade(k) for k in cumle.split())
    b = "".join(shorts.sade(d[0]) for d in duyulan)
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def oku_cumle(tts, model, cumle, tohum):
    """Once normal okur; net degilse farkli bolme ve adim sayilariyla tekrar dener, en iyisini tutar."""
    en_iyi = None
    for parca, adim in ((11, 32), (7, 32), (15, 48)):
        tts.max_words = parca
        wav = tts.synthesize(cumle, steps=adim, **({"seed": tohum} if tohum else {}))
        duyulan = dinle(model, wav)
        puan = benzerlik(cumle, duyulan)
        if en_iyi is None or puan > en_iyi[0]:
            en_iyi = (puan, wav, duyulan)
        if puan >= ESIK:
            break
    return en_iyi


def seslendir(cumleler, tts, model, tohum):
    parcalar, bas, supheli, bozuk, t = [], [], [], [], 0.0
    for i, c in enumerate(cumleler):
        puan, wav, duyulan = oku_cumle(tts, model, c, tohum)
        print(f"{puan:.2f} {c}", flush=True)
        if puan < ESIK:
            supheli.append(c)
        if puan < BOZUK:
            bozuk.append(c)
        sure = len(wav) / HZ
        bas += [t + x for x in shorts.hizala(c.split(), duyulan, sure)[:-1]]
        ara = 0.35 if i == len(cumleler) - 1 else 0.18
        parcalar += [wav.astype(np.float32), np.zeros(int(ara * HZ), np.float32)]
        t += (len(wav) + int(ara * HZ)) / HZ
    bas[0] = 0.0
    return np.concatenate(parcalar), bas + [t], supheli, bozuk


def main():
    sys.path.insert(0, str(shorts.KOK / "freya"))
    from faster_whisper import WhisperModel
    from freyatts import FreyaTTS
    ayar, _ = shorts.oku()
    s = json.loads((shorts.CIKTI / "senaryo.json").read_text(encoding="utf-8"))["s"]
    tts = FreyaTTS.from_pretrained("freyavoice/freya-tts", device="cpu")
    model = WhisperModel("medium", device="cpu", compute_type="int8")
    wav, bas, supheli, bozuk = seslendir(cumlelere_bol(s["sahneler"]), tts, model, ayar.get("ses_tohumu"))
    tts.save_wav(wav, str(shorts.CIKTI / "ses.wav"))
    (shorts.CIKTI / "zaman.json").write_text(json.dumps({"bas": bas, "supheli": supheli, "bozuk": bozuk}, ensure_ascii=False),
                                             encoding="utf-8")
    print(f"Ses: {bas[-1]:.1f} saniye, supheli cumle: {len(supheli)}")


if __name__ == "__main__":
    main()
