#!/usr/bin/env python3
"""Generate isolated CXY CHR project blueprints offline."""

import argparse
import json
from pathlib import Path

from cxy_asa_project import ROOT, STYLE, identifier, project


def build(source):
    spec = json.loads(source.read_text(encoding='utf-8'))
    spec['lab'] = spec['lab'].replace('-ASA-', '-CHR-')
    # Keep the teacher's addresses and links. Use the existing QEMU port
    # numbering in the builder, then map its management offset to CHR.
    for name, device in spec['devices'].items():
        if device['type'] == 'iol':
            device['type'] = 'asav'
            addresses = device.get('addresses', {})
            for iface in tuple(addresses):
                if iface.startswith('E0/'):
                    addresses[iface.replace('E0/', 'Gi0/')] = addresses.pop(iface)
    for link in spec['links']:
        for i, end in enumerate(link):
            link[i] = end.replace(':E0/', ':Gi0/')
    if 'Lab11' in spec['lab']:
        spec['devices']['FTP'] = {
            'type': 'asav', 'position': [280, -220], 'addresses': {'Gi0/0': '10.0.0.100/24'},
        }
        spec['devices']['ASA']['addresses']['Gi0/6'] = '10.0.0.1/24'
        spec['links'].append(['ASA:Gi0/6', 'FTP:Gi0/0'])
    result = project(spec, 'chr-7.23.8.qcow2', '')
    offsets = {}
    for node in result['topology']['nodes']:
        name = node['name']
        if node['node_type'] == 'ethernet_switch':
            for port in node['properties']['ports_mapping']:
                port['name'] = f'Ethernet{port["port_number"]}'
        if node['node_type'] != 'qemu':
            continue
        # Teacher Gi0/1 maps to CHR ether1. Edge E0/0 maps to ether1.
        offsets[node['node_id']] = 2 if name == 'ASA' else 1
        if name == 'ASA':
            node['name'] = 'FW'
            node['label']['text'] = 'FW'
        node.update(console_type='telnet', first_port_name=None, port_name_format='ether{port1}',
                    symbol=':/symbols/router.svg')
        mac_tail = bytes.fromhex(node['node_id'].replace('-', '')[:8])
        node['properties'] = {
            'adapter_type': 'e1000', 'adapters': 6 if name == 'ASA' and 'Lab11' in spec['lab'] else 4,
            'cpus': 1, 'ram': 256, 'hda_disk_image': 'chr-7.23.8.qcow2',
            'hda_disk_interface': 'ide', 'linked_clone': True, 'platform': 'x86_64',
            'qemu_path': '/bin/qemu-system-x86_64', 'replicate_network_connection_state': True,
            'mac_address': '02:00:' + ':'.join(f'{byte:02x}' for byte in mac_tail),
        }
    for link in result['topology']['links']:
        for end in link['nodes']:
            if end['node_id'] in offsets:
                end['adapter_number'] -= offsets[end['node_id']]
                end['label'] = {'text': f'ether{end["adapter_number"] + 1}', 'style': STYLE}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='compare tracked project files')
    args = parser.parse_args()
    project_ids = set()
    for source in sorted(ROOT.glob('lab*-asa-*/project/topology.json')):
        data = build(source)
        target = source.parent / f'{data["name"]}.gns3'
        assert not data['auto_start'] and data['project_id'] not in project_ids
        project_ids.add(data['project_id'])
        nodes = {node['node_id']: node for node in data['topology']['nodes']}
        for link in data['topology']['links']:
            for end in link['nodes']:
                node = nodes[end['node_id']]
                if node['node_type'] == 'qemu':
                    assert 0 <= end['adapter_number'] < node['properties']['adapters'], end
        payload = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
        if args.check:
            if target.read_text(encoding='utf-8') != payload:
                raise SystemExit(f'Blueprint differs: {target}')
        else:
            target.write_text(payload, encoding='utf-8')
        print(f'{data["name"]}: {len(nodes)} nodes, {len(data["topology"]["links"])} links')


if __name__ == '__main__':
    main()
