#!/bin/sh
# The game keeps its config, saves, mods and rom.cfg beside its executable, so run a per-user copy.
d="${HOME}/Library/Application Support/contrarecomp"
mkdir -p "${d}" || exit 1
if ! cmp -s "@PREFIX@/libexec/contrarecomp/contrarecomp" "${d}/contrarecomp"; then
    cp -f "@PREFIX@/libexec/contrarecomp/contrarecomp" "${d}/contrarecomp" || exit 1
fi
ln -sfn "@PREFIX@/share/contrarecomp/assets" "${d}/assets" || exit 1
[ -e "${d}/rom.cfg" ] || echo "@PREFIX@/share/contrarecomp/contra.nes" > "${d}/rom.cfg"
exec "${d}/contrarecomp" "$@"
