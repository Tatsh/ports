#!/bin/sh
# Runs the TinyIce server for its launchd service. The server keeps history.db and its ACME
# certificates in the current directory, and writes the configuration on first start.
PATH="@PREFIX@/bin:@PREFIX@/sbin:/usr/bin:/bin:/usr/sbin:/sbin"
export PATH
cd "@DATADIR@" || exit 1
exec "@PREFIX@/bin/tinyice" -config "@DATADIR@/tinyice.json" < /dev/null
