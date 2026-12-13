/routing filter rule add chain=lab-r3-out rule="if (dst == 3.3.3.0/24 || dst == 33.33.33.0/24) { accept; }"
/routing rip instance add name=lab afi=ipv4 redistribute=connected out-filter-chain=lab-r3-out
/routing rip interface-template add instance=lab interfaces=ether1
