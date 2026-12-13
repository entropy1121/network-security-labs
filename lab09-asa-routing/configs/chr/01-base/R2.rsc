/system identity set name=CXY09-R2
/ip address add address=192.168.10.2/24 interface=ether1
/interface bridge add name=loop0 protocol-mode=none
/ip address add address=2.2.2.2/24 interface=loop0
