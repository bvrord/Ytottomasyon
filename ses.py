"""Seslendirme: EMA Lightning (Apache-2.0, tek konusmacili Turkce model), kontrol: Whisper.

Bu asama hicbir API anahtari gormez. Modelin tek sesi vardir; araya baska konusmaci giremez.
ayarlar.json > hiz: okuma hizi (1.0 normal).
"""
import difflib
import json
import re
import subprocess

import numpy as np

import shorts

ESIK = 0.9
BOZUK = 0.8  # altindaki cumle varsa video otomatik yayinlanmaz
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


def cumlelere_bol(sahneler):
    """Sahne metnini cumlelere boler; kelime sirasi video asamasindakiyle ayni kalir."""
    return [c for x in sahneler for c in re.split(r"(?<=[.?!…])\s+", " ".join(x["metin"].split())) if c]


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


def dinle(model, wav, hz):
    ham = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(hz), "-ac", "1", "-i", "-",
                          "-ar", "16000", "-f", "f32le", "-"],
                         input=wav.astype("<f4").tobytes(), capture_output=True, check=True).stdout
    b, _ = model.transcribe(np.frombuffer(ham, np.float32), language="tr", condition_on_previous_text=False)
    return " ".join(x.text for x in b)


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
    for i, c in enumerate(cumleler):
        soylenen = [soylenis(k, okunuslar) for k in c.split()]
        metin, en_iyi = " ".join(soylenen), None
        for tohum in (3, 1, 2, 4):  # ayni ses, hafif farkli vurgu
            s = tts.say(metin, seed=tohum, speed=hiz)
            d = dinle(model, s.audio, s.sample_rate)
            puan = difflib.SequenceMatcher(None, duz(sayilari_ac(metin)), duz(sayilari_ac(d)), autojunk=False).ratio()
            if en_iyi is None or puan > en_iyi[0]:
                en_iyi = (puan, s, d)
            if puan >= 0.96:
                break
        puan, s, d = en_iyi
        print(f"{puan:.2f} {c} | duyulan: {d.strip()}", flush=True)
        if puan < ESIK:
            supheli.append(c)
        if puan < BOZUK:
            bozuk.append(c)
        wav, hz = np.asarray(s.audio, np.float32), s.sample_rate
        bas += [t + x for x in baslangiclar(soylenen, s.words, len(wav) / hz)]
        ara = np.zeros(int((0.4 if i == len(cumleler) - 1 else 0.1) * hz), np.float32)
        parcalar += [wav, ara]
        t += (len(wav) + len(ara)) / hz
    bas[0] = 0.0
    return np.concatenate(parcalar), hz, bas + [t], supheli, bozuk


def main():
    import soundfile
    from ema_lightning import EMA
    from faster_whisper import WhisperModel
    ayar, _ = shorts.oku()
    s = json.loads((shorts.CIKTI / "senaryo.json").read_text(encoding="utf-8"))["s"]
    wav, hz, bas, supheli, bozuk = seslendir(cumlelere_bol(s["sahneler"]), EMA(),
                                             WhisperModel("medium", device="cpu", compute_type="int8"),
                                             ayar.get("hiz", 1.0), s.get("okunuslar"))
    soundfile.write(str(shorts.CIKTI / "ses.wav"), wav, hz)
    (shorts.CIKTI / "zaman.json").write_text(
        json.dumps({"bas": bas, "supheli": supheli, "bozuk": bozuk}, ensure_ascii=False), encoding="utf-8")
    print(f"Ses: {bas[-1]:.1f} saniye, supheli cumle: {len(supheli)}")


if __name__ == "__main__":
    main()
