/ip service disable telnet
/ip firewall filter disable [find where comment=cxy-mgmt-telnet]
/ip ssh set strong-crypto=yes
/ip service set ssh disabled=no address=192.168.10.2/32
/ip firewall filter enable [find where comment=cxy-mgmt-ssh]
