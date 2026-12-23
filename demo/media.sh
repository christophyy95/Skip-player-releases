#!/bin/bash
# Makes the 42-minute pretend episode that the pictures are taken from: media.sh ART OUT
set -euo pipefail
ART=$(realpath "$1"); mkdir -p "$2"; cd "$2"
FF="ffmpeg -y -loglevel error -nostdin"
clip() { # name, picture: ten seconds of slow drift
  $FF -loop 1 -framerate 24 -i "$ART/$2.jpg" -vf "zoompan=z='1.04+0.0002*on':x='(iw-iw/zoom)*(0.3+on/800)':y='(ih-ih/zoom)/2':d=1:s=1280x720:fps=24,format=yuv420p" \
    -t 10 -c:v libx264 -preset veryfast -crf 19 -g 24 -video_track_timescale 12288 "$1.mp4"
}
clip recap hm2-wide & clip open hm3-wide & clip card hollowmere-card & wait
clip one hm1-wide & clip two hm5-wide & clip end hm6-wide & clip match live-wide & wait
add() { for ((i = 0; i < $2; i++)); do echo "file '$1.mp4'"; done; }
{ add recap 4; add open 2; add card 4; add one 120; add two 114; add end 8; } > list.txt     # 2520 seconds
cat > chapters.txt <<'C'
;FFMETADATA1
C
part() { printf '[CHAPTER]\nTIMEBASE=1/1\nSTART=%s\nEND=%s\ntitle=%s\n' "$1" "$2" "$3" >> chapters.txt; }
part 0 40 "Previously on"; part 40 60 "Cold open"; part 60 100 "Intro"; part 100 1300 "The boathouse"; part 1300 2440 "The bell"; part 2440 2520 "End credits"
LINES=("There's a light on the water again." "Nobody has rowed out there since the flood." "Then who's ringing the bell?" "Keep your voice down. It carries.")
for ((i = 0; i < 400; i++)); do
  t=$((102 + i * 6)); e=$((t + 4)); [ $e -lt 2440 ] || break
  printf '%d\n00:%02d:%02d,000 --> 00:%02d:%02d,500\n%s\n\n' $((i + 1)) $((t / 60)) $((t % 60)) $((e / 60)) $((e % 60)) "${LINES[$((i % 4))]}"
done > en.srt
$FF -f concat -i list.txt -f lavfi -i anullsrc=r=48000:cl=stereo -i en.srt -i chapters.txt -map_metadata 3 -map 0:v -map 1:a -map 2 \
  -c:v copy -c:a aac -b:a 64k -c:s srt -t 2520 -metadata:s:a:0 language=eng -metadata:s:s:0 language=eng episode.mkv
# The live channel: ten minutes of the match
{ add match 60; } > match.txt
$FF -f concat -i match.txt -f lavfi -i anullsrc=r=48000:cl=stereo -map 0:v -map 1:a -c:v copy -c:a aac -b:a 64k -t 600 -f hls -hls_time 10 -hls_playlist_type vod match.m3u8
ls -la episode.mkv match.m3u8
