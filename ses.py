"""Seslendirme: FreyaTTS (Apache-2.0) ile cumle cumle okur, Whisper ile kontrol eder.

Bu asama hicbir API anahtari gormez. ayarlar.json > ses_tohumu: null = varsayilan ses, 7 ve 21 = diger sesler.
"""
import difflib
import json
import re
import subprocess
import sys
import time

import numpy as np

import shorts

HZ = 48000
ESIK = 0.9
BOZUK = 0.8  # altindaki cumle varsa video otomatik yayinlanmaz


def cumlelere_bol(sahneler):
    """Sahne metnini cumlelere boler; kelime sirasi video asamasindakiyle ayni kalir."""
    cumleler = []
    for x in sahneler:
        for c in re.split(r"(?<=[.?!…])\s+", " ".join(x["metin"].split())):
            # Uzun cumlede ses modeli kelime tekrarliyor; virgulden bolunur.
            p = re.split(r"(?<=,)\s+", c)
            cumleler += p if len(c.split()) > 9 and min(len(y.split()) for y in p) >= 3 else [c] if c else []
    return cumleler


def soylenis(kelime, okunuslar):
    """Altyazidaki bir kelimenin seslendirilecek hali: yabanci isimler ve sayilar okundugu gibi yazilir."""
    from freyatts.pipeline import expand_digits
    govde, ek = re.match(r"([^'’]*)(.*)", kelime, re.S).groups()
    m = re.match(r"^(\W*)(.*?)(\W*)$", govde, re.S)
    o = okunuslar.get(shorts.sade(m[2]))
    if o:
        govde = m[1] + o + m[3]
    k = expand_digits(govde + ek)
    return re.sub(r"[%]", "yüzde ", k).replace("’", "").replace("'", "")


def kirp(wav):
    """Bas ve sondaki sessizligi atar, uclari yumusatir."""
    pencere = HZ // 100
    n = len(wav) // pencere
    g = np.sqrt((wav[:n * pencere].reshape(n, pencere) ** 2).mean(1))
    dolu = np.flatnonzero(g > max(g.max() * 0.03, 1e-4))
    if len(dolu):
        wav = wav[max(0, dolu[0] - 3) * pencere:(dolu[-1] + 6) * pencere].copy()
        r = np.linspace(0, 1, pencere, dtype=np.float32)
        wav[:pencere] *= r
        wav[-pencere:] *= r[::-1]
    return wav


def ffmpeg_ses(wav, filtre, hz):
    ham = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(HZ), "-ac", "1", "-i", "-",
                          "-af", filtre, "-ar", str(hz), "-ac", "1", "-f", "f32le", "-"],
                         input=wav.astype("<f4").tobytes(), capture_output=True, check=True).stdout
    return np.frombuffer(ham, np.float32).copy()


def duz(metin):
    return "".join(shorts.sade(k) for k in metin.split())


def duyulan_metin(model, wav16):
    r = model.transcribe(wav16, language="tr", condition_on_previous_text=False)
    return " ".join(b.text for b in r[0]) if isinstance(r, tuple) else r.text


def ses_perdesi(wav):
    """Konusmacinin ortanca ses yuksekligi (Hz). Kadin sesi ~200, erkek sesi ~120."""
    import librosa
    y = librosa.resample(wav.astype(np.float32), orig_sr=HZ, target_sr=16000)
    f, _, _ = librosa.pyin(y, fmin=70, fmax=400, sr=16000, frame_length=1024)
    f = f[~np.isnan(f)]
    return float(np.median(f)) if len(f) else 0.0


def ayni_ses(perde, hedef):
    return perde > 0 and abs(np.log2(perde / hedef)) < 0.3


def oku_cumle(tts, model, cumle, tohum, hiz, hedef=None):
    """Ayni cumleyi farkli ayarlarla okur, yaziya cevrilince asil metne en cok benzeyeni tutar."""
    from freyatts.pipeline import expand_digits
    en_iyi, denenen = None, []
    t0 = time.time()
    for parca, adim in ((11, 32), (15, 40), (7, 32), (11, 48), (15, 24)):
        tts.max_words = parca
        wav = kirp(tts.synthesize(cumle, steps=adim, **({"seed": tohum} if tohum else {})))
        if hiz != 1:
            wav = ffmpeg_ses(wav, f"atempo={hiz}", HZ)
        wav16 = ffmpeg_ses(wav, "anull", 16000)
        t1 = time.time()
        d = duyulan_metin(model, wav16)
        print(f"  okuma {t1 - t0:.0f} sn, dinleme {time.time() - t1:.0f} sn", flush=True)
        t0 = time.time()
        puan = difflib.SequenceMatcher(None, duz(cumle), duz(expand_digits(d)), autojunk=False).ratio()
        uygun = hedef is None or ayni_ses(ses_perdesi(wav), hedef)
        if not uygun:
            print("  farkli konusmaci sesi, atlandi", flush=True)
        if en_iyi is None or (uygun, puan) > (en_iyi[4], en_iyi[0]):
            en_iyi = (puan, wav, wav16, d, uygun)
        if uygun and (puan >= 0.94 or len(denenen) >= 2 and en_iyi[0] >= ESIK):
            break
        denenen.append(puan)
    return en_iyi


def kelime_baslari(model, wav16, soylenen, sure):
    """Metin zaten bilindigi icin Whisper yalnizca hizalar: her kelimenin sesteki gercek baslangici bulunur."""
    tam = " ".join(soylenen)
    sonuc = model.align(wav16, tam, language="tr", verbose=None)
    parcalar = [(duz(w.word), w.start, w.end) for w in sonuc.all_words()] if sonuc else []
    if "".join(p[0] for p in parcalar) != duz(tam) or not parcalar:
        raise RuntimeError("hizalama metinle uyusmadi")
    baslar, konum = [], 0
    for k in soylenen:
        c = 0
        for m, b, e in parcalar:
            if c <= konum < c + len(m):
                baslar.append(min(sure, b + (e - b) * (konum - c) / len(m)))
                break
            c += len(m)
        else:
            baslar.append(baslar[-1] if baslar else 0.0)
        konum += len(duz(k))
    return list(np.maximum.accumulate(baslar).astype(float))


def harfe_gore(soylenen, sure):
    u = np.array([len(duz(k)) + 1 for k in soylenen], float)
    return list(np.concatenate([[0], np.cumsum(u)[:-1]]) / u.sum() * sure)


def seslendir(cumleler, tts, model, tohum=None, hiz=1.0, okunuslar=None, hedef=None):
    parcalar, bas, supheli, bozuk, t = [], [], [], [], 0.0
    okunuslar = {shorts.sade(k): v for k, v in (okunuslar or {}).items()
                 if isinstance(v, str) and v.strip() and " " not in k.strip()}
    for i, c in enumerate(cumleler):
        soylenen = [soylenis(k, okunuslar) for k in c.split()]
        puan, wav, wav16, d, uygun = oku_cumle(tts, model, " ".join(soylenen), tohum, hiz, hedef)
        print(f"{puan:.2f} {c} | duyulan: {d.strip()}", flush=True)
        if puan < ESIK:
            supheli.append(c)
        if puan < BOZUK or not uygun:  # bozuk veya baska sesle okunmus
            bozuk.append(c)
        sure = len(wav) / HZ
        try:
            b = kelime_baslari(model, wav16, soylenen, sure)
        except Exception as e:
            print(f"UYARI: hizalama yapilamadi ({type(e).__name__}: {e}); harf sayisi kullanildi")
            b = harfe_gore(soylenen, sure)
        bas += [t + x for x in b]
        ara = 0.4 if i == len(cumleler) - 1 else 0.12
        parcalar += [wav.astype(np.float32), np.zeros(int(ara * HZ), np.float32)]
        t += (len(wav) + int(ara * HZ)) / HZ
    bas[0] = 0.0
    return np.concatenate(parcalar), bas + [t], supheli, bozuk


def main():
    sys.path.insert(0, str(shorts.KOK / "freya"))
    import stable_whisper
    from freyatts import FreyaTTS
    ayar, _ = shorts.oku()
    s = json.loads((shorts.CIKTI / "senaryo.json").read_text(encoding="utf-8"))["s"]
    tts = FreyaTTS.from_pretrained("freyavoice/freya-tts", device="cpu")
    model = stable_whisper.load_faster_whisper("medium", device="cpu", compute_type="int8")
    # FreyaTTS begenmedigi cumleyi baska konusmaciyla tekrar okuyor; bu kapatilir, sesi burada biz denetleriz.
    tts._voiced_ok = lambda wav: True
    ornekler = [ses_perdesi(tts.synthesize(c, **({"seed": ayar["ses_tohumu"]} if ayar.get("ses_tohumu") else {})))
                for c in ("Merhaba, size nasıl yardımcı olabilirim?", "Bugün hava çok güzel, dışarı çıkalım mı?",
                          "Bu hikaye gerçekten çok ilginç bir yerde başlıyor.")]
    hedef = float(np.median(ornekler))
    print("Sabit ses perdesi:", ornekler, "->", hedef, flush=True)
    wav, bas, supheli, bozuk = seslendir(cumlelere_bol(s["sahneler"]), tts, model, ayar.get("ses_tohumu"),
                                         ayar.get("hiz", 1.0), s.get("okunuslar"), hedef)
    tts.save_wav(wav, str(shorts.CIKTI / "ses.wav"))
    (shorts.CIKTI / "zaman.json").write_text(json.dumps({"bas": bas, "supheli": supheli, "bozuk": bozuk}, ensure_ascii=False),
                                             encoding="utf-8")
    print(f"Ses: {bas[-1]:.1f} saniye, supheli cumle: {len(supheli)}")


if __name__ == "__main__":
    main()
