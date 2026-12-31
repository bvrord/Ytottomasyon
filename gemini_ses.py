"""Bir senaryoyu Gemini TTS ile, tek istekte bastan sona okur. Yayin yapmaz. Kullanim: gemini_ses.py <madde> <ses,ses>"""
import base64, json, os, pathlib, re, sys, time, wave
import requests
import ses, shorts
U = "https://generativelanguage.googleapis.com/v1beta"
H = {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}
YON = ("Read the Turkish transcript below exactly as written, in native Istanbul Turkish. "
       "You are a young Turkish man telling his best friend an unbelievable true story he just found out about. "
       "Sound like a real person, never like an announcer or an advert: playful, amazed, varied pitch, "
       "speed up when excited, drop your voice for secrets, tiny natural pauses before surprises. "
       "Brisk pace overall. The last sentence lands slowly, with disbelief.\n\nTranscript:\n")
s = next(h for h in json.load(open("hazir.json")) if h["madde"] == sys.argv[1])
ok = {shorts.sade(k): v for k, v in (s.get("okunuslar") or {}).items()}
metin = "\n".join(" ".join(ses.soylenis(k, ok) for k in x["metin"].split()) for x in s["sahneler"])
print(metin)
r = requests.get(U + "/models?pageSize=200", headers=H, timeout=60)
var = [m["name"].split("/")[1] for m in r.json().get("models", []) if "tts" in m["name"]]
print("MODELLER", r.status_code, var)
sira = [m for m in ("gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts") if m in var] or [m for m in var if "flash" in m]
pathlib.Path("cikti").mkdir(exist_ok=True)
for ad in sys.argv[2].split(","):
    bitti = False
    for model in sira:
        for deneme in range(3):
            r = requests.post(f"{U}/models/{model}:generateContent", headers=H, timeout=300, json={
                "contents": [{"parts": [{"text": YON + metin}]}],
                "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {
                    "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": ad}}}}})
            try:
                b = r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]
            except Exception:
                print(ad, model, r.status_code, r.text[:400].replace("\n", " "), flush=True)
                time.sleep(35); continue
            hz = int((re.search(r"rate=(\d+)", b["mimeType"]) or [0, 24000])[1])
            pcm = base64.b64decode(b["data"])
            with wave.open(f"cikti/{ad}.wav", "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(hz); w.writeframes(pcm)
            print("TAMAM", ad, model, b["mimeType"], f"{len(pcm)/2/hz:.1f} sn", flush=True)
            bitti = True; break
        if bitti: break
    time.sleep(22)
