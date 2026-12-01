#!/bin/zsh
# uso: genaudio.sh <archivo> <voice_id> <speech_rate> <texto>
set -e
cd "${0:A:h}"
f=$1; vid=$2; rate=$3; txt=$4
higgsfield generate create seed_audio --prompt "$txt" --voice_id $vid --voice_type preset --speech_rate $rate --format mp3 --sample_rate 44100 --wait --json > audio/raw/$f.json
url=$(python3 -c "import json;d=json.load(open('audio/raw/$f.json'));d=d[0] if isinstance(d,list) else d;print(d['result_url'])")
curl -sL "$url" -o audio/$f.mp3
echo "OK $f"
