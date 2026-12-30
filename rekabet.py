"""Sadece okur: konularin Turkce YouTube'da kac kez islendigini sayar."""
import re, shorts
K = """Harrison Okene|batan gemide 60 saat hava boşluğu aşçı kurtuldu|okene,batan gemi,hava boşluğu,denizin dibinde
Mauro Prosperi|mauro prosperi çölde kaybolan maratoncu|prosperi,çölde,sahra
Slava Kurilov|slava kurilov gemiden atlayıp yüzerek kaçtı|kurilov,yüzerek
BA 5390|pilotun camdan dışarı fırladığı uçak 5390|5390,camdan,pilot
Alvarenga|438 gün okyanusta kaybolan balıkçı|438,alvarenga
Bugorski|kafasını parçacık hızlandırıcıya sokan adam|bugorski,hızlandırıcı
Ada Blackjack|ada blackjack kutup adası|blackjack
Peter Skyllberg|arabada karda 2 ay mahsur kalan adam|karda,skyllberg
Tham Luang|mağarada mahsur kalan tayland çocuklar|tayland,mağara
Aron Lee|paraşütü açılmayan ve kurtulan adam|paraşüt""".splitlines()
son = []
for satir in K:
    ad, q, anahtar = satir.split("|")
    try:
        d = shorts.yt("search", part="snippet", q=q, type="video", relevanceLanguage="tr", regionCode="TR", maxResults=50)
        kim = [x["id"]["videoId"] for x in d["items"]]
        v = shorts.yt("videos", part="snippet,statistics", id=",".join(kim))["items"] if kim else []
    except Exception as e:
        print("REKABET", ad, "HATA", str(e)[:120]); continue
    uy = []
    for x in v:
        b, a = x["snippet"]["title"], x["snippet"].get("description", "")
        tr = x["snippet"].get("defaultAudioLanguage", x["snippet"].get("defaultLanguage", ""))[:2] == "tr" or re.search("[ğışİĞŞ]", b + a[:300])
        if tr and any(k in (b.replace("I", "ı").replace("İ", "i") + " " + b).lower() for k in anahtar.split(",")):
            uy.append((int(x["statistics"].get("viewCount", 0)), b))
    uy.sort(reverse=True)
    son.append((sum(i for i, _ in uy), len(uy), ad, uy[:3]))
for t, n, ad, u in sorted(son):
    print("REKABET", ad, "|", n, "video |", t, "izlenme |", " ## ".join(f"{i} {b[:60]}" for i, b in u))
