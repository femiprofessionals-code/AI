cd "$(dirname "$0")"; mkdir -p out/seg; N=$(python3 -c "from shots import END;print(round(END*24))")
for k in 0 1 2 3;do python3 cut.py $((N*k/4)) $((N*(k+1)/4)) out/seg/$k.mp4 2>/dev/null & done; wait; bash finish.sh
