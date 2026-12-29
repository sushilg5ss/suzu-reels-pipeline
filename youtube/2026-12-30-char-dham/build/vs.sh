# vs.sh N OUT step : contact sheet from a finished part
ffmpeg -v error -y -i seg/$1.mp4 -vf "fps=1/$3,scale=480:-1,tile=5x4" -frames:v 1 $2
