# CHR 配置摘录

以下取自报告中的实际配置片段，并非完整可运行配置。需要另行设置 peer 与本地预共享密钥；密钥不公开。

```routeros
/ip ipsec profile add name=lab12 hash-algorithm=sha1 enc-algorithm=aes-128 dh-group=modp2048 lifetime=1d
/ip ipsec proposal add name=lab12 auth-algorithms=sha1 enc-algorithms=aes-128-cbc pfs-group=none
/ip ipsec policy add src-address=192.168.1.0/24 dst-address=192.168.241.0/24 peer=lab12 tunnel=yes proposal=lab12
```

FW2 的策略源、目的网段相反。验证命令：

```routeros
/ip ipsec active-peers print detail
/ip ipsec installed-sa print detail
/ping 192.168.1.1 src-address=192.168.241.136 count=5
/ping 192.168.1.1 src-address=172.16.2.2 count=5
```
