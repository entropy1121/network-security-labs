/system identity set name=CXY11-R2
/ip address add address=192.168.10.2/24 interface=ether1
/interface bridge add name=loop0 protocol-mode=none
/ip address add address=2.2.2.2/24 interface=loop0
/ip route add dst-address=202.100.0.0/24 gateway=192.168.10.100
/ip route add dst-address=172.16.10.0/24 gateway=192.168.10.100
