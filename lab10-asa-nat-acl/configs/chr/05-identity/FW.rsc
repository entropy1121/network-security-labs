/ip firewall nat add chain=srcnat action=accept out-interface=outside src-address=192.168.1.110 place-before=[find where comment=cxy-pat] comment=cxy-identity
