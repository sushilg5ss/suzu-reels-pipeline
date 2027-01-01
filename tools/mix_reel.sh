#!/usr/bin/env bash
# Code-animated reel finisher (1 Jan 2027). usage: tools/mix_reel.sh episodes/<ep> "cut1 cut2 ..."
# Needs in the episode folder: video.mp4 (HyperFrames render, no sound), vo.mp3, cover.jpg (1080x1920).
# Makes reel.mp4 = 0.4 s cover pre-roll + video, VO + looped music bed + whoosh on each cut, about -14 LUFS.
set -euo pipefail
EP="$(realpath "$1")"; CUTS="${2:-}"; A="$(dirname "$(realpath "$0")")/../assets"; cd "$EP"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4); T=$(python3 -c "print($D+0.4)")
ffmpeg -y -v error -loop 1 -framerate 30 -i cover.jpg -t 0.4 -vf format=yuv420p -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -r 30 _pre.mp4
ffmpeg -y -v error -i video.mp4 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -r 30 -an _body.mp4
printf "file _pre.mp4\nfile _body.mp4\n" > _cat.txt; ffmpeg -y -v error -f concat -safe 0 -i _cat.txt -c copy _v.mp4
IN=""; F=""; L=""; n=2
for c in $CUTS; do ms=$(python3 -c "print(int(($c+0.25)*1000))"); IN="$IN -i $A/sfx/whoosh.mp3"; F="$F[$n:a]volume=0.35,adelay=${ms}|${ms}[w$n];"; L="$L[w$n]"; n=$((n+1)); done
FO=$(python3 -c "print($T-1.5)")
ffmpeg -y -v error -i vo.mp3 -stream_loop -1 -i $A/music/travel_upbeat.mp3 $IN -filter_complex \
 "[0:a]adelay=400|400[vo];[1:a]atrim=0:$T,volume=0.09,afade=t=out:st=$FO:d=1.5[mu];${F}[vo][mu]${L}amix=inputs=$n:normalize=0:duration=first[m];[m]apad=whole_dur=$T,loudnorm=I=-14:TP=-1.5:LRA=11,volume=1.8dB,alimiter=limit=0.89[out]" \
 -map "[out]" -ar 48000 -c:a aac -b:a 192k _mix.m4a
ffmpeg -y -v error -i _v.mp4 -i _mix.m4a -map 0:v -map 1:a -c:v copy -c:a copy -shortest -movflags +faststart reel.mp4
rm -f _pre.mp4 _body.mp4 _cat.txt _v.mp4 _mix.m4a
ffmpeg -i reel.mp4 -af ebur128 -f null - 2>&1 | grep -A1 "Integrated" | tail -1
