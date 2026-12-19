#!/bin/sh
# Runs a salescompel command for its launchd service with the database URLs from the environment
# file.
PATH="@PREFIX@/bin:@PREFIX@/sbin:/usr/bin:/bin:/usr/sbin:/sbin"
export PATH
conf="@PREFIX@/etc/salescompel/salescompel.env"
if [ -r "${conf}" ]; then
    set -a
    . "${conf}"
    set +a
fi
exec "@PREFIX@/bin/salescompel" "$@" < /dev/null
