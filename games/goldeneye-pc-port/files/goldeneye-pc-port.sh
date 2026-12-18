#!/bin/sh
# The game keeps the ROM, saves, settings and the assets it converts on first start in data/ under
# the current directory.
d="${HOME}/Library/Application Support/goldeneye-pc-port"
mkdir -p "${d}/data" || exit 1
cd "${d}" || exit 1
exec "@PREFIX@/libexec/goldeneye-pc-port/@BIN@" "$@"
