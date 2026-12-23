/system identity set name=CXY10-FW
/interface ethernet set [find where default-name=ether1] name=inside
/interface ethernet set [find where default-name=ether2] name=dmz
/interface ethernet set [find where default-name=ether3] name=outside
/ip address add address=192.168.100.100/24 interface=inside
/ip address add address=172.16.100.100/24 interface=dmz
/ip address add address=202.100.0.100/24 interface=outside
/ip route add dst-address=192.168.1.0/24 gateway=192.168.100.1
/ip route add dst-address=172.16.2.0/24 gateway=172.16.100.2
/ip route add dst-address=0.0.0.0/0 gateway=202.100.0.3
/ip firewall connection tracking set enabled=yes
/ip firewall filter add chain=forward action=drop connection-state=invalid comment=cxy-invalid
/ip firewall filter add chain=forward action=accept connection-state=established,related protocol=!icmp comment=cxy-state-tcp-udp
/ip firewall filter add chain=forward action=accept connection-state=established,related protocol=icmp disabled=yes comment=cxy-icmp-state
/ip firewall filter add chain=forward action=accept in-interface=inside out-interface=outside comment=cxy-inside-outside
/ip firewall filter add chain=forward action=accept in-interface=inside out-interface=dmz comment=cxy-inside-dmz
/ip firewall filter add chain=forward action=accept in-interface=dmz out-interface=outside comment=cxy-dmz-outside
/ip firewall filter add chain=forward action=drop log=yes log-prefix="CXY-ZONE " comment=cxy-zone-drop
