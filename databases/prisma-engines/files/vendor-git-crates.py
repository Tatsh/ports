"""Vendor crates from git repositories so Cargo can build without network access.

Usage: vendor-git-crates.py CARGO_CONFIG VENDOR_DIR SOURCE...

Each SOURCE is ``URL REFERENCE CHECKOUT CRATE...``: the git URL exactly as the manifests and
``Cargo.lock`` spell it, the reference the manifests ask for (``branch=NAME``, ``rev=REV``, or ``-``
for the default branch), the extracted archive of the locked revision, and the names of the crates
Cargo needs from it. Every source becomes its own directory source under VENDOR_DIR, and
CARGO_CONFIG gains the source replacement for it.

Cargo reads vendored manifests on their own, so whatever a crate inherits from its workspace is
copied in, path dependencies keep only their version, and the targets and dev-dependencies, which
point at files outside the crate, are dropped. A path dependency becomes a git dependency on the
same reference, which the source replacement then finds in VENDOR_DIR.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any
import json
import shutil
import sys

import tomlkit

DEPENDENCY_TABLES = ('dependencies', 'build-dependencies')
DROPPED_KEYS = ('bench', 'dev-dependencies', 'example', 'lints', 'patch', 'test', 'workspace')
PATH_KEYS = ('license-file', 'readme')


def load(path: Path) -> Any:
    return tomlkit.parse(path.read_text(encoding='utf-8'))


def find_crates(checkout: Path) -> dict[str, Path]:
    crates = {}
    for manifest in sorted(checkout.rglob('Cargo.toml')):
        package = load(manifest).get('package')
        if package is not None and 'name' in package:
            crates.setdefault(str(package['name']), manifest.parent)
    return crates


def find_workspace(crate_dir: Path, checkout: Path) -> Any:
    for directory in (crate_dir, *crate_dir.parents):
        manifest = directory / 'Cargo.toml'
        if manifest.is_file():
            document = load(manifest)
            if 'workspace' in document:
                return document['workspace']
        if directory == checkout:
            break
    return {}


def inherits(value: Any) -> bool:
    return isinstance(value, dict) and value.get('workspace') is True


def package_version(crate_dir: Path, checkout: Path) -> str:
    version = load(crate_dir / 'Cargo.toml')['package']['version']
    if inherits(version):
        version = find_workspace(crate_dir, checkout)['package']['version']
    return str(version)


def resolve_dependency(name: str, dependency: Any, base: Path, workspace: Any, workspace_dir: Path,
                       checkout: Path, url: str, reference: dict[str, str]) -> Any:
    if inherits(dependency):
        inherited = workspace['dependencies'][dependency.get('package', name)]
        if isinstance(inherited, str):
            inherited = {'version': inherited}
        resolved = tomlkit.inline_table()
        resolved.update(inherited)
        features = list(inherited.get('features', [])) + list(dependency.get('features', []))
        if features:
            resolved['features'] = sorted(set(features))
        for key in ('default-features', 'optional', 'package'):
            if key in dependency:
                resolved[key] = dependency[key]
        dependency, base = resolved, workspace_dir
    if isinstance(dependency, dict) and 'path' in dependency:
        target = (base / str(dependency['path'])).resolve()
        if 'version' not in dependency:
            dependency['version'] = f'={package_version(target, checkout)}'
        del dependency['path']
        dependency['git'] = url
        dependency.update(reference)
    return dependency


def normalize(crate_dir: Path, destination: Path, checkout: Path, url: str,
              reference: dict[str, str]) -> None:
    manifest_path = destination / 'Cargo.toml'
    document = load(manifest_path)
    workspace = find_workspace(crate_dir, checkout)
    workspace_dir = next(
        (d for d in (crate_dir, *crate_dir.parents)
         if (d / 'Cargo.toml').is_file() and 'workspace' in load(d / 'Cargo.toml')), crate_dir)
    package = document['package']
    for key in list(package):
        if inherits(package[key]):
            if key in PATH_KEYS:
                del package[key]
            else:
                package[key] = workspace['package'][key]
    for key in PATH_KEYS:
        if key in package and not (destination / str(package[key])).is_file():
            del package[key]
    for key in DROPPED_KEYS:
        document.pop(key, None)
    tables = [document]
    tables.extend(document.get('target', {}).values())
    for table in tables:
        table.pop('dev-dependencies', None)
        for section in DEPENDENCY_TABLES:
            for name, dependency in list(table.get(section, {}).items()):
                table[section][name] = resolve_dependency(name, dependency, crate_dir, workspace,
                                                          workspace_dir, checkout, url, reference)
    manifest_path.write_text(tomlkit.dumps(document), encoding='utf-8')
    checksums = json.dumps({'files': {}, 'package': None})
    (destination / '.cargo-checksum.json').write_text(checksums, encoding='utf-8')


def main() -> int:
    config_path, vendor_dir = Path(sys.argv[1]), Path(sys.argv[2])
    with config_path.open('a', encoding='utf-8') as config:
        for index, source in enumerate(sys.argv[3:]):
            url, reference_spec, checkout_name, *crate_names = source.split()
            reference = dict([reference_spec.split('=', 1)]) if reference_spec != '-' else {}
            checkout = Path(checkout_name)
            crates = find_crates(checkout)
            directory = vendor_dir / f'git-{index}'
            directory.mkdir(parents=True)
            for crate_name in crate_names:
                destination = directory / crate_name
                shutil.copytree(crates[crate_name], destination, ignore_dangling_symlinks=True)
                normalize(crates[crate_name], destination, checkout, url, reference)
            config.write(f'[source.git-{index}]\ndirectory = "{directory}"\n'
                         f'[source.git-{index}-upstream]\ngit = "{url}"\n')
            for key, value in reference.items():
                config.write(f'{key} = "{value}"\n')
            config.write(f'replace-with = "git-{index}"\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
