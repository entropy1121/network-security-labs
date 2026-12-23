/system identity set name=CXY11-FTP
/ip address add address=10.0.0.100/24 interface=ether1
/ip service disable telnet,ftp,www,ssh,www-ssl,api,winbox,api-ssl
/ip service set ftp disabled=no address=10.0.0.1/32
