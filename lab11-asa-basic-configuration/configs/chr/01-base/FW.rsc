/system identity set name=CXY11-FW
/interface ethernet set [find where default-name=ether1] name=outside
/interface ethernet set [find where default-name=ether2] name=inside
/interface ethernet set [find where default-name=ether3] name=dmz
/ip address add address=202.100.0.100/24 interface=outside
/ip address add address=192.168.10.100/24 interface=inside
/ip address add address=172.16.10.100/24 interface=dmz
/ip firewall connection tracking set enabled=yes
/ip firewall filter add chain=forward action=drop connection-state=invalid comment=cxy-invalid
/ip firewall filter add chain=forward action=accept connection-state=established,related protocol=!icmp comment=cxy-state-tcp-udp
/ip firewall filter add chain=forward action=accept connection-state=established,related protocol=icmp disabled=yes comment=cxy-icmp-state
/ip firewall filter add chain=forward action=accept in-interface=inside out-interface=outside comment=cxy-inside-outside
/ip firewall filter add chain=forward action=accept in-interface=inside out-interface=dmz comment=cxy-inside-dmz
/ip firewall filter add chain=forward action=accept in-interface=dmz out-interface=outside comment=cxy-dmz-outside
/ip firewall filter add chain=forward action=drop log=yes log-prefix="CXY-ZONE " comment=cxy-zone-drop
/ip dns static add name=fw.cxy.cn address=192.168.10.100
/system clock set time-zone-autodetect=no time-zone-name=Asia/Shanghai
/system logging add topics=firewall action=memory
/system logging add topics=account action=memory
/ip service disable telnet,ftp,www,ssh,www-ssl,api,winbox,api-ssl
/tool mac-server set allowed-interface-list=none
/tool mac-server mac-winbox set allowed-interface-list=none
/ip firewall filter add chain=input action=accept connection-state=established,related comment=cxy-input-state
/ip firewall filter add chain=input action=accept protocol=icmp comment=cxy-input-icmp
/ip firewall filter add chain=input action=accept in-interface=inside src-address=192.168.10.2 protocol=tcp dst-port=23 disabled=yes comment=cxy-mgmt-telnet
/ip firewall filter add chain=input action=accept in-interface=inside src-address=192.168.10.2 protocol=tcp dst-port=22 disabled=yes comment=cxy-mgmt-ssh
/ip firewall filter add chain=input action=drop log=yes log-prefix="CXY-MGMT " comment=cxy-input-drop
