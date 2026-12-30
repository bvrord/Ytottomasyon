"""Sadece okur: konularin Turkce YouTube'da kac kez islendigini sayar."""
import re, shorts
K = """Gävle goat|gavle keçisi|gavle,gävle,keçi
Year 2000 problem|2000 yılı sorunu y2k|y2k,2000
Stanislav Petrov|stanislav petrov nükleer savaş|petrov
Gimli Glider|yakıtı biten uçak gimli|gimli,yakıt
D. B. Cooper|db cooper uçaktan atlayan adam|cooper
Antwerp|antwerp elmas soygunu|elmas,antwerp,anvers
Alcatraz|alcatraz kaçış|alcatraz,alkatraz
Carlos Kaiser|carlos kaiser futbolcu|kaiser
Poon Lim|poon lim okyanus 133 gün|poon,133
Pepsi|pepsi savaş uçağı|pepsi
Lustig|eyfel kulesini satan adam|eyfel,eiffel,lustig
Mechanical Turk|satranç oynayan türk robot|satranç,türk
Cicada 3301|cicada 3301|cicada
Max Headroom|max headroom yayın korsanı|headroom,yayın
Mona Lisa|mona lisa nasıl çalındı|mona
Lake Peigneur|peigneur gölü yok oldu|peigneur,göl
Kola|dünyanın en derin deliği kola|kola,derin
Wow|wow sinyali uzay|wow
Bradbury|steven bradbury altın madalya|bradbury,madalya,paten
Kanakuri|54 yıl süren maraton kanakuri|kanakuri,maraton
Inky|akvaryumdan kaçan ahtapot inky|ahtapot,inky
Atari|atari et oyunu çöle gömüldü|atari,çöl
Emu War|emu savaşı avustralya|emu
Hoover|hoover bedava uçak bileti süpürge|hoover,süpürge
Agloe|agloe hayali kasaba harita|agloe,harita
Pickles|dünya kupasını bulan köpek pickles|pickles,köpek
Wojtek|ayı asker wojtek|wojtek,ayı
I Am Rich|i am rich uygulaması 1000 dolar|rich,uygulama
Michael Larson|michael larson yarışma hile press your luck|larson,yarışma
Balon kacisi|balonla doğu almanyadan kaçış 1979|balon
Larry Walters|balonlu sandalye larry walters|walters,balon,sandalye
Mathias Rust|mathias rust kızıl meydan uçak|rust,kızıl meydan
Demara|ferdinand demara sahte doktor|demara,sahte
1904 maraton|1904 olimpiyat maratonu|1904,maraton
Fortaleza|fortaleza banka soygunu tünel|fortaleza,tünel
Timothy Dexter|timothy dexter şanslı zengin|dexter""".splitlines()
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
