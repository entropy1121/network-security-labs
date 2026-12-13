/routing filter rule add chain=lab-ospf-out rule="if (protocol rip && dst == 3.3.3.0/24) { set ospf-ext-type type2; accept; }"
/routing ospf instance set [find where name=lab] redistribute=rip out-filter-chain=lab-ospf-out
