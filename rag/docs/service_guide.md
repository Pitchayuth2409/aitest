# Common Ports and Services

## SSH (Port 22)
- Description: Secure Shell for remote login.
- Typical risks:
  - Weak or reused passwords.
  - Exposed directly to the internet.
  - Outdated SSH server versions.
- Defensive recommendations:
  - Use key-based authentication.
  - Disable root login.
  - Restrict access by IP address or VPN.
  - Keep server updated.

## HTTP (Port 80)
- Description: Unencrypted web traffic.
- Typical risks:
  - Cleartext credentials.
  - Outdated web frameworks or CMS.
  - Missing security headers.
- Defensive recommendations:
  - Enforce HTTPS (redirect HTTP to HTTPS).
  - Apply security patches regularly.
  - Use security headers (HSTS, X-Frame-Options, etc.).

## HTTPS (Port 443)
- Description: Encrypted web traffic over TLS.
- Typical risks:
  - Weak TLS configuration or ciphers.
  - Expired or misconfigured certificates.
  - Vulnerable web applications behind HTTPS.
- Defensive recommendations:
  - Use strong TLS versions and ciphers.
  - Enable HSTS.
  - Monitor certificate expiry and renew on time.
