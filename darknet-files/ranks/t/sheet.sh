# contact sheet: sheet.sh video out.jpg count cols width
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $1); ffmpeg -v error -y -i $1 -vf "fps=$3/$d,scale=$5:-2,tile=$4x$(( ($3+$4-1)/$4 ))" -frames:v 1 -q:v 3 $2
