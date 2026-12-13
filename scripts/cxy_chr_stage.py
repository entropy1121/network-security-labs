#!/usr/bin/env python3
"""Queue one prepared CXY CHR or VPCS stage using the Lab08 console clients."""

import argparse
import json
from pathlib import Path
import subprocess
import sys

from cxy_asa_project import ROOT


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lab', choices=['09', '10', '11'])
    parser.add_argument('node')
    parser.add_argument('stage', metavar='STAGE', help='a CHR stage name or "base" for VPCS')
    parser.add_argument('inventory', type=Path, help='JSON array from the open CHR project /nodes endpoint')
    parser.add_argument('log', type=Path, help='new console log path outside the source tree')
    parser.add_argument('--execute', action='store_true', help='contact an already started local console')
    args = parser.parse_args()
    lab = next(ROOT.glob(f'lab{args.lab}-asa-*'))
    project_path = next((lab / 'project').glob('*-CHR-*.gns3'))
    project = json.loads(project_path.read_text(encoding='utf-8'))
    nodes = {node['name']: node for node in project['topology']['nodes']}
    if args.node not in nodes or not args.node.isalnum():
        parser.error('node not present in the selected CHR project')
    node = nodes[args.node]
    if node['node_type'] == 'qemu':
        if not args.stage.replace('-', '').isalnum():
            parser.error('invalid stage name')
        stage = lab / 'configs' / 'chr' / args.stage / f'{args.node}.rsc'
        client = 'chr_cli.py'
    elif node['node_type'] == 'vpcs' and args.stage == 'base':
        stage = lab / 'configs' / f'{args.node}.vpc'
        client = 'vpcs_commands.py'
    else:
        parser.error('select a CHR stage or the VPCS base stage')
    if not stage.is_file():
        parser.error(f'no prepared stage at {stage}')
    commands = [
        line.strip() for line in stage.read_text(encoding='utf-8').splitlines()
        if line.strip() and not line.lstrip().startswith('#')
    ]
    if not args.execute:
        print('\n'.join(commands))
        return
    inventory = json.loads(args.inventory.read_text(encoding='utf-8-sig'))
    matches = [
        item for item in inventory
        if item.get('project_id') == project['project_id'] and item.get('node_id') == node['node_id']
        and item.get('name') == args.node and item.get('status') == 'started'
        and item.get('console_host') in ('127.0.0.1', 'localhost', '0.0.0.0', '::')
        and type(item.get('console')) is int and 1 <= item['console'] <= 65535
    ]
    if len(matches) != 1:
        parser.error('require one matching started node and a local console in the selected project')
    log = args.log.resolve()
    if log.is_relative_to(ROOT) or log.exists() or not log.parent.is_dir():
        parser.error('require a new log in an existing directory outside the repository')
    client_path = Path(__file__).with_name('lab08-console') / client
    argv = [sys.executable, str(client_path), str(matches[0]['console'])]
    if client == 'vpcs_commands.py':
        argv.append(str(log))
        subprocess.run(argv + commands, check=True, timeout=150)
    else:
        with log.open('xb') as output:
            subprocess.run(argv + commands, check=True, timeout=150, stdout=output, stderr=subprocess.STDOUT)
    print(f'Console transcript: {log}. Review the prompt and command responses before the next stage.')


if __name__ == '__main__':
    main()
