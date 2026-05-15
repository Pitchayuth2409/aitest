# Attack Guide: SSRF (Server-Side Request Forgery)
Tags: ssrf, server-side request forgery, url fetch, redirect

## Strategy
1. Find a URL input parameter (url=, link=, fetch=, redirect=, src=).
2. Try pointing it at http://127.0.0.1/ (localhost) to access internal services.
3. Try http://localhost:PORT/ with common ports (8080, 8000, 3000, 5000, 6379, 27017).
4. Try file:///etc/passwd or file:///flag.txt for file-based SSRF.
5. Cloud metadata: try http://169.254.169.254/latest/meta-data/.

## Bypasses
- IP obfuscation: http://0x7f000001/, http://0177.0.0.1/
- DNS rebinding: use a domain that resolves to 127.0.0.1
- URL encoding: http://127.0.0.1%23@evil.com
- IPv6 loopback: http://[::1]/
- Redirect: if the app follows redirects, host a redirect to 127.0.0.1

## Markdown/HTML Rendering SSRF
If the app converts markdown to HTML or renders user-supplied HTML:
1. Embed an image with a localhost URL: ![img](http://localhost/admin)
2. Embed a link: [click](http://127.0.0.1/admin)
3. Iframe: <iframe src="http://localhost/admin"></iframe>
4. The app's server-side renderer may fetch the URL, bypassing localhost restrictions.
5. If admin panel is localhost-only, use markdown rendering to make the SERVER request it.

## Docker Internal Services
- In Docker Compose, services can reach each other by service name.
- Try: http://internal-service/, http://backend/, http://db/, http://api/
- Read page text and links for hints about internal service names.
