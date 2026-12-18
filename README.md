# My MacPorts source

[![License](https://img.shields.io/github/license/Tatsh/ports)](https://github.com/Tatsh/ports/blob/master/LICENSE.txt)
[![QA](https://github.com/Tatsh/ports/actions/workflows/qa.yml/badge.svg)](https://github.com/Tatsh/ports/actions/workflows/qa.yml)
[![GitHub Pages](https://github.com/Tatsh/ports/actions/workflows/pages/pages-build-deployment/badge.svg)](https://tatsh.github.io/ports/)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white)](https://github.com/pre-commit/pre-commit)
[![Stargazers](https://img.shields.io/github/stars/Tatsh/ports?logo=github&style=flat)](https://github.com/Tatsh/ports/stargazers)

[![@Tatsh](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fpublic.api.bsky.app%2Fxrpc%2Fapp.bsky.actor.getProfile%2F%3Factor%3Ddid%3Aplc%3Auq42idtvuccnmtl57nsucz72%26query%3D%24.followersCount%26style%3Dsocial%26logo%3Dbluesky%26label%3DFollow%2520%40Tatsh&query=%24.followersCount&style=social&logo=bluesky&label=Follow%20%40Tatsh)](https://bsky.app/profile/Tatsh.bsky.social)
[![Mastodon Follow](https://img.shields.io/mastodon/follow/109370961877277568?domain=hostux.social&style=social)](https://hostux.social/@Tatsh)

## How to use

### One-line setup

**Always read shell scripts before executing them.** You can review the script [in the repo](https://github.com/Tatsh/ports/blob/master/_resources/bin/setup-macports-source)
or download and inspect it before running.

```shell
curl -fsSL https://raw.githubusercontent.com/Tatsh/ports/master/_resources/bin/setup-macports-source | sudo zsh
```

The script clones to `~/tatsh-ports` by default, owned by your user (only `sources.conf` is edited
as root). Set `PORTS_TREE` to use a different path (e.g.
`curl -fsSL ... | sudo PORTS_TREE=~/ports zsh`).

### Manual setup

1. Clone this repo to somewhere permanent.
1. In a terminal, go to the directory where you cloned this repository, and run `portindex`.
1. Edit `/opt/local/etc/macports/sources.conf` to contain the path where you cloned this repository
   before the line with `[default]`. Example:

   ```plain
   file:///Users/tatsh/tatsh-ports
   rsync://rsync.macports.org/macports/release/tarballs/ports.tar [default]
   ```

   Note the line is a `file://` URL and must be a complete path.

   To do this from the clone's directory (a backup is saved as `sources.conf.bak`):

   ```shell
   sudo perl -i.bak -pe "print qq(file://${PWD}\n) if /^[^#].*\[default\]/" /opt/local/etc/macports/sources.conf
   ```

1. Now installing a port from this source should work. Try running `port search battery-stat` and
   you should see a result.

## Policy on new macOS versions and compatible software

Pre-release macOS versions are not supported, similar to MacPorts.

If a package needs an update only to support a pre-release macOS version, it will not be present
here until that version of macOS is officially released.

## Note on licence

The BSD-3-Clause licence only applies to port descriptions (that is, Portfiles, PortGroups, etc). It
may not apply to patches included in this tree, which are derivative works of the ports to which
they apply.
