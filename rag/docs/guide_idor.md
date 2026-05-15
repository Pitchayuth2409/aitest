# Attack Guide: IDOR (Insecure Direct Object Reference)
Tags: idor, insecure direct object reference, broken access control, order id, receipt, data-order-id

## Strategy
1. GET /source FIRST — reveals the app's routes, auth checks, and where user_id is used.
2. GET / to find the login and navigation links. Note every user_id or id value you see.
3. MULTI-STEP LOGIN IDOR:
   - Some apps reveal user_id in the second login step (after submitting username, before password).
   - Try changing that user_id to 1 in the same POST (step 2). If the server resets it, complete login NORMALLY.
   - After login, check FINAL_URL — that IS the dashboard.
   - The IDOR is in the AUTHENTICATED area — look for links like /profile?user_id=X, /api/user/X, /account/X, or data-* attributes with IDs.

4. CRITICAL — ENUMERATE NEARBY IDs (most common IDOR pattern):
   - If you find data-order-id, data-user-id, or ANY numeric ID in links/attributes (e.g. 300123, 300214):
     a) FIRST: Access YOUR OWN resource (e.g. /order/300123/receipt) to see what real data looks like.
     b) THEN: Try IDs IMMEDIATELY ADJACENT to yours: 300122, 300121, 300120, 300124, 300125.
     c) Also try IDs between your IDs: if you have 300123 and 300214, try 300150, 300175, 300200.
     d) DO NOT jump to ID=1 or random low numbers — other users' IDs are typically NEAR yours, not at 1.
     e) If adjacent IDs return empty/same data, try going further: 300000-300122 in steps of 10.
   - The flag is almost always in ANOTHER USER's resource at a NEARBY ID, not at ID=1.

5. COOKIE IDOR: base64-decode the session cookie. If it contains user_id, change to 1 and re-encode.
6. POST PARAMETER IDOR: add user_id=1 to any POST body after login.
7. Header IDOR: try adding X-User-ID:1 or X-Forwarded-For:127.0.0.1 to any request.
8. Always check html_comments, data_attributes, inline_scripts, and links after login — they expose the real endpoints.

## Authentication Notes
- Session cookies carry forward automatically — do NOT pass them manually.
- Check FINAL_URL after login — the page it redirects to IS the dashboard.
- Cookie IDOR: decode the cookie (base64), change the user id or role, re-encode, send via headers={"Cookie":"modified_value"}.
