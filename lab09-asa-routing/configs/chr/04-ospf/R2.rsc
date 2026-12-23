/routing ospf instance add name=lab version=2 router-id=2.2.2.2
/routing ospf area add instance=lab name=backbone area-id=0.0.0.0
/routing ospf interface-template add area=backbone interfaces=ether1 type=ptp
/routing ospf interface-template add area=backbone interfaces=loop0 passive
