#!/bin/bash
# bitir.sh <cikti adi> ; klasorde film.py ses2.wav altyazi.ass sahne.json
set -e; S=$(python3 -c "import json;print(json.load(open('sahne.json'))[-1])"); N=$(python3 -c "import math;print(math.floor($S*30))"); M=$((N/2)); E="-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p"
for p in "0 $M a" "$M $N b"; do set -- $p "$1"; (python3 film.py $1 $2 | ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - $E t$3.mp4 && mv t$3.mp4 p$3.mp4) & done; wait
printf "file pa.mp4\nfile pb.mp4\n" > l.txt
G=$(python3 -c "
import sys;sys.path.insert(0,'/home/claude/ytottomasyon');import shorts;print('%.1f'%shorts.ses_kazanci('ses2.wav'))")
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i ses2.wav -vf ass=altyazi.ass -af "volume=${G}dB,alimiter=limit=0.84:level=0,aresample=48000" -c:v libx264 -preset fast -crf 24 -maxrate 6M -bufsize 12M -profile:v high -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart yeni.mp4
