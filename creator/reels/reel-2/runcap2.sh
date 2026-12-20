#!/bin/zsh
# resumable full capture: restarts from the last frame if Chrome stalls
cd "$(dirname "$0")"; D=frames/site2; N=1990; mkdir -p $D
for try in 1 2 3 4 5 6; do
  have=$(ls $D 2>/dev/null | wc -l | tr -d ' '); [ $have -ge $N ] && { echo "complete $have"; exit 0; }
  last=$(ls $D 2>/dev/null | tail -1 | sed 's/f0*\([0-9]*\).jpg/\1/'); node cap.mjs $D 1 ${last:-0}; pkill -f "remote-debugging-port=9431" 2>/dev/null; sleep 1
done; echo "gave up at $(ls $D | wc -l)"
