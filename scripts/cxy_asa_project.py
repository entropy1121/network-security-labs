#!/usr/bin/env python3
"""Build and check the native GNS3 projects for CXY Lab09–11.

Does not start nodes, attach a host adapter, or copy images or licenses.
"""

import argparse
from ipaddress import ip_interface
import json
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5


ROOT = Path(__file__).resolve().parents[1]
ASAV_PENDING = 'AUTHORIZED_ASAV_9.17.1.qcow2'
IOL_PENDING = 'AUTHORIZED_IOL_L3_15.7.bin'
STYLE = 'font-family: Sans;font-size: 10.0;fill: #000000;'


def identifier(lab, value):
    return str(uuid5(NAMESPACE_URL, f'urn:cxy:network-security:{lab}:{value}'))


def endpoint(text, devices):
    name, iface = text.split(':', maxsplit=1)
    kind = devices[name]['type']
    if kind == 'asav':
        adapter, port = 1 + int(iface.removeprefix('Gi0/')), 0
        if not iface.startswith('Gi0/') or not 1 <= adapter < 8:
            raise ValueError(f'Invalid ASAv interface: {text}')
    elif kind == 'iol':
        adapter, port = map(int, iface.removeprefix('E').split('/'))
        if not iface.startswith('E') or not 0 <= adapter < 2 or not 0 <= port < 4:
            raise ValueError(f'Invalid IOL interface: {text}')
    else:
        adapter, port = 0, int(iface.removeprefix('E'))
        if not iface.startswith('E') or not 0 <= port < (8 if kind == 'switch' else 1):
            raise ValueError(f'Invalid Ethernet interface: {text}')
    return name, iface, adapter, port


def validate(spec):
    devices = spec['devices']
    used_ports = set()
    assigned = set()
    for device in devices.values():
        for address in device.get('addresses', {}).values():
            ip = ip_interface(address).ip
            if ip in assigned:
                raise ValueError(f'Duplicate IPv4 address: {ip}')
            assigned.add(ip)
    for link in spec['links']:
        subnets = set()
        for end in link:
            name, iface, adapter, port = endpoint(end, devices)
            addr = devices[name].get('addresses', {}).get(iface)
            if addr:
                subnets.add(ip_interface(addr).network)
            key = (name, adapter, port)
            if key in used_ports:
                raise ValueError(f'Interface used by multiple links: {end}')
            used_ports.add(key)
        if len(link) != 2 or len(subnets) > 1:
            raise ValueError(f'Invalid link or interface subnet mismatch: {link}')
    for name, device in devices.items():
        for iface in device.get('addresses', {}):
            if iface.startswith('Lo'):
                continue
            _, _, adapter, port = endpoint(f'{name}:{iface}', devices)
            if (name, adapter, port) not in used_ports:
                raise ValueError(f'Address assigned to unlinked interface: {name}:{iface}')


def make_node(spec, name, device, asav, iol):
    kind = device['type']
    properties = {}
    node_type, console, symbol, label_format, segments = {
        'asav': ('qemu', 'vnc', 'asa', 'Gi0/{0}', 0),
        'iol': ('iou', 'telnet', 'router', 'Ethernet{1}/{0}', 4),
        'host': ('vpcs', 'telnet', 'computer', 'Ethernet{0}', 0),
        'switch': ('ethernet_switch', 'none', 'ethernet_switch', 'Ethernet{0}', 0),
    }[kind]
    if kind == 'asav':
        properties = {'adapter_type': 'e1000', 'adapters': 8, 'ram': 2048, 'cpus': 1, 'platform': 'x86_64',
                      'hda_disk_interface': 'virtio', 'hda_disk_image': asav, 'linked_clone': True}
    elif kind == 'iol':
        properties = {'path': iol, 'ethernet_adapters': 2, 'serial_adapters': 2,
                      'nvram': 256, 'ram': 1024, 'use_default_iou_values': False}
    elif kind == 'switch':
        properties = {'ports_mapping': [{'port_number': i, 'type': 'access', 'vlan': 1} for i in range(8)]}
    x, y = device['position']
    return {'node_id': identifier(spec['lab'], name), 'compute_id': 'local', 'name': name, 'node_type': node_type,
            'console': None, 'console_type': console, 'console_auto_start': False, 'custom_adapters': [],
            'first_port_name': 'Management0/0' if kind == 'asav' else None, 'height': 59, 'width': 65,
            'label': {'rotation': 0, 'style': STYLE, 'text': name, 'x': 3, 'y': -25}, 'locked': False,
            'port_name_format': label_format, 'port_segment_size': segments, 'properties': properties,
            'symbol': f':/symbols/{symbol}.svg', 'template_id': None, 'x': x, 'y': y, 'z': 1}


def project(spec, asav, iol):
    validate(spec)
    nodes = [make_node(spec, name, details, asav, iol) for name, details in spec['devices'].items()]
    links = []
    for left, right in spec['links']:
        ends = []
        for value in (left, right):
            name, iface, adapter, port = endpoint(value, spec['devices'])
            ends.append({'node_id': identifier(spec['lab'], name), 'adapter_number': adapter,
                         'port_number': port, 'label': {'text': iface, 'style': STYLE}})
        links.append({'link_id': identifier(spec['lab'], f'{left}|{right}'), 'nodes': ends,
                      'filters': {}, 'link_style': {}, 'suspend': False})
    return {'auto_close': True, 'auto_open': False, 'auto_start': False, 'drawing_grid_size': 25,
            'grid_size': 75, 'name': spec['lab'], 'project_id': identifier(spec['lab'], 'project'),
            'revision': 9, 'scene_height': 1000, 'scene_width': 1600, 'show_grid': False,
            'show_interface_labels': True, 'show_layers': False, 'snap_to_grid': False,
            'supplier': None, 'type': 'topology', 'variables': None, 'version': '2.2.61', 'zoom': 100,
            'topology': {'computes': [], 'drawings': [], 'links': links, 'nodes': nodes}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='compare saved blueprints without writing')
    parser.add_argument('--asav-image', default=ASAV_PENDING)
    parser.add_argument('--iol-image', default=IOL_PENDING)
    parser.add_argument('--output', type=Path, help='write image-bound copies outside the tracked blueprints')
    args = parser.parse_args()
    if args.output is None and (args.asav_image, args.iol_image) != (ASAV_PENDING, IOL_PENDING):
        parser.error('use --output to keep image-bound copies separate')
    for value in (args.asav_image, args.iol_image):
        if '/' in value or '\\' in value or value in ('', '.', '..'):
            parser.error('provide the GNS3 image basename, not the local path')
    for directory in sorted(ROOT.glob('lab*-asa-*/project')):
        spec = json.loads((directory / 'topology.json').read_text(encoding='utf-8'))
        target = (args.output or directory) / f'{spec["lab"]}.gns3'
        content = project(spec, args.asav_image, args.iol_image)
        if args.check:
            if json.loads(target.read_text(encoding='utf-8')) != content:
                raise SystemExit(f'Blueprint differs: {target}')
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(content, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(f'{spec["lab"]}: {len(content["topology"]["nodes"])} nodes, {len(spec["links"])} links, blueprint OK')


if __name__ == '__main__':
    main()
