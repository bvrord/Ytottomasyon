"""Kisa filmin sesleri. film_ses.py ornek <KARAKTER> | film_ses.py oku <ilk> <adet>"""
import difflib, json, os, sys, numpy as np
kod = open("duygu_ses.py").read()
ust = kod[kod.index("import difflib"):kod.index("ADAY = {")]; alt = kod[kod.index("m = VoxCPM"):kod.index("en = None\n")]
exec(ust); exec(alt)
F = json.load(open("film/koy.json")); os.makedirs("parca", exist_ok=True)
if sys.argv[1] == "ornek":
    ad, _, ar = sys.argv[2].partition(":"); ar = [int(x) for x in ar.split("-")] if ar else [41, 50]; k = F["karakter"][ad]; en = None
    for t in range(ar[0], ar[1] + 1):
        w = uret(t, text=f"({k['tarif']}){k['ornek']}"); (p, c), q = perde(w), puan(k["ornek"], w)
        print(f"ORNEK {ad} {t}: {p:.0f} Hz canlilik {c:.1f} puan {q:.2f} {len(w)/hz:.1f} sn", flush=True)
        soundfile.write(f"parca/{ad}-{t}.wav", w, hz); a = (k["hz"][0] < p < k["hz"][1] and q > .88, round(q, 1), min(c, 5))
        if en is None or a > en[0]: en = (a, w, p)
    soundfile.write(f"parca/ornek-{ad}.wav", en[1], hz); json.dump(en[2], open(f"parca/ornek-{ad}.json", "w")); sys.exit()
ok = {"deniz'e": "denize"}
for x_ in sys.argv[2].split(","):
    n_, _, ar = x_.partition(":"); s = F["satir"][int(n_)]; ar = [int(x) for x in ar.split("-")] if ar else [7, 11]
    kim = s["kim"]; ref = f"ornekler/ornek-{kim}.wav"; hedef = json.load(open(f"ornekler/ornek-{kim}.json")) if kim != "N" else 215.0
    soy = [ses.soylenis(x, {}) for x in s["metin"].split()]; metin = " ".join(soy); iyi = None
    for t in range(ar[0], ar[1] + 1):
        w = uret(t, text=f"({s['duygu']}){metin}", reference_wav_path=ref); (p, c), d = perde(w), ses.dinle(w8, w, hz)
        q = difflib.SequenceMatcher(None, ses.duz(metin), ses.duz(ses.sayilari_ac(d)), autojunk=False).ratio(); uzak = abs(float(np.log2(max(p, 30) / hedef)))
        print(f"SATIR {s['no']} {kim} {t}: puan {q:.2f} {p:.0f} Hz canlilik {c:.1f} {len(w)/hz:.1f} sn | {d.strip()}", flush=True)
        a = (uzak < .35 and q >= .9, uzak < .45, round(q, 2), -uzak)
        if iyi is None or a > iyi[0]: iyi = (a, w, t)
        if t >= ar[0] + 2 and not _ and iyi[0][0] and iyi[0][2] >= .96: break
    w = iyi[1]; soundfile.write(f"parca/s{s['no']:02d}.wav", w, hz)
    json.dump({"bas": ses.baslangiclar(soy, ses.hizala(w8, w, hz, soy), len(w) / hz), "sure": len(w) / hz, "tohum": iyi[2]}, open(f"parca/s{s['no']:02d}.json", "w"))
