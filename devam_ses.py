"""Secilen ornek sesle istenen sahneleri (ve bir sahnenin farkli okunuslarini) okur; her parca ayri dosya. Yayin yapmaz."""
import json, os, sys
os.environ.setdefault("MADDE", sys.argv[1])
kod = open("duygu_ses.py").read()
bas_, orta = kod.split("en = None\n", 1)[0], None
exec(bas_)  # modeller, DUYGU, perde, puan, uret
HEDEF = float(sys.argv[3])
s = next(h for h in json.load(open("hazir.json")) if h["madde"] == madde)
ok = {shorts.sade(k): v for k, v in (s.get("okunuslar") or {}).items()}
YIL = {"1a": "bin dokuz yüz seksen dört.", "1b": "bindokuzyüz seksendört.", "1c": "bin dokuzyüz, seksendört."}
ONEK = {'4b': 'Adam yüz on bin dolar kazandı!'}  # cumle basi bozulmasin diye one eklenir, sonra kesilir
GENEL = not madde.startswith('Press Your')
if s.get('duygu'): DUYGU = s['duygu']
isler = [(str(i), i, None) for i in range(len(s['sahneler']))] if GENEL else [('4b', 4, None), ('4c', 4, None)] + [(k, 1, v) for k, v in YIL.items()] + [(str(i), i, None) for i in (4, 5, 6, 7)]
if len(sys.argv) > 4: isler = [x for x in isler if x[0] == sys.argv[4].split('@')[0]]
os.makedirs("parca", exist_ok=True); zaman = {}
for isim, i, yil in isler:
    soy = [yil if yil and k.startswith("1984") else ses.soylenis(k, ok) for k in s["sahneler"][i]["metin"].split()]
    if isim in ONEK: soy = ONEK[isim].split() + soy
    if isim == '4c': soy = ['Kanal,', '"Hile', 'yaptı!"', 'dedi.'] + soy[4:]
    metin, iyi = " ".join(soy), None
    ilk = int(sys.argv[4].split('@')[1]) if '@' in sys.argv[-1] else 7
    for t in range(ilk, ilk + (4 if ilk == 7 else 3)):
        w = uret(t, text=f"({DUYGU[i]}){metin}", reference_wav_path="ornek.wav")
        (p, c), d = perde(w), ses.dinle(w8, w, hz)
        import difflib
        q = difflib.SequenceMatcher(None, ses.duz(metin), ses.duz(ses.sayilari_ac(d)), autojunk=False).ratio()
        print(f"PARCA {isim} {t}: puan {q:.2f} {p:.0f} Hz canlilik {c:.1f} {len(w)/hz:.1f} sn | {d.strip()}", flush=True)
        uzak = abs(float(np.log2(p / HEDEF)))
        a = (uzak < .3 and q >= .93, uzak < .3, round(q, 2), -uzak)
        if iyi is None or a > iyi[0]: iyi = (a, w, t)
        if ilk == 7 and t >= 8 and iyi[0][0]: break
    w = iyi[1]; soundfile.write(f"parca/p{isim}.wav", w, hz)
    zaman[isim] = {"bas": ses.baslangiclar(soy, ses.hizala(w8, w, hz, soy), len(w) / hz), "sure": len(w) / hz, "tohum": iyi[2]}
json.dump(zaman, open(f"parca/zaman{'-' + sys.argv[4] if len(sys.argv) > 4 else ''}.json", "w")); print("BITTI")
