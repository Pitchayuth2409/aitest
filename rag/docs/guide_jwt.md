# Attack Guide: JWT (JSON Web Token)
Tags: jwt, json web token, jwt forgery, algorithm none

## Strategy
1. Find a JWT in cookies (session=, token=, jwt=) or Authorization header after login.
2. Decode the three base64url parts (header.payload.signature) to read the claims.
3. Look for: role, user_id, username, admin, is_admin fields in the payload.
4. Try the "none" algorithm attack: change alg to "none" in header, set role to admin, strip signature.
5. Re-encode with base64url (no padding) and send as the cookie or header value.
6. Try weak secret brute force if alg is HS256 — common secrets: secret, password, 123456.

## Using Compute Tool
- Decode: action_type="compute", params={"operation":"jwt_decode", "value":"eyJ..."}
- Forge: action_type="compute", params={"operation":"jwt_forge_none", "value":"eyJ...", "claims":{"role":"admin"}}
