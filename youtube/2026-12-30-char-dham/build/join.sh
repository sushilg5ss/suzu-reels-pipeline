cd /home/claude/cd; python3 -c "
from tl import *
open('seg/list.txt','w').write(''.join(f\"file '{n}.mp4'\n\" for n in ORDER))"
ffmpeg -v error -y -f concat -safe 0 -i seg/list.txt -c copy seg/v.mp4 && ffmpeg -v error -y -i seg/v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart -shortest char-dham-film.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of compact char-dham-film.mp4; ls -la char-dham-film.mp4
