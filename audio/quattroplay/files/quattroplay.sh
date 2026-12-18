#!/bin/sh
# QuattroPlay reads quattroplay.ini, font.bmp, ini/ and roms/ from the current directory, so run it
# from a writable per-user directory with the read-only files linked in. Put MAME-style ROM sets
# (unzipped, one directory per game) under roms/ there.
d="${HOME}/Library/Application Support/QuattroPlay"
mkdir -p "${d}/roms" || exit 1
for f in font.bmp ini; do
    [ -e "${d}/${f}" ] || ln -s "@DATADIR@/${f}" "${d}/${f}" || exit 1
done
cd "${d}" || exit 1
exec "@DATADIR@/QuattroPlay" "$@"
