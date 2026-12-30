"""Seslendirme: VoxCPM2 (Apache-2.0). Her video ayni ornek sesle (ses_ornek.wav) okunur; boylece tek anlatici olur.

VoxCPM2 calismazsa videonun tamami EMA Lightning ile okunur. Kontrol ve kelime zamanlari: Whisper.
Bu asama hicbir API anahtari gormez.
"""
import difflib
import json
import re
import subprocess
import time
import types

import numpy as np

import shorts

ESIK = 0.9
ADIM, ARA = 10, 0.1  # okuma kalitesi ve parcalar arasi sessizlik
BOZUK = 0.8  # altindaki cumle varsa video otomatik yayinlanmaz
ORNEK = shorts.KOK / "ses_ornek.wav"
_m = shorts.KOK / "ses_ornek.txt"  # ornek seste okunan metin
ORNEK_METIN = _m.read_text(encoding="utf-8").strip() if _m.exists() else \
    "Bugün size inanması zor ama tamamen gerçek bir hikâye anlatacağım. Hazırsanız başlıyoruz!"
TARIF = "A young Turkish woman, lively and warm storyteller, clear and natural, slightly fast"
BIRLER = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
ONLAR = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]


def sayi_oku(n):
    if n == 0:
        return "sıfır"
    p = []
    for olcek, ad in ((10 ** 9, "milyar"), (10 ** 6, "milyon"), (1000, "bin")):
        if n >= olcek:
            if not (olcek == 1000 and n // olcek == 1):
                p.append(sayi_oku(n // olcek))
            p.append(ad)
            n %= olcek
    if n >= 100:
        p += [BIRLER[n // 100]] if n >= 200 else []
        p.append("yüz")
        n %= 100
    return " ".join(x for x in p + [ONLAR[n // 10], BIRLER[n % 10]] if x)


def sayilari_ac(metin):
    return re.sub(r"\d+(?:\.\d{3})*", lambda m: sayi_oku(int(m[0].replace(".", ""))), metin)


def cumlelere_bol(sahneler, en_az=5):
    """Sahne metnini okuma parcalarina boler; kelime sirasi video asamasindakiyle ayni kalir.
    Cok kisa cumleler ("Evet.") tek basina bozuk okunup yanlis duyuldugu icin komsusuyla birlikte okunur."""
    parcalar = []
    for x in sahneler:
        sahne = []
        for c in re.split(r"(?<=[.?!…])\s+", " ".join(x["metin"].split())):
            if c and sahne and (len(sahne[-1].split()) < en_az or len(c.split()) < 3):
                sahne[-1] += " " + c
            elif c:
                sahne.append(c)
        if len(sahne) > 1 and len(sahne[-1].split()) < en_az:
            sahne[-2:] = [" ".join(sahne[-2:])]
        if parcalar and len(sahne) == 1 and len(sahne[0].split()) < 4:
            parcalar[-1] += " " + sahne.pop()
        parcalar += sahne
    return parcalar


def paragrafla(sahneler, en_az=11, en_cok=26):
    """Akici okuma: cumleler tek tek degil, 11-26 kelimelik paragraflar halinde okunur."""
    parcalar = []
    for x in sahneler:
        m = " ".join(x["metin"].split())
        if parcalar and len(parcalar[-1].split()) < en_az and len((parcalar[-1] + " " + m).split()) <= en_cok:
            parcalar[-1] += " " + m
        else:
            parcalar.append(m)
    return parcalar


def soylenis(kelime, okunuslar):
    """Yabanci isimlerin Turkce okunusunu ve sayilarin yazili halini verir."""
    govde, ek = re.match(r"([^'’]*)(.*)", kelime, re.S).groups()
    m = re.match(r"^(\W*)(.*?)(\W*)$", govde, re.S)
    o = okunuslar.get(shorts.sade(m[2]))
    if o:
        govde = m[1] + o + m[3]
    k = sayilari_ac(govde + ek).replace("%", "yüzde ")
    return k.replace("’", "").replace("'", "") if re.search(r"\d", kelime) or o else k.replace("’", "'")


def duz(metin):
    return "".join(shorts.sade(k) for k in metin.split())


def on_alti(wav, hz):
    ham = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(hz), "-ac", "1", "-i", "-",
                          "-ar", "16000", "-f", "f32le", "-"],
                         input=wav.astype("<f4").tobytes(), capture_output=True, check=True).stdout
    return np.frombuffer(ham, np.float32).copy()


def dinle(model, wav, hz):
    r = model.transcribe(on_alti(wav, hz), language="tr", condition_on_previous_text=False)
    return " ".join(x.text for x in r[0]) if isinstance(r, tuple) else r.text


class Vox:
    """Tek anlatici: ornek ses bir kez uretilir, depoda saklanir ve hep o ses taklit edilir."""

    def __init__(self):
        import librosa
        import soundfile
        import torch
        from voxcpm import VoxCPM
        self.torch, self.librosa = torch, librosa
        self.m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False)
        self.hz = self.m.tts_model.sample_rate
        if not ORNEK.exists():
            for tohum in range(7, 15):  # net bir kadin sesi cikana kadar dener
                torch.manual_seed(tohum)
                w = np.asarray(self.m.generate(text=f"({TARIF}){ORNEK_METIN}", cfg_value=2.0,
                                               inference_timesteps=10), np.float32)
                p = self.perde(w)
                print(f"Ornek ses denemesi {tohum}: {p:.0f} Hz", flush=True)
                if 180 < p < 290:
                    break
            soundfile.write(str(ORNEK), w, self.hz)
        w, hz = soundfile.read(str(ORNEK), dtype="float32")
        self.hedef = self.perde(w, hz)
        print(f"Anlatici ses perdesi: {self.hedef:.0f} Hz", flush=True)

    def perde(self, w, hz=None):
        y = self.librosa.resample(np.asarray(w, np.float32), orig_sr=hz or self.hz, target_sr=16000)
        f, _, _ = self.librosa.pyin(y, fmin=70, fmax=450, sr=16000)
        f = f[~np.isnan(f)]
        return float(np.median(f)) if len(f) else 0.0

    def say(self, metin, seed, speed):
        self.torch.manual_seed(seed)
        w = np.asarray(self.m.generate(text=metin, prompt_wav_path=str(ORNEK), prompt_text=ORNEK_METIN,
                                       reference_wav_path=str(ORNEK), cfg_value=2.0, inference_timesteps=ADIM), np.float32)
        w = kirp(w, self.hz)
        if speed != 1:
            ham = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(self.hz), "-ac", "1", "-i", "-",
                                  "-af", f"atempo={speed}", "-f", "f32le", "-"],
                                 input=w.astype("<f4").tobytes(), capture_output=True, check=True).stdout
            w = np.frombuffer(ham, np.float32).copy()
        p = self.perde(w)
        ayni = p > 0 and -0.45 < np.log2(p / self.hedef) < 0.45
        return types.SimpleNamespace(audio=w, sample_rate=self.hz, words=None, ayni=ayni, perde=p)


def kirp(w, hz):
    """Bas ve sondaki sessizligi atar, uclari yumusatir."""
    k = hz // 100
    n = len(w) // k
    g = np.sqrt((w[:n * k].reshape(n, k) ** 2).mean(1))
    dolu = np.flatnonzero(g > max(g.max() * 0.03, 1e-4)) if n else []
    if len(dolu):
        w = w[max(0, dolu[0] - 3) * k:(dolu[-1] + 7) * k].copy()
        w[:k] *= np.linspace(0, 1, k, dtype=np.float32)
        w[-k:] *= np.linspace(1, 0, k, dtype=np.float32)
    return w


def hizala(model, wav, hz, soylenen):
    """Metin bilindigi icin Whisper yalnizca hizalar: kelimelerin sesteki gercek yerleri bulunur."""
    r = model.align(on_alti(wav, hz), " ".join(soylenen), language="tr", verbose=None)
    if not r:
        raise RuntimeError("hizalama sonuc vermedi")
    return [types.SimpleNamespace(text=w.word, start=w.start, end=w.end) for w in r.all_words()]


def baslangiclar(soylenen, words, sure):
    """Modelin kendi kelime zamanlarini altyazi kelimelerine harf konumuyla esler."""
    parcalar = [(duz(w.text), float(w.start), float(w.end)) for w in words]
    tam, toplam = "".join(duz(k) for k in soylenen), sum(len(p[0]) for p in parcalar)
    if not toplam:
        raise RuntimeError("model kelime zamani vermedi")
    if "".join(p[0] for p in parcalar) != tam:
        print("  not: okunan metin yazidan biraz farkli, zamanlar oranla eslendi")
    oran, baslar, konum = toplam / max(len(tam), 1), [], 0
    for k in soylenen:
        c, hedef = 0, konum * oran
        for m, b, e in parcalar:
            if m and c <= hedef + 1e-6 < c + len(m):
                baslar.append(min(sure, b + (e - b) * max(0, hedef - c) / len(m)))
                break
            c += len(m)
        else:
            baslar.append(baslar[-1] if baslar else 0.0)
        konum += len(duz(k))
    return [float(x) for x in np.maximum.accumulate(baslar)]


def seslendir(cumleler, tts, model, hiz=1.0, okunuslar=None):
    parcalar, bas, supheli, bozuk, t = [], [], [], [], 0.0
    okunuslar = {shorts.sade(k): v for k, v in (okunuslar or {}).items()
                 if isinstance(v, str) and v.strip() and " " not in k.strip()}
    basladi = time.time()
    for i, c in enumerate(cumleler):
        soylenen = [soylenis(k, okunuslar) for k in c.split()]
        metin, en_iyi = " ".join(soylenen), None
        for tohum in (7, 8, 9, 10):  # ayni ses, hafif farkli vurgu
            s = tts.say(metin, seed=tohum, speed=hiz)
            d = dinle(model, s.audio, s.sample_rate)
            puan = difflib.SequenceMatcher(None, duz(sayilari_ac(metin)), duz(sayilari_ac(d)), autojunk=False).ratio()
            ayni = getattr(s, "ayni", True)
            if not ayni:
                print(f"  ses farkli cikti ({s.perde:.0f} Hz), tekrar okunuyor", flush=True)
            if en_iyi is None or (ayni, puan) > (en_iyi[3], en_iyi[0]):
                en_iyi = (puan, s, d, ayni)
            if time.time() - basladi > 2700 and en_iyi[3] and en_iyi[0] >= BOZUK:  # yavas makinede sureyi asma
                break
            if en_iyi[3] and (en_iyi[0] >= 0.95 or tohum >= 9 and en_iyi[0] >= ESIK):
                break
        puan, s, d, ayni = en_iyi
        print(f"{puan:.2f} {c} | duyulan: {d.strip()}", flush=True)
        if puan < ESIK:
            supheli.append(c)
        if puan < BOZUK or not ayni:
            bozuk.append(c)
        wav, hz = np.asarray(s.audio, np.float32), s.sample_rate
        kelimeler = s.words if s.words is not None else hizala(model, wav, hz, soylenen)
        bas += [t + x for x in baslangiclar(soylenen, kelimeler, len(wav) / hz)]
        ara = np.zeros(int((0.4 if i == len(cumleler) - 1 else ARA) * hz), np.float32)
        parcalar += [wav, ara]
        t += (len(wav) + len(ara)) / hz
    bas[0] = 0.0
    return np.concatenate(parcalar), hz, bas + [t], supheli, bozuk


def main():
    import soundfile
    import stable_whisper
    ayar, _ = shorts.oku()
    s = json.loads((shorts.CIKTI / "senaryo.json").read_text(encoding="utf-8"))["s"]
    model = stable_whisper.load_faster_whisper("medium", device="cpu", compute_type="int8")
    cumleler, t0 = (paragrafla if ayar.get("akici") else cumlelere_bol)(s["sahneler"]), time.time()
    global ADIM, ARA
    ADIM, ARA = (16, 0.28) if ayar.get("akici") else (10, 0.1)
    try:
        sonuc = seslendir(cumleler, Vox(), model, ayar.get("hiz", 1.0), s.get("okunuslar"))
    except Exception as e:
        print(f"UYARI: VoxCPM2 calismadi ({type(e).__name__}: {e}); tum video EMA ile okunuyor", flush=True)
        from ema_lightning import EMA
        sonuc = seslendir(cumleler, EMA(), model, ayar.get("hiz", 1.0), s.get("okunuslar"))
    wav, hz, bas, supheli, bozuk = sonuc
    print(f"Seslendirme {time.time() - t0:.0f} saniye surdu")
    if ORNEK.exists():
        (shorts.CIKTI / ORNEK.name).write_bytes(ORNEK.read_bytes())
    soundfile.write(str(shorts.CIKTI / "ses.wav"), wav, hz)
    (shorts.CIKTI / "zaman.json").write_text(
        json.dumps({"bas": bas, "supheli": supheli, "bozuk": bozuk}, ensure_ascii=False), encoding="utf-8")
    print(f"Ses: {bas[-1]:.1f} saniye, supheli cumle: {len(supheli)}")
    print("ZAMAN " + json.dumps([round(x, 3) for x in bas]))


if __name__ == "__main__":
    main()
