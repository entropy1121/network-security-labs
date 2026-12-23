/system identity set name=CXY11-R3
/ip address add address=172.16.10.3/24 interface=ether1
/interface bridge add name=loop0 protocol-mode=none
/ip address add address=3.3.3.3/24 interface=loop0
/interface bridge add name=loop1 protocol-mode=none
/ip address add address=33.33.33.33/24 interface=loop1
/ip route add dst-address=192.168.10.0/24 gateway=172.16.10.100
