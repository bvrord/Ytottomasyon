import json,subprocess,os
F=json.load(open('/home/claude/ytottomasyon/film/koy.json'))['satir'];os.makedirs('sesy',exist_ok=True)
T={33:.88,27:.90}
for s in F:
    n=s['no'];k=T.get(n,.93) if s['kim']=='N' else (.92 if s['kim']=='DENIZ' else 1.10 if n==17 else 1.0);J=json.load(open(f'ses/s{n:02d}.json'));assert len(J['bas'])==len(s['metin'].split()),(n,len(J['bas']))
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'ses/s{n:02d}.wav','-af',f'atempo={k}','-ar','48000','-ac','1','-c:a','pcm_s16le',f'sesy/s{n:02d}.wav'],check=True)
    json.dump({'bas':[x/k for x in J['bas']]},open(f'sesy/s{n:02d}.json','w'))
