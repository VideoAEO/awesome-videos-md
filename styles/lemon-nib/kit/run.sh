#!/bin/bash
# Renders every scene to 12 pictures a second (about 20 s on 4 cores). Usage: run.sh <frames dir> [scene ...]
cd "$(dirname "$0")"; O=${1:-frames}; shift; declare -A D=([wait]=5 [count]=4.5 [loom]=4 [split]=5.5 [jolt]=3.75 [sketch]=6 [snake]=5.25 [end]=4.25)
S=${@:-wait count loom split jolt sketch snake end}
for s in $S; do echo $s ${D[$s]}; done | xargs -P4 -L1 bash -c 'rm -rf '$O'/$0; python3 snap.py "scene.html#$0" '$O'/$0 0:$1:12'
