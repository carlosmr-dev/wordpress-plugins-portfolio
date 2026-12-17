"""Build pinned release packages and publish all nine in one SVN transaction.

Run only in the GitHub-hosted release workflow. Credentials stay in the runner
environment and are passed to svn via stdin, never stored in the checkout.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'maintenance/release-manifest.json'


def command(args, **kwargs):
    return subprocess.run(args, check=True, text=True, **kwargs)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build(source_root, output):
    results = []
    for item in json.loads(MANIFEST.read_text(encoding='utf-8')):
        slug = item['slug']
        source = source_root / slug
        if not source.exists():
            command(['git', 'clone', '--no-checkout', '--depth=1',
                     '--branch=fix/maintenance-2026-12',
                     'https://github.com/neothegod1996/' + slug + '.git', str(source)])
            command(['git', '-C', str(source), 'checkout', '--detach', item['commit']])
        head = command(['git', '-C', str(source), 'rev-parse', 'HEAD'], capture_output=True).stdout.strip()
        assert head == item['commit'], 'Unexpected source commit: ' + slug
        destination = output / slug
        assert not destination.exists(), 'Output already exists: ' + slug
        destination.mkdir(parents=True)
        files = sorted([*source.glob('*.php'), source/'readme.txt', *source.glob('languages/*')])
        for file in files:
            assert file.is_file() and not file.is_symlink()
            assert file.suffix in ('.php', '.txt', '.po', '.mo', '.pot')
            target = destination / file.relative_to(source)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(file, target)
        readme = destination / 'readme.txt'
        contents = readme.read_text(encoding='utf-8')
        # Only release wording changes. PHP/catalogs retain their reviewed bytes.
        contents = contents.replace('Maintenance candidate:', 'Maintenance update:')
        contents = contents.replace('\n== Maintenance notes ==\n\nThis version is a maintenance candidate pending validation before publication.\n', '\n')
        assert 'pending validation before publication' not in contents
        readme.write_text(contents, encoding='utf-8', newline='\n')
        php = (destination / item['file']).read_text(encoding='utf-8')
        assert re.search(r'(?m)^\s*\*?\s*Version:\s*'+re.escape(item['version'])+r'\s*$', php)
        assert re.search(r'(?m)^Stable tag:\s*'+re.escape(item['version'])+r'\s*$', contents)
        results.append({**item, 'files': {p.relative_to(destination).as_posix():digest(p)
                                       for p in sorted(destination.rglob('*')) if p.is_file()}})
    (output/'release-files.json').write_text(json.dumps(results, indent=2)+'\n', encoding='utf-8')
    print('Built and hashed', len(results), 'release packages.')


def publish(packages, working, deploy):
    records = json.loads((packages/'release-files.json').read_text(encoding='utf-8'))
    assert [{k: r[k] for k in ('slug', 'file', 'version', 'commit')} for r in records] == json.loads(MANIFEST.read_text(encoding='utf-8'))
    for record in records:
        folder = packages / record['slug']
        actual = {p.relative_to(folder).as_posix():digest(p) for p in folder.rglob('*') if p.is_file()}
        assert actual == record['files'], 'Release package changed'
    url = 'https://plugins.svn.wordpress.org/'
    command(['svn', 'checkout', '--non-interactive', '--depth=empty', url, str(working)])
    # Preflight every tag before touching any trunk. Assets and history stay intact.
    for record in records:
        slug = record['slug']
        command(['svn', 'update', '--non-interactive', '--depth=immediates', str(working/slug)])
        command(['svn', 'update', '--non-interactive', '--set-depth=infinity', str(working/slug/'trunk')])
        listing = command(['svn', 'list', '--xml', url+slug+'/tags/'], capture_output=True).stdout
        names = {node.text for node in ET.fromstring(listing).findall('.//entry/name')}
        assert record['version'] not in names, 'Tag already exists; refusing overwrite: '+slug
    for record in records:
        folder = working / record['slug']
        source = packages / record['slug']
        # Delete only obsolete files; modify existing paths in place.
        for child in sorted((folder/'trunk').rglob('*'), key=lambda p: len(p.parts), reverse=True):
            if not (source/child.relative_to(folder/'trunk')).exists():
                if child.is_file() or not any(child.iterdir()):
                    command(['svn', 'delete', '--force', str(child)])
        shutil.copytree(source, folder/'trunk', dirs_exist_ok=True)
        command(['svn', 'add', '--force', str(folder/'trunk')])
        command(['svn', 'copy', str(folder/'trunk'), str(folder/'tags'/record['version'])])
    command(['svn', 'status', str(working)])
    if not deploy:
        print('SVN dry run completed; no commit submitted.')
        return
    password = os.environ.get('WPORG_SVN_PASSWORD', '')
    assert password, 'Missing WPORG_SVN_PASSWORD repository secret'
    message = 'Maintenance releases: ' + ', '.join(r['slug']+' '+r['version'] for r in records)
    command(['svn', 'commit', '--non-interactive', '--no-auth-cache',
             '--username', 'carlosmr96', '--password-from-stdin', '-m', message,
             str(working)], input=password+'\n')
    print('SVN commit accepted. Verify release confirmations and public downloads before marking published.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['build', 'plan', 'deploy'])
    parser.add_argument('--source-root', type=Path, default=ROOT/'sources')
    parser.add_argument('--packages', type=Path, default=ROOT/'release-build')
    parser.add_argument('--working', type=Path, default=ROOT/'svn-release')
    args = parser.parse_args()
    if args.mode == 'build':
        args.source_root.mkdir(parents=True, exist_ok=True)
        args.packages.mkdir(parents=True, exist_ok=True)
        build(args.source_root, args.packages)
    else:
        publish(args.packages, args.working, args.mode == 'deploy')
