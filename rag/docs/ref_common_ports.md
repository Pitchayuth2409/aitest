# Common Ports & What To Do
Tags: port, service, FTP, SSH, SMTP, DNS, HTTP, SMB, MySQL, MSSQL, Redis, RDP, PostgreSQL, MongoDB, NFS, SNMP

## Port Reference
- 21 FTP: Try anonymous login. `ftp <target>`, user anonymous, ls, get files.
- 22 SSH: Test default/found creds. Brute-force: `hydra -l admin -P /usr/share/wordlists/rockyou.txt ssh://<target>`
- 23 Telnet: Connect raw: `telnet <target>`. Try admin/admin.
- 25 SMTP: Enumerate users: `VRFY root; EXPN admin`. Test open relay.
- 53 DNS: Zone transfer: `dig axfr @<target> <domain>`. Subdomain enum: `gobuster dns`.
- 80/443 HTTP/HTTPS: Full web app assessment.
- 110 POP3: Try `USER admin / PASS admin`. List mail.
- 139/445 SMB: `smbclient -L //<target> -N`; `enum4linux -a <target>`; `crackmapexec smb <target>`
- 1433 MSSQL: `sqsh -S <target> -U sa -P ''`; `crackmapexec mssql <target> -u sa -p ''`
- 3306 MySQL: `mysql -h <target> -u root -p''`; Try blank password.
- 3389 RDP: Try default creds. `xfreerdp /u:administrator /p:'' /v:<target>`
- 5432 PostgreSQL: `psql -h <target> -U postgres`; Try blank password.
- 6379 Redis: `redis-cli -h <target>`; `CONFIG GET *`; `keys *`
- 8080/8443: Secondary web services. Run full web scan.
- 27017 MongoDB: `mongo <target>:27017`; `show dbs`; `use admin`; `db.getUsers()`

## Service Enumeration
- SMB shares: `smbmap -H <target>`; `crackmapexec smb <target> --shares`
- SNMP: `snmpwalk -v2c -c public <target>`; `onesixtyone <target> public`
- NFS: `showmount -e <target>`; `mount -t nfs <target>:/<share> /mnt/`
- Finger: `finger @<target>`; `finger root@<target>`
