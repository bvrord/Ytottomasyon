# YouTube Shorts otomasyonu

Her gün 12:17'de (Türkiye) bir Short üretir. Bilgisayar gerekmez, her şey GitHub Actions'ta çalışır.

Trend analizi → senaryo + SEO → Türkçe ses → stok görüntü + altyazı → hazır video

## Kurulum

1. Şu üç ücretsiz anahtarı al. Hiçbirine kart ekleme:
   - **Gemini**: aistudio.google.com → Get API key
   - **Pixabay**: pixabay.com/api/docs (üye olunca anahtar sayfada görünür)
   - **YouTube**: console.cloud.google.com → yeni proje → "YouTube Data API v3" etkinleştir → Credentials → API key
2. Depoda **Settings → Secrets and variables → Actions → New repository secret** ile ekle:
   `GEMINI_API_KEY`, `PIXABAY_API_KEY`, `YOUTUBE_API_KEY`
3. **Actions → Shorts uret → Run workflow** ile çalıştır. İstersen konu yaz.
4. Bitince depo ana sayfasındaki **Releases** bölümünden `short.mp4` dosyasını indir. Başlık, açıklama ve etiketler aynı sayfada kopyalanmaya hazır.

Anahtarları asla dosyalara veya sohbete yazma; yalnızca Secrets bölümüne ekle.

## Dosyalar

| Dosya | Depodaki yeri |
|---|---|
| `shorts.py` | ana klasör |
| `ayarlar.json` | ana klasör |
| `shorts.yml` | `.github/workflows/shorts.yml` |

## Ayarlar (`ayarlar.json`)

- `nis`, `arama_kelimeleri`: kanalın konusu
- `kanal_id`: UC ile başlayan kanal kimliğin. Eklersen kendi videolarının sonuçları yeni senaryolara yansır.
- `ses`: Charon (bilgilendirici), Kore (net), Sulafat (sıcak), Puck (neşeli), Gacrux (olgun)
- `ses_tarzi`: sese verilen yönetmen notu
- Fon müziği istersen kullanım hakkı sende olan bir dosyayı `muzik.mp3` adıyla ana klasöre koy.

## Otomatik yükleme (varsayılan: kapalı)

Kod hazır, fakat YouTube, denetimden geçmemiş API projelerinin yüklediği videoları gizliye kilitler.
Bu yüzden önce YouTube API uyumluluk denetimine başvurup onay almak gerekir. Onay garanti değildir.
Onaydan sonra `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` secret'larını ekle,
`otomatik_yukle` değerini `true`, `yukleme_gizliligi` değerini `public` yap.
