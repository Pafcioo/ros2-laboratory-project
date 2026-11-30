#!/bin/bash
set -e

xhost +SI:localuser:$(id -un)

XAUTH=/tmp/.docker.xauth
if [ ! -f "$XAUTH" ]; then
    xauth_list=$(xauth nlist :0 | sed -e 's/^..../ffff/')
    if [ -n "$xauth_list" ]; then
        echo "$xauth_list" | xauth -f "$XAUTH" nmerge -
    else
        touch "$XAUTH"
    fi
    chmod a+r "$XAUTH"
fi

# Eksport zmiennych dla docker-compose.yml
export USER_UID=$(id -u)
export USER_GID=$(id -g)
export RENDER_GID=$(getent group render | cut -d: -f3)

# Uruchomienie serwisu w trybie interaktywnym (--rm usuwa kontener po wyjściu)
docker compose -f .devcontainer/docker-compose.yml -f .devcontainer/docker-compose.nvidia.yml up -d