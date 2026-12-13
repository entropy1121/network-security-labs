#!/usr/bin/env python3
"""Offline consistency checks for CXY Lab09–11. Does not run network tests."""

import csv
from ipaddress import IPv4Address, ip_interface
import json
from pathlib import Path
import re

from cxy_asa_project import ASAV_PENDING, IOL_PENDING, ROOT, project


LABS = {
    'lab09-asa-routing': (4, 3, 7, 'ASA-01-interfaces.cfg'),
    'lab10-asa-nat-acl': (11, 10, 8, 'ASA-01-base.cfg'),
    'lab11-asa-basic-configuration': (4, 3, 7, 'ASA-01-base.cfg'),
}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def cli_addresses(source):
    sections = re.split(r'(?m)^interface ', source)[1:]
    addresses = {}
    for section in sections:
        name = section.splitlines()[0].strip()
        match = re.search(r'(?m)^ +ip address (\S+) (\S+)$', section)
        if match:
            alias = name.replace('GigabitEthernet', 'Gi').replace('Ethernet', 'E').replace('Loopback', 'Lo')
            addresses[alias] = str(ip_interface('/'.join(match.groups())))
    return addresses


def check_addresses(spec, configs, firewall_file):
    for name, device in spec['devices'].items():
        expected = device.get('addresses', {})
        if device['type'] in ('asav', 'iol'):
            filename = firewall_file if device['type'] == 'asav' else f'{name}.cfg'
            config = (configs / filename).read_text(encoding='utf-8')
            require(cli_addresses(config) == expected, f'{filename} conflicts with topology addresses')
        elif device['type'] == 'host':
            command = (configs / f'{name}.vpc').read_text(encoding='utf-8').splitlines()[0].split()
            iface = ip_interface(expected['E0'])
            require(command[:2] == ['ip', str(iface)], f'{name}: wrong VPCS address')
            gateway = IPv4Address(command[2])
            require(gateway in iface.network and gateway != iface.ip, f'{name}: invalid VPCS gateway')
            require(any(gateway == ip_interface(candidate).ip for router in spec['devices'].values()
                        if router['type'] == 'iol' for candidate in router['addresses'].values()),
                    f'{name}: gateway is not configured on an IOL router')


def check_stage_intent(directory):
    tests = {
        'lab09-asa-routing': {'ASA-02-static.cfg': ['route outside 0.0.0.0 0.0.0.0 202.100.0.1', 'route DMZ 33.33.33.33 255.255.255.255 172.16.10.3'],
                              'ASA-05-rip-to-ospf.cfg': ['redistribute rip subnets'], 'ASA-06-static-to-rip.cfg': ['redistribute static metric 5']},
        'lab10-asa-nat-acl': {'ASA-03-pat.cfg': ['nat (inside,outside) dynamic interface'],
                               'ASA-04-static-nat.cfg': ['host 172.16.2.22', 'nat (DMZ,outside) static 202.100.0.222'],
                               'ASA-05-outside-acl.cfg': ['access-group DMZ-to-ISP in interface outside'],
                               'ASA-06-identity.cfg': ['host 192.168.1.110', 'nat (inside,outside) static 192.168.1.110'],
                               'ASA-07-dmz-acl.cfg': ['access-group DMZ-to-inside in interface DMZ'],
                               'ASA-08-inside-acl.cfg': ['access-list deny-inside-any extended deny ip host 192.168.1.88 any', 'access-group deny-inside-any in interface inside']},
        'lab11-asa-basic-configuration': {'ASA-01-base.cfg': ['logging buffered informational', 'logging timestamp'],
                                         'ASA-03-ssh.cfg': ['ssh 192.168.10.2 255.255.255.255 inside'],
                                         'ASA-04-ssh-only.cfg': ['no telnet 192.168.10.2 255.255.255.255 inside'],
                                         'ASA-05-mpf.cfg': ['inspect icmp']},
    }
    for name, expected in tests[directory.name].items():
        staged = [line.strip() for line in (directory / 'configs' / name).read_text(encoding='utf-8').splitlines()]
        require(all(line in staged for line in expected), f'{name}: expected stage commands missing')


def check_acceptance(directory, runtime_count):
    with (directory / 'docs/acceptance.csv').open(encoding='utf-8', newline='') as file:
        rows = list(csv.DictReader(file))
    runtime = [row for row in rows if not row['编号'].startswith('P')]
    require(len(runtime) == runtime_count, 'Missing teacher/runtime acceptance rows')
    require(len({r['编号'] for r in rows}) == len(rows), 'Duplicate acceptance ID')
    for row in rows:
        require(all(row.get(field) for field in ('编号', '教师要求', '操作', '预期', '实际', '证据', '状态')), 'Acceptance row is incomplete')
        require(row['状态'] in ('PASS', 'FAIL', 'BLOCKED'), 'Invalid acceptance status')
        if row['状态'] in ('PASS', 'FAIL'):
            require(not row['证据'].startswith('待采集'), 'A verdict lacks referenced evidence')
    return {key: sum(row['状态'] == key for row in rows) for key in ('PASS', 'FAIL', 'BLOCKED')}


def main():
    for name, (nodes, links, count, firewall_file) in LABS.items():
        directory = ROOT / name
        spec = json.loads((directory / 'project/topology.json').read_text(encoding='utf-8'))
        native = json.loads((directory / 'project' / (spec['lab'] + '.gns3')).read_text(encoding='utf-8'))
        require(native == project(spec, ASAV_PENDING, IOL_PENDING), 'Generated project is stale')
        require(len(native['topology']['nodes']) == nodes and len(native['topology']['links']) == links,
                'Unexpected core topology inventory')
        require(not native['auto_start'] and not any(n['node_type'] == 'cloud' for n in native['topology']['nodes']),
                'Blueprint should neither autostart nor bind a cloud')
        check_addresses(spec, directory / 'configs', firewall_file)
        check_stage_intent(directory)
        counts = check_acceptance(directory, count)
        print(f'{name}: {nodes} nodes, {links} links; acceptance matrix {counts}; offline consistency PASS')


if __name__ == '__main__':
    main()
