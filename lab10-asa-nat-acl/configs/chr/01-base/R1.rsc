/system identity set name=CXY10-R1
/ip address add address=192.168.100.1/24 interface=ether1
/ip address add address=192.168.1.1/24 interface=ether2
/ip route add dst-address=0.0.0.0/0 gateway=192.168.100.100
