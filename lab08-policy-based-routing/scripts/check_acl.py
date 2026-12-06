from ipaddress import IPv4Address

def match(ip, base, wildcard):
    i, b, w = map(lambda x: int(IPv4Address(x)), (ip, base, wildcard))
    return (i & ~w) == (b & ~w)

rules = [('176.16.60.0', '0.0.3.255'), ('176.16.64.0', '0.0.31.255'), ('176.16.96.0', '0.0.3.255'), ('176.16.100.0', '0.0.0.255')]
for third in range(256):
    for fourth in range(256):
        ip = f'176.16.{third}.{fourth}'
        assert any(match(ip, *rule) for rule in rules) == (60 <= third <= 100), ip
for last in range(256):
    ip = f'180.10.2.{last}'
    assert match(ip, '180.10.2.64', '0.0.0.30') == (64 <= last <= 95 and last % 2 == 0)
    assert match(ip, '180.10.2.65', '0.0.0.30') == (64 <= last <= 95 and last % 2 == 1)
print('PASS: all 65536 VLAN10 /16 addresses and all 256 VLAN20 /24 addresses match intended sets')
print('This is a mathematical ACL test, not an IOS or packet-forwarding test.')
