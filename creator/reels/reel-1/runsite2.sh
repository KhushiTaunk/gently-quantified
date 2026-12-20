#!/bin/zsh
# resumable full capture: ./runsite2.sh ride|sun|hero
M=$1; D=frames2/$M; N=$(case $M in ride) echo 213;; sun) echo 276;; hero) echo 195;; esac); mkdir -p $D
for try in 1 2 3 4 5 6 7 8; do
  have=$(ls $D | wc -l | tr -d ' '); [ $have -ge $N ] && { echo "$M complete"; exit 0; }
  last=$(ls $D | tail -1 | sed 's/f0*\([0-9]*\).jpg/\1/'); from=$(( ${last:-0} ))
  node site2.mjs $M $D 1 $from; pkill -f "remote-debugging-port=$(case $M in ride) echo 9411;; sun) echo 9412;; hero) echo 9413;; esac)" 2>/dev/null; sleep 1
done
