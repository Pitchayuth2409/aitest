# Attack Guide: Information Disclosure
Tags: information_disclosure, information disclosure, exposed files, misconfiguration, source code leak

## Strategy
1. Check /debug, /status, /health, /info, /server-info for configuration dumps.
2. Read html_comments and inline_scripts — developers hardcode credentials, tokens, paths.
3. Check response headers for framework version, server info, debug headers.
4. Source exposure: /app.py, /index.php, /config.py, /settings.py, /main.py, /.git/config.
5. Backup files: /backup.zip, /app.bak, /index.php~, /dump.sql, /database.sql.
6. If you find credentials in source or comments: immediately try them on the login form.

## Common Hidden Paths
- /.git/config, /.env, /config.php, /config.json
- /app.py, /index.php~, /web.config, /phpinfo.php
- /source, /src, /static/flag.txt, /assets/flag.txt
- Apache: /.htpasswd, /.htaccess
- Nginx: /nginx.conf
