#!/bin/zsh
# resumable: ./runsite3.sh ride|hero
M=$1; D=frames4/$M; N=$(case $M in ride) echo 104;; hero) echo 195;; esac); P=$(case $M in ride) echo 9411;; hero) echo 9413;; esac); mkdir -p $D
for try in 1 2 3 4 5 6 7 8; do
  have=$(ls $D/f*.jpg 2>/dev/null | wc -l | tr -d ' '); [ $have -ge $N ] && { echo "$M complete"; exit 0; }
  last=$(ls $D/f*.jpg 2>/dev/null | tail -1 | sed 's/.*f0*\([0-9]*\).jpg/\1/'); node site3.mjs $M $D 1 ${last:-0}; pkill -f "remote-debugging-port=$P" 2>/dev/null; sleep 1
done
