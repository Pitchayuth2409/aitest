# Port Scanning & Reconnaissance Reference
Tags: nmap, masscan, recon, scanning, port scan, enumeration, discovery

## Initial Nmap Scans
- Fast sweep: `nmap -sV -sC -T4 -p- <target> -oN scan.txt`
- Top ports only: `nmap -sV -sC -T4 --top-ports 1000 <target>`
- UDP scan: `nmap -sU -T4 --top-ports 200 <target>`
- OS detection: `nmap -O -sV <target>`
- Script scan specific port: `nmap -sV -p <port> --script=<category> <target>`
- Masscan for speed: `masscan -p1-65535 <target> --rate=10000`
