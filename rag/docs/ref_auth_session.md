# Authentication & Session Attacks Reference
Tags: authentication, session, cookie, token, IDOR, PHP serialized, predictable token

## Cookie IDOR
- Base64-decode, modify userid/role, re-encode

## PHP Serialized
- `O:4:"User":1:{s:4:"role";s:4:"user";}` → change to `s:5:"admin"` with corrected length

## Predictable Token
- Token is timestamp or MD5(username+time) — reproduce with known inputs
