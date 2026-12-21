#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ ! -f Claudia/spritesheet.webp ]; then
    echo "Missing Claudia/spritesheet.webp. See README.md for build instructions." >&2
    exit 1
fi
target="${CODEX_HOME:-$HOME/.codex}/pets/Claudia"
mkdir -p "$target"
cp Claudia/pet.json Claudia/spritesheet.webp "$target/"
printf 'Installed Claudia in %s\n' "$target"
