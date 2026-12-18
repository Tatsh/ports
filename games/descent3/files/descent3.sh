#!/bin/sh
# Descent 3 reads the game data and the engine's own files from one directory, which it also uses
# for saves and settings. Link the engine files into it and run the game from there.
d="${DESCENT3_DIR:-${HOME}/Library/Application Support/Descent3}"
engine="@PREFIX@/libexec/descent3/Descent3.app/Contents/MacOS"
mkdir -p "${d}/custom" || exit 1
for f in d3-osx.hog netgames online; do
    ln -sfn "${engine}/${f}" "${d}/${f}" || exit 1
done
exec "${engine}/Descent3" -setdir "${d}" "$@"
