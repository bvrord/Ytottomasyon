"""Kilic Payi: sira.json'daki ilk yayinlanmamis videoyu gunde bir kez, 18:00'de (TR) Zernio ile YouTube'a yukler.
Yeni bolum: videolar/<ad>/short.mp4 + yayin.json ekle, adini sira.json'un sonuna yaz."""
import datetime as dt, json, os, pathlib, re, subprocess, sys, time
import requests

KOK = pathlib.Path(__file__).parent
API, DEPO = "https://api.zernio.com/v2/", os.environ.get("GITHUB_REPOSITORY", "")
TR = dt.timezone(dt.timedelta(hours=3))
SAAT, HAZIRLIK_DK, SON = 18, 110, (21, 30)


def oku(ad):
    return json.loads((KOK / ad).read_text(encoding="utf-8"))


def zernio(metot, yol, **kw):
    b = {"Authorization": "Bearer " + os.environ["ZERNIO_API_KEY"], **kw.pop("headers", {})}
    for d in range(4):
        try:
            r = requests.request(metot, API + yol, headers=b, timeout=90, **kw)
            if r.status_code != 429 and r.status_code < 500:
                break
        except requests.RequestException:
            if d == 3:
                raise
        time.sleep(10 * (d + 1))
    if not r.ok:
        sys.exit(f"Zernio {yol}: {r.status_code} {r.text[:400]}")
    return r.json()


def ad(x):
    m = " ".join(str(v) for k, v in x.items() if isinstance(v, str) and "name" in k.lower() or k in ("handle", "profileUrl"))
    return re.sub(r"[^a-z0-9]", "", m.replace("İ", "i").lower().translate(str.maketrans("ıçğöşü", "icgosu")))


def youtube_hesaplari():
    h = zernio("GET", "accounts")
    return [x for x in (h.get("accounts") or h.get("data") or h.get("items") or []) if x.get("platform") == "youtube"]


def siradaki(sira, gecmis, simdi):
    """Bugun yayin yapilmadiysa ve saat yaklastiysa siradaki klasor, yoksa None."""
    bas = simdi.replace(hour=SAAT, minute=0, second=0, microsecond=0)
    if any(g["tarih"] == simdi.date().isoformat() for g in gecmis):
        return None
    if simdi < bas - dt.timedelta(minutes=HAZIRLIK_DK) or (simdi.hour, simdi.minute) > SON:
        return None
    cikan = {g["video"] for g in gecmis}
    return next((k for k in sira if k not in cikan), None)


def kapak_koy(kimlik, v, etiket):
    """Kapak varsa yayindan sonra eklenir; olmazsa video yine yayinda kalir."""
    if not (KOK / f"videolar/{v}/kapak.jpg").exists():
        return "yok"
    for d in range(4):
        try:
            r = requests.post(API.replace("/v2/", "/v1/") + f"posts/{kimlik}/update-metadata", timeout=90,
                              headers={"Authorization": "Bearer " + os.environ["ZERNIO_API_KEY"]},
                              json={"platform": "youtube", "thumbnailUrl": f"https://github.com/{DEPO}/releases/download/{etiket}/kapak.jpg"})
            if r.ok:
                return "eklendi"
            print("::warning::Kapak eklenemedi:", r.status_code, r.text[:300])
        except requests.RequestException as e:
            print("::warning::Kapak eklenemedi:", type(e).__name__)
        time.sleep(30 * (d + 1))
    return "eklenemedi"


def git(*a):
    return subprocess.run(["git", *a], cwd=KOK, check=True)


def main():
    if os.environ.get("MOD") == "kontrol":
        for x in youtube_hesaplari():
            print("HESAP", ad(x), "| kilic payi:", "kilicpayi" in ad(x), "| perde60:", "perde60" in ad(x))
        return
    simdi = dt.datetime.now(TR)
    sira, gecmis = oku("sira.json"), oku("gecmis.json")
    v = siradaki(sira, gecmis, simdi)
    if not v:
        print("Zamani gelen video yok. Sirada kalan:", len(set(sira) - {g["video"] for g in gecmis}))
        return
    hesap = [x for x in youtube_hesaplari() if "kilicpayi" in ad(x)]
    if len(hesap) != 1:
        print(f"::warning::Kilic Payi Zernio'da bulunamadi ({len(hesap)}); kanal baglaninca yeniden denenir.")
        return
    y, etiket = oku(f"videolar/{v}/yayin.json"), f"kilic-{v}"
    if subprocess.run(["gh", "release", "view", etiket], cwd=KOK, capture_output=True).returncode:
        subprocess.run(["gh", "release", "create", etiket, *(f"videolar/{v}/{x}" for x in ("short.mp4", "kapak.jpg") if (KOK / f"videolar/{v}/{x}").exists()), "--target", "kilic-payi", "--latest=false",
                        "--title", f"Kilic Payi: {v}", "--notes", "Kilic Payi videosu"], cwd=KOK, check=True)
    kalan = (simdi.replace(hour=SAAT, minute=0, second=0, microsecond=0) - dt.datetime.now(TR)).total_seconds()
    if kalan > 0:
        print(f"{v} hazir, 18:00'e {kalan / 60:.0f} dakika var", flush=True)
        time.sleep(kalan)
    p = zernio("POST", "posts", headers={"Idempotency-Key": etiket}, json={
        "content": y["aciklama"], "tags": y["etiketler"], "publishNow": True,
        "mediaItems": [{"type": "video", "url": f"https://github.com/{DEPO}/releases/download/{etiket}/short.mp4"}],
        "platforms": [{"platform": "youtube", "accountId": hesap[0].get("id") or hesap[0]["_id"],
                       "platformOptions": {"title": y["baslik"], "visibility": "public", "madeForKids": False,
                                           "containsSyntheticMedia": True, "categoryId": "27", "defaultLanguage": "tr"}}]})
    p = p.get("post") or p
    kimlik = p.get("id") or p["_id"]
    for _ in range(40):
        if p.get("status") in ("published", "partial", "failed"):
            break
        time.sleep(15)
        p = zernio("GET", f"posts/{kimlik}")
        p = p.get("post") or p
    o = (p.get("platforms") or [{}])[0]
    durum = p.get("status")
    kapak = kapak_koy(kimlik, v, etiket) if durum == "published" else "yok"
    # sonuc ne olursa olsun yazilir: ayni video ikinci kez gonderilmez
    gecmis.append({"tarih": dt.datetime.now(TR).date().isoformat(), "video": v, "durum": durum, "kapak": kapak, "link": o.get("platformPostUrl")})
    (KOK / "gecmis.json").write_text(json.dumps(gecmis, ensure_ascii=False, indent=1), encoding="utf-8")
    git("config", "user.name", "shorts-bot"); git("config", "user.email", "shorts-bot@users.noreply.github.com")
    git("add", "gecmis.json"); git("commit", "-qm", f"Yayin: {v} ({durum})")
    git("pull", "-q", "--rebase", "origin", "kilic-payi"); git("push", "-q", "origin", "HEAD:kilic-payi")
    if durum != "published":
        sys.exit(f"Yayin tamamlanmadi: {durum} {json.dumps(o.get('error'), ensure_ascii=False)}")
    print("::notice::YouTube'da yayinda:", o.get("platformPostUrl"))


if __name__ == "__main__":
    main()
