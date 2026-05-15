# Attack Guide: HTTP Request Smuggling / Desync
Tags: smuggling_desync, http request smuggling, desync, HRS, CL-TE, TE-CL

## Strategy
HTTP Request Smuggling exploits differences in how front-end (proxy) and back-end servers parse HTTP requests.
1. GET / first — identify the proxy stack (HAProxy, nginx, Apache in headers).
2. Login with default credentials if available (admin:admin, admin:password).
3. The attack uses raw_body with carefully crafted Content-Length and Transfer-Encoding headers.

## CL-TE Smuggling (most common)
Front-end uses Content-Length, back-end uses Transfer-Encoding: chunked.

Set raw_body with embedded second request:
- headers: {"Content-Length": "XX", "Transfer-Encoding": "chunked"}
- raw_body: "0\r\n\r\nGET /admin HTTP/1.1\r\nHost: localhost\r\n\r\n"

## TE-CL Smuggling
Front-end uses Transfer-Encoding, back-end uses Content-Length.

## Practical Steps
1. First do normal recon — GET /, check /admin (may return 403 from proxy).
2. Try accessing /admin via smuggled request in raw_body.
3. The smuggled request bypasses the proxy's access control.
4. For flag retrieval: smuggle a request to the internal admin endpoint.
5. Send the smuggling request multiple times — the second request may get queued.

## Important Notes
- Use method="POST" for smuggling attacks.
- raw_body must contain the full smuggled HTTP request with proper \r\n line endings.
- Try both with and without Transfer-Encoding: chunked header.
- After smuggling, the NEXT normal request may receive the smuggled response — send a follow-up GET.
