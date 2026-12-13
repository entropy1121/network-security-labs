/ip firewall filter add chain=forward action=drop in-interface=inside src-address=192.168.1.88 log=yes log-prefix="CXY-SERVER0 " place-before=[find where comment=cxy-invalid] comment=cxy-server0-deny
