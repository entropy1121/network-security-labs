/system identity set name=CXY09-FW
/interface ethernet set [find where default-name=ether1] name=outside
/interface ethernet set [find where default-name=ether2] name=inside
/interface ethernet set [find where default-name=ether3] name=dmz
/ip address add address=202.100.0.100/24 interface=outside
/ip address add address=192.168.10.100/24 interface=inside
/ip address add address=172.16.10.100/24 interface=dmz
