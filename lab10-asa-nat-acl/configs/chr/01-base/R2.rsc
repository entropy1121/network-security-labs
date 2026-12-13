/system identity set name=CXY10-R2
/ip address add address=172.16.100.2/24 interface=ether1
/ip address add address=172.16.2.1/24 interface=ether2
/ip route add dst-address=0.0.0.0/0 gateway=172.16.100.100
