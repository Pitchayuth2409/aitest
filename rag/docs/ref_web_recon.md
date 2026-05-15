# Web Application Recon & Discovery
Tags: web, directory, gobuster, ffuf, vhost, parameter fuzzing, discovery, enumeration

## Directory Enumeration
- `gobuster dir -u http://<target> -w /usr/share/wordlists/dirb/common.txt -x php,txt,html`

## Vhost Fuzzing
- `ffuf -w subdomains.txt -H "Host: FUZZ.<domain>" -u http://<target>`

## Parameter Fuzzing
- `ffuf -w params.txt -u 'http://<target>/page?FUZZ=test'`

## Common Check Paths
- `/.env`, `/.git/config`, `/robots.txt`, `/sitemap.xml`, `/phpinfo.php`, `/server-status`
