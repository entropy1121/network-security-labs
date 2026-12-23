/ip address add address=202.100.0.222/32 interface=outside comment=cxy-published-ip
/ip firewall nat add chain=dstnat action=dst-nat in-interface=outside dst-address=202.100.0.222 to-addresses=172.16.2.22 comment=cxy-static-in
/ip firewall nat add chain=srcnat action=src-nat out-interface=outside src-address=172.16.2.22 to-addresses=202.100.0.222 comment=cxy-static-out
