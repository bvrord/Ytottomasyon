# birles.sh : kare/pNN.mp4 + film.wav + altyazi -> film.mp4
set -e
python3 altyazi.py; ls kare/p*.mp4 | sort | sed "s/^/file '/;s/$/'/" > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy kare.mp4
python3 - <<'P'
import json,subprocess as s
n=int(s.check_output("ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 kare.mp4",shell=True));t=sum(json.load(open('zaman.json'))['sure']);print('kare',n,'beklenen',round(t*24));assert abs(n-t*24)<2
P
ls kare17/p*.mp4 | sort | sed "s/^/file '/;s/$/'/" > l17.txt; ffmpeg -v error -y -f concat -safe 0 -i l17.txt -c copy kare17.mp4
read A B <<< $(python3 -c "
import json;s=json.load(open('zaman.json'))['sure'];print(round(sum(s[:17])*24),round(sum(s[:18])*24))")
echo $A $B $(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 kare17.mp4)
ffmpeg -v error -y -i kare.mp4 -i film.wav -i kare17.mp4 -filter_complex "[0:v]split[x][y];[x]trim=end_frame=$A,setpts=PTS-STARTPTS[a];[y]trim=start_frame=$B,setpts=PTS-STARTPTS[c];[2:v]setpts=PTS-STARTPTS[b];[a][b][c]concat=n=3:v=1,fps=24,scale=1920:1080:flags=lanczos,ass=altyazi.ass[v]" -map "[v]" -map 1:a -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -af loudnorm=I=-14.5:TP=-1.2:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart film.mp4
ls -la film.mp4; ffprobe -v error -show_entries format=duration,bit_rate -of csv=p=0 film.mp4
