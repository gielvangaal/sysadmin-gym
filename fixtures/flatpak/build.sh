#!/usr/bin/env bash
# Build tiny local install/remove fixtures; no download or runtime execution needed.
set -euo pipefail
umask 022
repo=/opt/gym-flatpak-repo
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
arch=$(flatpak --default-arch)
mkdir -p "$repo" "$work/runtime/files" "$work/runtime/usr"
printf '[Runtime]\nname=org.gym.Platform\nruntime=org.gym.Platform/%s/stable\nsdk=org.gym.Platform/%s/stable\n' "$arch" "$arch" > "$work/runtime/metadata"
printf 'Local training runtime, for installation practice only.\n' > "$work/runtime/usr/README"
flatpak build-export --runtime --no-update-summary "$repo" "$work/runtime" stable
for app in Calculator Notes; do
    dir="$work/$app"
    mkdir -p "$dir/files/bin" "$dir/export"
    printf '[Application]\nname=org.gym.%s\nruntime=org.gym.Platform/%s/stable\nsdk=org.gym.Platform/%s/stable\ncommand=gym-app\n' "$app" "$arch" "$arch" > "$dir/metadata"
    printf '#!/bin/sh\nexit 0\n' > "$dir/files/bin/gym-app"
    chmod 755 "$dir/files/bin/gym-app"
    flatpak build-export "$repo" "$dir" stable
done
