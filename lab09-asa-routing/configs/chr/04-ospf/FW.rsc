/routing ospf instance add name=lab version=2 router-id=192.168.10.100
/routing ospf area add instance=lab name=backbone area-id=0.0.0.0
/routing ospf interface-template add area=backbone interfaces=inside type=ptp
