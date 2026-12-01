#!/bin/zsh
# uso: gen.sh <nombre> <aspect> <refs...>   (prompt en prompts/<nombre>.txt; se antepone prompts/_style.txt)
set -e
cd "${0:A:h}"
name=$1; ar=$2; shift 2
args=()
for r in "$@"; do args+=(--image "$r"); done
prompt="$(cat prompts/_style.txt)$(cat prompts/$name.txt)"
higgsfield generate create gpt_image_2 --prompt "$prompt" --aspect_ratio $ar --quality medium --resolution 2k $args --wait --json > img/originales/$name.json
url=$(python3 -c "import json,sys;d=json.load(open('img/originales/$name.json'));d=d[0] if isinstance(d,list) else d;print(d['result_url'])")
curl -sL "$url" -o img/originales/$name.png
sips -s format jpeg -s formatOptions 92 img/originales/$name.png --out img/originales/$name.jpg >/dev/null && rm img/originales/$name.png
ffmpeg -loglevel error -y -i img/originales/$name.jpg -vf "scale='min(1600,iw)':-2,format=gray" -q:v 4 img/$name.jpg
echo "OK $name"
