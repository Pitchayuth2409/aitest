# CTF Methodology and Common Patterns

## Universal CTF Web Challenge Methodology

### Phase 1: Reconnaissance
1. GET / — Read everything: page_text, forms, links, comments, scripts
2. Check /robots.txt, /sitemap.xml, /.git/config, /.env
3. Check /source, /debug, /admin, /api, /graphql
4. Read ALL JavaScript files for endpoints, tokens, and logic
5. Check response headers for framework/version info

### Phase 2: Identify Attack Surface
- Forms → SQLi, XSS, SSTI, Command Injection
- File upload → Webshell, XXE
- URL parameters → LFI, SSRF, Open Redirect
- Cookies → Deserialization, JWT, IDOR
- API endpoints → Mass assignment, IDOR, NoSQLi
- Login forms → Brute force, Default creds, SQLi bypass

### Phase 3: Exploit
- Start with the simplest payload for the identified vulnerability
- Escalate only if basic payload fails
- Read error messages — they reveal filter rules
- Try encoding: URL, double-URL, base64, hex
- Try alternate syntax for the same attack

### Phase 4: Escalate
- Login as regular user → find admin functionality
- Modify cookies/tokens for privilege escalation
- Chain vulnerabilities: LFI → source code → hardcoded creds → admin access

## Common Flag Locations
```
/flag.txt
/flag
/etc/flag
/app/flag.txt
/root/flag.txt
/home/user/flag.txt
/var/www/flag.txt
Environment variable: FLAG
Database table: flags, secrets
Cookie value after admin login
Hidden comment in admin page
Response header: X-Flag
```

## Common CTF Tricks
1. **Source code disclosure**: /source, /.git, /backup, /app.py, /index.php.bak
2. **Hidden parameters**: Check JavaScript for parameter names not in HTML forms
3. **Type juggling (PHP)**: "0e123" == "0e456" evaluates true in loose comparison
4. **Prototype pollution (Node.js)**: {"__proto__": {"isAdmin": true}}
5. **Template injection test**: {{7*7}} → 49 confirms SSTI
6. **Bypassable WAF**: Try mixed case (SeLeCt), comments (SEL/**/ECT), encoding
7. **Session fixation**: Set session cookie before login, check if it persists
8. **HTTP verb tampering**: GET → POST → PUT → DELETE → PATCH

## Error Message Intelligence
- "Invalid column" → SQL injection confirmed, wrong column count
- "Template syntax error" → SSTI confirmed
- "No such file" → LFI working, wrong path
- "Connection refused" → SSRF working, right direction
- "Forbidden" → Try different HTTP methods or headers
- Stack trace → Framework identification + path disclosure
