#!/bin/zsh
# usage: runsite.sh sun|hero <N>   reruns from the last good frame if headless Chrome stalls
mode=$1; N=$2; dir=frames/$mode; mkdir -p $dir
for try in 1 2 3 4 5 6 7 8 9 10 11 12; do
  have=$(ls $dir | wc -l | tr -d ' ')
  if [ "$have" -ge "$N" ]; then echo "complete $mode $have"; exit 0; fi
  echo "try $try from $have"; node site.mjs $mode $dir 1 $have; pkill -f "remote-debugging-port=939" 2>/dev/null; sleep 1
done
