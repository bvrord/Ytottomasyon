# YouTube Shorts otomasyonu

Her gün 09:17, 13:17, 17:17 ve 21:17'de (Türkiye) bir Short üretir. Bilgisayar gerekmez, her şey GitHub Actions'ta çalışır.

Trend analizi → senaryo + SEO → Türkçe ses → stok görüntü + altyazı → hazır video

## Kurulum

1. Şu üç ücretsiz anahtarı al. Hiçbirine kart ekleme:
   - **Groq**: console.groq.com/keys → Create API Key
   - **Pixabay**: pixabay.com/api/docs (üye olunca anahtar sayfada görünür)
   - **YouTube**: console.cloud.google.com → yeni proje → "YouTube Data API v3" etkinleştir → Credentials → API key
2. Depoda **Settings → Secrets and variables → Actions → New repository secret** ile ekle:
   `GROQ_API_KEY`, `PIXABAY_API_KEY`, `YOUTUBE_API_KEY`
3. **Actions → Shorts uret → Run workflow** ile çalıştır. İstersen konu yaz.
4. Bitince depo ana sayfasındaki **Releases** bölümünden `short.mp4` dosyasını indir. Başlık, açıklama ve etiketler aynı sayfada kopyalanmaya hazır.

Anahtarları asla dosyalara veya sohbete yazma; yalnızca Secrets bölümüne ekle.

## Dosyalar

| Dosya | Depodaki yeri |
|---|---|
| `shorts.py`, `ses.py` | ana klasör |
| `ayarlar.json` | ana klasör |
| `shorts.yml` | `.github/workflows/shorts.yml` |

## Ayarlar (`ayarlar.json`)

- `nis`, `arama_kelimeleri`: kanalın konusu
- `kanal_id`: UC ile başlayan kanal kimliğin. Eklersen kendi videolarının sonuçları yeni senaryolara yansır.
- `ses_tohumu`: `null` varsayılan ses, `7` ve `21` diğer sesler
- Fon müziği istersen kullanım hakkı sende olan bir dosyayı `muzik.mp3` adıyla ana klasöre koy.

## Otomatik yükleme

Videolar zernio.com üzerinden YouTube'da herkese açık yayınlanır. Kanalını Zernio'ya bağla ve
`ZERNIO_API_KEY` secret'ını ekle. Anahtar yoksa video yalnızca Releases sayfasına düşer.
Kaynakta bulunmayan sayı içeren veya sesi bozuk okunan videolar otomatik yayınlanmaz.
Durdurmak için `ayarlar.json` içinde `otomatik_yukle` değerini `false` yap.
