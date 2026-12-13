/system identity set name=CXY11-R1
/ip address add address=202.100.0.1/24 interface=ether1
/interface bridge add name=loop0 protocol-mode=none
/ip address add address=1.1.1.1/24 interface=loop0
/ip route add dst-address=192.168.10.0/24 gateway=202.100.0.100
