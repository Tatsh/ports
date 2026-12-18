#!/bin/sh
# Runs the seek-tune server for its launchd service. The server works relative to its current
# directory (db/, songs/, recordings/, tmp/ and the web UI in static/).
PATH="@PREFIX@/bin:@PREFIX@/sbin:/usr/bin:/bin:/usr/sbin:/sbin"
export PATH
conf="@PREFIX@/etc/seek-tune/seek-tune.env"
if [ -r "${conf}" ]; then
    set -a
    . "${conf}"
    set +a
fi
cd "@DATADIR@" || exit 1
exec "@PREFIX@/bin/seek-tune" serve -proto http -p "${SEEK_TUNE_PORT:-5000}" < /dev/null
