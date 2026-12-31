set -euo pipefail
AD=$1; B=$(find arac -type f \( -name sd-cli -o -name sd \) | head -1); chmod +x "$B"
bul(){ curl -sfL "https://huggingface.co/api/models/$1/tree/main?recursive=true" | jq -r '.[].path' | grep -iE "$2" | head -1; }
al(){ curl -fL --retry 4 -sS -o "$3" "https://huggingface.co/$1/resolve/main/$2"; }
D=$(bul leejet/Z-Image-Turbo-GGUF '(Q5_0|Q4_K|Q4_0).*\.gguf$'); L=$(bul unsloth/Qwen3-4B-GGUF 'Q4_K_M\.gguf'); echo "$D $L"
al leejet/Z-Image-Turbo-GGUF "$D" d.gguf & al unsloth/Qwen3-4B-GGUF "$L" l.gguf & al Comfy-Org/z_image_turbo split_files/vae/ae.safetensors v.safetensors; wait; ls -lh d.gguf l.gguf v.safetensors
U="Photorealistic vertical portrait photo of a fictional 62-year-old craftsman with a tanned friendly weathered face, short salt-and-pepper hair under a faded olive green baseball cap without any logo, thick grey moustache with clean-shaven chin and cheeks, wearing a dark brown canvas work apron over a cream henley shirt. Shot on 50mm lens, natural skin texture, soft natural light."
P=$(jq -r --arg a "$AD" '.gorseller[$a]' sahneler.json); P="${P/USTA/$U}"; mkdir -p cikti
"$B" --diffusion-model d.gguf --llm l.gguf --vae v.safetensors -p "$P" --cfg-scale 1.0 --steps 8 -W 480 -H 848 --attn-type off,diffusion=flash --vae-tiling -s 42 -t 4 -o "cikti/k-$AD.png"
