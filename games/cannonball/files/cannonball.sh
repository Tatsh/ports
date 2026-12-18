#!/bin/sh
# Cannonball reads config.xml, res/ and roms/ from, and saves scores to, the current directory.
d="${HOME}/Library/Application Support/cannonball"
mkdir -p "${d}/roms" || exit 1
[ -e "${d}/config.xml" ] || cp "@PREFIX@/share/cannonball/config.xml" "${d}/config.xml" || exit 1
ln -sfn "@PREFIX@/share/cannonball/res" "${d}/res" || exit 1
cd "${d}" || exit 1
exec "@PREFIX@/libexec/cannonball/cannonball" "$@"
