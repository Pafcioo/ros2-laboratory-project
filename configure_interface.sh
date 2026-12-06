#!/bin/bash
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

if [ -e /dev/video0 ]; then
    export CAMERA_DEVICE="/dev/video0:/dev/video0"
else
    # Fallback na /dev/null, żeby składnia docker-compose się nie wysypała, gdy nie ma kamerki
    export CAMERA_DEVICE="/dev/null:/dev/null"
fi

# Eksport zmiennych dla docker-compose.yml
export USER_UID=$(id -u)
export USER_GID=$(id -g)
export RENDER_GID=$(getent group render | cut -d: -f3)