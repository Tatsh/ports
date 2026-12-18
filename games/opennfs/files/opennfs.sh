#!/bin/sh
# OpenNFS reads ../resources and ../shaders relative to the working directory, and writes its
# caches and logs there.
dir="${HOME}/Library/Application Support/OpenNFS"
mkdir -p "${dir}/bin" "${dir}/resources" || exit 1
ln -sfn "@PREFIX@/share/opennfs/shaders" "${dir}/shaders" || exit 1
for entry in "@PREFIX@/share/opennfs/resources/"*; do
    ln -sfn "${entry}" "${dir}/resources/${entry##*/}" || exit 1
done
cd "${dir}/bin" || exit 1
exec "@PREFIX@/libexec/opennfs/OpenNFS" "$@"
