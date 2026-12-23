python3 score.py ch08 & 
for i in 1 2 3 4 5 6 7 8 9;do echo ch0$i;done | xargs -P2 -n1 bash enc.sh; wait; echo finished
