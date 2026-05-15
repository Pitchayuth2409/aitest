# Information Disclosure Reference
Tags: information disclosure, git exposure, backup files, error pages, sensitive files, env

## Git Exposure
- `/.git/config`, `/.git/HEAD`
- Dump with: `git-dumper http://<target>/.git/ ./git-dump/`

## Backup Files
- `index.php.bak`, `config.php~`, `.env`, `web.config`, `.htpasswd`

## Error Pages
- Force 500 errors to leak stack traces, tech stack, internal paths
